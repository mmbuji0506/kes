import csv
import hashlib
import io
import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import PurePath


MAX_UPLOAD_BYTES = 2 * 1024 * 1024
MAX_DATA_ROWS = 10_000
MAX_COLUMNS = 100
MAX_ERRORS_RETURNED = 100
ALLOWED_TARGET_FIELDS = {"date", "amount", "quantity", "product", "branch"}
REQUIRED_TARGET_FIELDS = {"date", "amount"}
FIELD_LIMITS = {"product": 160, "branch": 160}
DECIMAL_PATTERN = re.compile(r"^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$")
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class CsvInputError(Exception):
    def __init__(self, code, message, details=None, status=400):
        super().__init__(message)
        self.code = code
        self.message = message
        self.details = details or {}
        self.status = status


@dataclass
class ParsedCsv:
    headers: list[str]
    rows: list[tuple[int, list[str]]]
    blank_rows: int
    sha256: str


def parse_upload(upload):
    filename = PurePath(upload.name or "").name
    if not filename or not filename.lower().endswith(".csv"):
        raise CsvInputError("unsupported_file", "Upload a CSV file.")
    if upload.size > MAX_UPLOAD_BYTES:
        raise CsvInputError("file_too_large", "CSV files must be 2 MiB or smaller.")

    raw = upload.read(MAX_UPLOAD_BYTES + 1)
    if len(raw) > MAX_UPLOAD_BYTES:
        raise CsvInputError("file_too_large", "CSV files must be 2 MiB or smaller.")
    if not raw:
        raise CsvInputError("empty_file", "The CSV file is empty.")

    try:
        text = raw.decode("utf-8-sig", errors="strict")
    except UnicodeDecodeError as exc:
        raise CsvInputError("invalid_encoding", "Save the CSV file as UTF-8 and try again.") from exc
    if "\x00" in text:
        raise CsvInputError("invalid_content", "The file contains unsupported binary content.")

    try:
        reader = csv.reader(io.StringIO(text, newline=""), strict=True)
        headers = next(reader, None)
        if not headers:
            raise CsvInputError("missing_header", "The CSV needs a header row.")
        headers = [header.strip() for header in headers]
        if len(headers) > MAX_COLUMNS:
            raise CsvInputError("too_many_columns", f"CSV files may contain at most {MAX_COLUMNS} columns.")
        if any(not header for header in headers):
            raise CsvInputError("blank_header", "Every CSV column must have a name.")
        folded = [header.casefold() for header in headers]
        if len(folded) != len(set(folded)):
            raise CsvInputError("duplicate_headers", "Column names must be unique, ignoring letter case.")

        rows = []
        blank_rows = 0
        for values in reader:
            line_number = reader.line_num
            if not values or all(not value.strip() for value in values):
                blank_rows += 1
                continue
            if len(rows) >= MAX_DATA_ROWS:
                raise CsvInputError("too_many_rows", f"CSV files may contain at most {MAX_DATA_ROWS} non-empty rows.")
            if len(values) != len(headers):
                raise CsvInputError(
                    "column_count_mismatch",
                    "Every data row must have the same number of columns as the header.",
                    {"row": line_number},
                )
            rows.append((line_number, [value.strip() for value in values]))
    except csv.Error as exc:
        raise CsvInputError("malformed_csv", "The CSV file is malformed.") from exc

    if not rows:
        raise CsvInputError("no_data_rows", "The CSV needs at least one non-empty data row.")
    return ParsedCsv(headers, rows, blank_rows, hashlib.sha256(raw).hexdigest())


def validate_mapping(mapping, headers):
    if not isinstance(mapping, dict):
        raise CsvInputError("invalid_mapping", "Choose which CSV columns represent each field.")
    unknown_fields = set(mapping) - ALLOWED_TARGET_FIELDS
    if unknown_fields:
        raise CsvInputError("invalid_mapping", "The mapping contains unsupported fields.", {"fields": sorted(unknown_fields)})
    missing = REQUIRED_TARGET_FIELDS - set(mapping)
    if missing:
        raise CsvInputError("required_mapping_missing", "Map both a date column and an amount column.", {"fields": sorted(missing)})

    selected = []
    normalized = {}
    header_lookup = {header: header for header in headers}
    for target, source in mapping.items():
        if not isinstance(source, str) or source not in header_lookup:
            raise CsvInputError("invalid_mapping", "Each mapped field must refer to a column in this CSV.", {"field": target})
        normalized[target] = source
        selected.append(source)
    if len(selected) != len(set(selected)):
        raise CsvInputError("invalid_mapping", "Map each CSV column to no more than one field.")
    return normalized


def _parse_decimal(value, field, row_number):
    if not DECIMAL_PATTERN.fullmatch(value):
        raise ValueError(f"{field} must be a plain decimal number.")
    try:
        number = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"{field} must be a valid decimal number.") from exc
    if not number.is_finite():
        raise ValueError(f"{field} must be finite.")
    decimal_places = max(0, -number.as_tuple().exponent)
    integral_part = value.lstrip("+-").split(".", 1)[0]
    significant_integer_digits = len(integral_part.lstrip("0"))
    if decimal_places > 4 or significant_integer_digits > 16:
        raise ValueError(f"{field} supports at most 16 integer digits and 4 decimal places.")
    return number


def validate_rows(parsed, mapping):
    positions = {header: index for index, header in enumerate(parsed.headers)}
    records = []
    issues = []
    issue_count = 0
    seen = set()
    duplicate_rows = 0

    for row_number, values in parsed.rows:
        record = {"source_row_number": row_number}
        failed = False
        for field, source_header in mapping.items():
            value = values[positions[source_header]].strip()
            try:
                if field == "date":
                    if not DATE_PATTERN.fullmatch(value):
                        raise ValueError("date must use YYYY-MM-DD format.")
                    record["transaction_date"] = date.fromisoformat(value)
                elif field == "amount":
                    if not value:
                        raise ValueError("amount is required.")
                    record["amount"] = _parse_decimal(value, "amount", row_number)
                elif field == "quantity":
                    record["quantity"] = _parse_decimal(value, "quantity", row_number) if value else None
                elif field in FIELD_LIMITS:
                    if len(value) > FIELD_LIMITS[field]:
                        raise ValueError(f"{field} must be {FIELD_LIMITS[field]} characters or fewer.")
                    record["product_name" if field == "product" else "branch_name"] = value
            except (ValueError, InvalidOperation):
                failed = True
                issue_count += 1
                if len(issues) < MAX_ERRORS_RETURNED:
                    issues.append({"row": row_number, "field": field, "code": "invalid_value", "message": f"Invalid {field} value."})

        if failed:
            continue
        record.setdefault("product_name", "")
        record.setdefault("branch_name", "")
        record.setdefault("quantity", None)
        signature = (
            record["transaction_date"], record["amount"], record["quantity"],
            record["product_name"], record["branch_name"],
        )
        if signature in seen:
            duplicate_rows += 1
        else:
            seen.add(signature)
        records.append(record)

    return records, issues, issue_count, duplicate_rows


def normalize_filename(filename):
    name = PurePath(filename or "business-data.csv").name
    cleaned = "".join(char for char in name if char.isalnum() or char in " ._()-")
    return (cleaned.strip() or "business-data.csv")[:255]
