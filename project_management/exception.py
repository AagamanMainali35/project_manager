from rest_framework.views import exception_handler


def app_exception_handler(exc, context):
    """Convert DRF exceptions into the application's standard error format.

    Args:
        exc: The exception raised during request processing.
        context: Additional context about the exception. Typically contains
            the current request, view, positional arguments, and keyword
            arguments.

    Returns:
        Response | None: A formatted DRF ``Response`` object if the exception
        is handled by DRF, otherwise ``None``.
    """
    response = exception_handler(exc, context)

    if response is None:
        return response

    message = "Something went wrong"

    if isinstance(response.data, dict):
        if "detail" in response.data:
            message = response.data["detail"]

    response.data = {
        "status": "error",
        "code": response.status_code,
        "message": message,
        "errors": response.data,
    }

    return response
