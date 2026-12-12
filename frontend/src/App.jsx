import { useCallback, useEffect, useMemo, useState } from "react";
import { ApiError, api, refreshCsrfToken } from "./api.js";

const FIELD_OPTIONS = [
  { value: "date", label: "Transaction date (required)" },
  { value: "amount", label: "Amount column (required; meaning is not inferred)" },
  { value: "quantity", label: "Quantity (optional)" },
  { value: "product", label: "Product (optional)" },
  { value: "branch", label: "Branch (optional)" },
];

function formatNumber(value) {
  return new Intl.NumberFormat(undefined, { maximumFractionDigits: 2 }).format(Number(value || 0));
}

function suggestedMapping(headers) {
  const find = (names) => headers.find((header) => names.includes(header.trim().toLowerCase()));
  const result = {};
  const date = find(["date", "transaction_date", "transaction date"]);
  const amount = find(["amount", "amount_value"]);
  const quantity = find(["quantity", "qty"]);
  const product = find(["product", "product_name", "item"]);
  const branch = find(["branch", "branch_name", "location"]);
  if (date) result.date = date;
  if (amount) result.amount = amount;
  if (quantity) result.quantity = quantity;
  if (product) result.product = product;
  if (branch) result.branch = branch;
  return result;
}

function AuthPanel({ onAuthenticated }) {
  const [mode, setMode] = useState("login");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [businessName, setBusinessName] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);
  const [validationIssues, setValidationIssues] = useState([]);

  async function submit(event) {
    event.preventDefault();
    setError("");
    setBusy(true);
    try {
      if (mode === "register") {
        await api.register({ email, password, business_name: businessName });
      } else {
        await api.login({ email, password });
      }
      await refreshCsrfToken();
      await onAuthenticated();
    } catch (err) {
      setError(err.message || "Could not sign in.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="auth-shell">
      <div className="auth-brand">
        <span className="brand-mark" aria-hidden="true">B</span>
        <span>Biashara Intelligence</span>
      </div>
      <section className="auth-card" aria-labelledby="auth-heading">
        <p className="eyebrow">Business clarity, from your records</p>
        <h1 id="auth-heading">{mode === "register" ? "Create your workspace" : "Welcome back"}</h1>
        <p className="muted">Start with a CSV you already have. Review every field before it is imported.</p>
        <form onSubmit={submit} className="form-stack">
          {mode === "register" && (
            <label>
              Business name
              <input required maxLength={160} value={businessName} onChange={(event) => setBusinessName(event.target.value)} autoComplete="organization" />
            </label>
          )}
          <label>
            Email address
            <input required type="email" maxLength={150} value={email} onChange={(event) => setEmail(event.target.value)} autoComplete="email" />
          </label>
          <label>
            Password
            <span className="password-field-control">
              <input id="auth-password" required type={showPassword ? "text" : "password"} maxLength={128} minLength={mode === "register" ? 12 : 1} value={password} onChange={(event) => setPassword(event.target.value)} autoComplete={mode === "register" ? "new-password" : "current-password"} />
              <button
                type="button"
                className="password-toggle"
                aria-label={showPassword ? "Hide password" : "Show password"}
                aria-controls="auth-password"
                aria-pressed={showPassword}
                onClick={() => setShowPassword((visible) => !visible)}
              >
                {showPassword ? "Hide" : "Show"}
              </button>
            </span>
            {mode === "register" && <span className="field-hint">Use at least 12 characters.</span>}
          </label>
          {error && <p className="notice notice-error" role="alert">{error}</p>}
          <button className="button button-primary button-full" disabled={busy} type="submit">
            {busy ? "Please wait…" : mode === "register" ? "Create account" : "Sign in"}
          </button>
        </form>
        <p className="auth-switch">
          {mode === "register" ? "Already have an account?" : "New to Biashara Intelligence?"}{" "}
          <button className="link-button" type="button" onClick={() => { setError(""); setShowPassword(false); setMode(mode === "register" ? "login" : "register"); }}>
            {mode === "register" ? "Sign in" : "Create an account"}
          </button>
        </p>
      </section>
      <p className="auth-footnote">This pilot summarizes the amount field you import. It does not calculate profit or provide accounting advice. <a href="/privacy.html">Read the pilot privacy notice.</a></p>
    </main>
  );
}

function ImportPanel({ businessId, onImported, onCancel }) {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [mapping, setMapping] = useState({});
  const [currency, setCurrency] = useState("TZS");
  const [dataAuthorized, setDataAuthorized] = useState(false);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function previewFile(event) {
    event.preventDefault();
    if (!file) return;
    if (!dataAuthorized) {
      setError("Confirm that you are authorized to upload this file before previewing it.");
      return;
    }
    setBusy(true);
    setError("");
    setPreview(null);
    try {
      const result = await api.preview(businessId, file, dataAuthorized);
      setPreview(result);
      setMapping(suggestedMapping(result.headers));
    } catch (err) {
      setError(err.message || "Could not read this CSV.");
    } finally {
      setBusy(false);
    }
  }

  function changeFile(nextFile) {
    setFile(nextFile);
    setPreview(null);
    setMapping({});
    setDataAuthorized(false);
    setError("");
    setValidationIssues([]);
  }

  async function submitImport(confirmDuplicates = false) {
    if (!file || !preview) return;
    if (!mapping.date || !mapping.amount) {
      setError("Map a date column and an amount column to continue.");
      return;
    }
    setBusy(true);
    setError("");
    setValidationIssues([]);
    try {
      const result = await api.importCsv(businessId, file, mapping, currency, dataAuthorized, confirmDuplicates);
      onImported(result);
    } catch (err) {
      if (err instanceof ApiError && err.code === "duplicate_rows_confirmation_required") {
        const count = err.details?.duplicate_row_count || 0;
        const accepted = window.confirm(`${count} exact duplicate row(s) were found. Import all rows exactly as provided? No rows will be removed.`);
        if (accepted) {
          setBusy(false);
          await submitImport(true);
          return;
        }
        setError("Import cancelled. Review the source file before continuing.");
      } else if (err instanceof ApiError && err.code === "row_validation_failed") {
        const count = err.details?.error_count || 0;
        setValidationIssues(err.details?.errors || []);
        setError(`${err.message} ${count} invalid field value(s) found. Review the row and field details below.`);
      } else {
        setError(err.message || "The import failed.");
      }
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="panel import-panel" aria-labelledby="import-heading">
      <div className="section-heading">
        <div>
          <p className="eyebrow">Data import</p>
          <h2 id="import-heading">Bring in a CSV file</h2>
        </div>
        <button type="button" className="button button-quiet" onClick={onCancel}>Close</button>
      </div>
      <p className="muted">CSV only, UTF-8, up to 2 MiB and 10,000 non-empty rows. Dates must use YYYY-MM-DD. The original file is not retained; mapped rows remain in this business until an owner deletes the import.</p>
      <label className="authorization-check">
        <input type="checkbox" checked={dataAuthorized} onChange={(event) => setDataAuthorized(event.target.checked)} />
        <span>I am authorized to upload this file for preview and import. It contains no customer personal data, sensitive personal data, payment credentials, passwords, or records I cannot share. Mapped rows will be stored until this import is deleted.</span>
      </label>
      <form onSubmit={previewFile} className="import-controls">
        <label className="file-picker">
          <span>CSV file</span>
          <input type="file" accept=".csv,text/csv" onChange={(event) => changeFile(event.target.files?.[0] || null)} />
        </label>
        <button type="submit" className="button button-secondary" disabled={!file || !dataAuthorized || busy}>{busy ? "Reading…" : "Preview file"}</button>
      </form>

      {error && <p className="notice notice-error" role="alert">{error}</p>}
      {validationIssues.length > 0 && <ul className="validation-list" aria-label="Import validation issues">{validationIssues.map((item, index) => <li key={`${item.row}-${item.field}-${index}`}>Row {item.row}: {item.field} — {item.message}</li>)}</ul>}

      {preview && (
        <div className="preview-area">
          <div className="preview-summary">
            <span><strong>{formatNumber(preview.row_count)}</strong> rows found</span>
            <span><strong>{formatNumber(preview.blank_rows)}</strong> blank rows skipped</span>
            <span>{preview.headers.length} columns</span>
          </div>
          <div className="mapping-grid">
            {FIELD_OPTIONS.map((field) => (
              <label key={field.value}>
                {field.label}
                <select value={mapping[field.value] || ""} onChange={(event) => setMapping((current) => {
                  const next = { ...current };
                  if (event.target.value) next[field.value] = event.target.value;
                  else delete next[field.value];
                  return next;
                })}>
                  <option value="">Do not map</option>
                  {preview.headers.map((header) => <option key={header} value={header}>{header}</option>)}
                </select>
              </label>
            ))}
            <label>
              Currency code for this file
              <input value={currency} onChange={(event) => setCurrency(event.target.value.toUpperCase().slice(0, 3))} maxLength={3} pattern="[A-Za-z]{3}" required aria-describedby="currency-hint" />
              <span id="currency-hint" className="field-hint">Totals remain grouped by currency; no exchange-rate conversion is performed.</span>
            </label>
          </div>
          <div className="table-wrap">
            <table>
              <caption>First {preview.sample_rows.length} rows, shown for field mapping</caption>
              <thead><tr>{preview.headers.map((header) => <th key={header} scope="col">{header}</th>)}</tr></thead>
              <tbody>{preview.sample_rows.map((row, rowIndex) => <tr key={rowIndex}>{preview.headers.map((header) => <td key={header}>{row[header]}</td>)}</tr>)}</tbody>
            </table>
          </div>
          <div className="import-actions">
            <div className="import-confirmations">
              <p className="field-hint">The amount column is summed as provided. It is not interpreted as revenue, profit, or cash flow.</p>
            </div>
            <button className="button button-primary" type="button" disabled={busy || !mapping.date || !mapping.amount || currency.length !== 3 || !dataAuthorized} onClick={() => submitImport()}>
              {busy ? "Validating and importing…" : "Validate and import"}
            </button>
          </div>
        </div>
      )}
    </section>
  );
}

function SummaryCards({ summary }) {
  return (
    <div className="summary-grid">
      <article className="summary-card">
        <span className="summary-label">Imported files</span>
        <strong>{formatNumber(summary?.import_count)}</strong>
        <span className="summary-note">For this business</span>
      </article>
      <article className="summary-card">
        <span className="summary-label">Imported rows</span>
        <strong>{formatNumber(summary?.record_count)}</strong>
        <span className="summary-note">Validated records</span>
      </article>
      {(summary?.amount_totals || []).map((total) => (
        <article className="summary-card summary-card-accent" key={total.currency_code}>
          <span className="summary-label">Amount column sum · {total.currency_code}</span>
          <strong>{formatNumber(total.amount_column_sum)}</strong>
          <span className="summary-note">A literal sum; not revenue or profit</span>
        </article>
      ))}
      {(!summary?.amount_totals || summary.amount_totals.length === 0) && (
        <article className="summary-card summary-card-accent">
          <span className="summary-label">Amount column sum</span>
          <strong>—</strong>
          <span className="summary-note">Import a file to see a total</span>
        </article>
      )}
    </div>
  );
}

function Dashboard({ user, onLogout }) {
  const [businesses, setBusinesses] = useState([]);
  const [businessId, setBusinessId] = useState("");
  const [summary, setSummary] = useState(null);
  const [imports, setImports] = useState([]);
  const [activeDates, setActiveDates] = useState({ start: "", end: "" });
  const [draftDates, setDraftDates] = useState({ start: "", end: "" });
  const [importPage, setImportPage] = useState({ count: 0, next: null, previous: null, limit: 100, offset: 0 });
  const [showImport, setShowImport] = useState(false);
  const [busy, setBusy] = useState(true);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

  const selectedBusiness = useMemo(() => businesses.find((business) => business.id === businessId), [businesses, businessId]);

  const refresh = useCallback(async (selectedId = businessId, offset = 0, dateRange = activeDates) => {
    if (!selectedId) return;
    setBusy(true);
    setError("");
    try {
      const [nextSummary, nextImports] = await Promise.all([api.summary(selectedId, dateRange), api.imports(selectedId, offset)]);
      setSummary(nextSummary);
      setImports(nextImports.results || []);
      setImportPage({
        count: nextImports.count || 0,
        next: nextImports.next || null,
        previous: nextImports.previous || null,
        limit: 100,
        offset,
      });
    } catch (err) {
      setError(err.message || "Could not load business data.");
    } finally {
      setBusy(false);
    }
  }, [activeDates, businessId]);

  useEffect(() => {
    let active = true;
    api.businesses().then((result) => {
      if (!active) return;
      setBusinesses(result);
      setBusinessId(result[0]?.id || "");
      if (!result.length) setBusy(false);
    }).catch((err) => {
      if (!active) return;
      setError(err.message || "Could not load your businesses.");
      setBusy(false);
    });
    return () => { active = false; };
  }, []);
  useEffect(() => { if (businessId) refresh(businessId); }, [businessId, refresh]);

  function applyDateRange(event) {
    event.preventDefault();
    setError("");
    setActiveDates({ ...draftDates });
  }

  function resetDateRange() {
    setError("");
    setDraftDates({ start: "", end: "" });
    setActiveDates({ start: "", end: "" });
  }

  async function removeImport(importId) {
    if (!window.confirm("Delete this import and its stored records? This cannot be undone.")) return;
    setError("");
    try {
      await api.deleteImport(businessId, importId);
      setNotice("Import and stored records deleted.");
      const nextOffset = imports.length === 1 && importPage.offset >= 100 ? importPage.offset - 100 : importPage.offset;
      await refresh(businessId, nextOffset);
    } catch (err) {
      setError(err.message || "Could not delete this import.");
    }
  }

  async function handleLogout() {
    try {
      await api.logout();
      await refreshCsrfToken();
      await onLogout();
    } catch (err) {
      setError(err.message || "Could not sign out.");
    }
  }

  const canDelete = selectedBusiness?.role === "owner";

  return (
    <div className="app-shell">
      <header className="topbar">
        <a className="brand" href="#top" aria-label="Biashara Intelligence home">
          <span className="brand-mark" aria-hidden="true">B</span>
          <span>Biashara <strong>Intelligence</strong></span>
        </a>
        <div className="topbar-actions">
          {businesses.length > 1 && (
            <label className="business-picker">
              <span className="sr-only">Select business</span>
              <select value={businessId} onChange={(event) => setBusinessId(event.target.value)}>
                {businesses.map((business) => <option value={business.id} key={business.id}>{business.name}</option>)}
              </select>
            </label>
          )}
          <span className="user-email">{user.email}</span>
          <button type="button" className="button button-quiet" onClick={handleLogout}>Sign out</button>
        </div>
      </header>

      <main id="top" className="main-content">
        <section className="welcome-row">
          <div>
            <p className="eyebrow">Business overview</p>
            <h1>{selectedBusiness?.name || "Your business"}</h1>
            <p className="muted">A clear view of the records you imported, with data quality kept visible.</p>
          </div>
          {businessId && <button className="button button-primary" onClick={() => { setShowImport((value) => !value); setNotice(""); }} type="button">{showImport ? "Close import" : "Import CSV"}</button>}
        </section>

        <form className="period-filter" onSubmit={applyDateRange}>
          <div className="period-copy">
            <span className="period-filter-label">Analysis period</span>
            <span className="field-hint">{summary ? `${summary.period_start} to ${summary.period_end}` : "Latest 365 days"} · up to 366 days</span>
          </div>
          <label>
            Start date
            <input type="date" value={draftDates.start} required={Boolean(draftDates.end)} onChange={(event) => setDraftDates((current) => ({ ...current, start: event.target.value }))} />
          </label>
          <label>
            End date
            <input type="date" value={draftDates.end} required={Boolean(draftDates.start)} onChange={(event) => setDraftDates((current) => ({ ...current, end: event.target.value }))} />
          </label>
          <button className="button button-secondary" type="submit" disabled={Boolean(draftDates.start) !== Boolean(draftDates.end)}>Apply</button>
          {(activeDates.start || activeDates.end || draftDates.start || draftDates.end) && <button className="button button-quiet" type="button" onClick={resetDateRange}>Reset</button>}
        </form>

        {notice && <p className="notice notice-success" role="status">{notice}</p>}
        {error && <p className="notice notice-error" role="alert">{error}</p>}
        {showImport && businessId && <ImportPanel businessId={businessId} onCancel={() => setShowImport(false)} onImported={async (batch) => {
          setShowImport(false);
          setNotice(`${batch.row_count} records imported from ${batch.original_filename}.`);
          await refresh(businessId);
        }} />}

        {busy && !summary ? <div className="loading-panel" role="status">Loading business data…</div> : <SummaryCards summary={summary} />}

        <section className="content-grid">
          <article className="panel panel-wide">
            <div className="section-heading">
              <div>
                <p className="eyebrow">History</p>
                <h2>Recent imports</h2>
              </div>
              <span className="count-pill">{formatNumber(importPage.count)} total</span>
            </div>
            {imports.length === 0 ? (
              <div className="empty-state">
                <span className="empty-icon" aria-hidden="true">↥</span>
                <h3>Your first data file starts here</h3>
                <p>Import a UTF-8 CSV to review its fields, check data quality, and see a simple amount summary.</p>
                {businessId && <button type="button" className="button button-secondary" onClick={() => setShowImport(true)}>Choose a CSV file</button>}
              </div>
            ) : (
              <div className="table-wrap">
                <table>
                  <thead><tr><th scope="col">File</th><th scope="col">Imported</th><th scope="col">Rows</th><th scope="col">Duplicates</th><th scope="col">Currency</th><th scope="col"><span className="sr-only">Actions</span></th></tr></thead>
                  <tbody>{imports.map((batch) => (
                    <tr key={batch.id}>
                      <td><span className="file-name">{batch.original_filename}</span></td>
                      <td>{new Date(batch.created_at).toLocaleString()}</td>
                      <td>{formatNumber(batch.row_count)}</td>
                      <td>{formatNumber(batch.duplicate_row_count)}</td>
                      <td><span className="currency-tag">{batch.currency_code}</span></td>
                      <td>{canDelete && <button type="button" className="link-button danger-link" onClick={() => removeImport(batch.id)}>Delete</button>}</td>
                    </tr>
                  ))}</tbody>
                </table>
              </div>
            )}
            {importPage.count > importPage.limit && (
              <div className="pagination-controls">
                <button type="button" className="button button-quiet" disabled={!importPage.previous || busy} onClick={() => refresh(businessId, Math.max(0, importPage.offset - importPage.limit))}>Previous</button>
                <span className="field-hint">Showing {formatNumber(importPage.offset + 1)}–{formatNumber(Math.min(importPage.offset + importPage.limit, importPage.count))} of {formatNumber(importPage.count)}</span>
                <button type="button" className="button button-quiet" disabled={!importPage.next || busy} onClick={() => refresh(businessId, importPage.offset + importPage.limit)}>Next</button>
              </div>
            )}
          </article>

          <article className="panel">
            <div className="section-heading">
              <div><p className="eyebrow">Recorded amounts</p><h2>By day</h2></div>
            </div>
            {!summary?.amounts_by_day?.length ? <p className="muted">Daily totals will appear after an import.</p> : (
              <div className="daily-list">
                {summary.amounts_by_day.slice(-7).reverse().map((row) => (
                  <div className="daily-row" key={`${row.date}-${row.currency_code}`}>
                    <div><strong>{new Date(`${row.date}T12:00:00`).toLocaleDateString(undefined, { month: "short", day: "numeric" })}</strong><span>{row.currency_code} · {row.record_count} rows</span></div>
                    <b>{formatNumber(row.amount_column_sum)}</b>
                  </div>
                ))}
              </div>
            )}
            <p className="field-hint summary-caveat">Literal imported-row sums, not sales, revenue, cash, or profit. Overlapping files are not reconciled and can count activity more than once.</p>
          </article>
        </section>

        <section className="panel product-panel">
          <div className="section-heading">
            <div><p className="eyebrow">Product detail</p><h2>Highest amount rows by product</h2></div>
          </div>
          {!summary?.amounts_by_product?.length ? <p className="muted">Map a product column on import to see a product summary.</p> : (
            <div className="table-wrap">
              <table>
                <thead><tr><th scope="col">Product label from source</th><th scope="col">Currency</th><th scope="col">Rows</th><th scope="col">Amount column sum</th></tr></thead>
                <tbody>{summary.amounts_by_product.slice(0, 10).map((row) => (
                  <tr key={`${row.product}-${row.currency_code}`}><td>{row.product}</td><td>{row.currency_code}</td><td>{row.record_count}</td><td>{formatNumber(row.amount_column_sum)}</td></tr>
                ))}</tbody>
              </table>
            </div>
          )}
          <p className="field-hint summary-caveat">Product totals group the imported text label only. Variants, returns, discounts, tax, cost, and overlap between files are not reconciled.</p>
        </section>

        <footer className="app-footer">
          <span>Biashara Intelligence · Pilot</span>
          <span>Only imported source fields are summarized. No profit or forecast is calculated.</span>
        </footer>
      </main>
    </div>
  );
}

export default function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  const loadUser = useCallback(async () => {
    try {
      await refreshCsrfToken();
      const current = await api.me();
      setUser(current);
    } catch {
      setUser(null);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { loadUser(); }, [loadUser]);

  if (loading) return <main className="loading-screen" role="status">Opening your workspace…</main>;
  if (!user) return <AuthPanel onAuthenticated={loadUser} />;
  return <Dashboard user={user} onLogout={() => setUser(null)} />;
}
