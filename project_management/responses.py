from rest_framework.response import Response


class ApiResponse(Response):
    """Creates a consistent success response format for all API endpoints."""

    def __init__(self, data=None, message="Success", status_code=200, **kwargs):
        super().__init__(
            data={
                "status": "success",
                "code": status_code,
                "message": message,
                "data": data,
            },
            status=status_code,
            **kwargs,
        )
