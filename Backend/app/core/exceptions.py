class AppException(Exception):
    """
    Base exception for expected application errors.

    Services can raise this exception when a known
    application operation cannot be completed.
    """

    def __init__(
        self,
        message: str,
        status_code: int = 400,
        error_code: str = "APPLICATION_ERROR",
    ):
        self.message = message
        self.status_code = status_code
        self.error_code = error_code

        super().__init__(message)