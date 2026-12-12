from rest_framework.views import exception_handler


def api_exception_handler(exc, context):
    response = exception_handler(exc, context)
    if response is None:
        return None

    status = response.status_code
    code = getattr(exc, "default_code", "request_error")
    message = "The request could not be completed."
    if status == 401:
        code, message = "not_authenticated", "Authentication is required."
    elif status == 403:
        code, message = "permission_denied", "You do not have permission to perform this action."
    elif status == 404:
        code, message = "not_found", "The requested resource was not found."
    elif status == 429:
        code, message = "throttled", "Too many requests. Try again later."
    elif status == 400:
        code, message = "invalid_request", "One or more request fields are invalid."

    response.data = {"error": {"code": str(code), "message": message, "details": response.data}}
    return response
