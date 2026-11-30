class TibiaDataApiException(Exception):
    """Base exception for errors raised by the TibiaData client."""


class TibiaDataRequestError(TibiaDataApiException):
    """A request to TibiaData could not be completed."""


class TibiaDataTimeoutError(TibiaDataRequestError):
    """A request to TibiaData exceeded its connection or read timeout."""


class TibiaDataResponseError(TibiaDataApiException):
    """TibiaData returned an HTTP error or an invalid response."""

    def __init__(self, message: str, *, status_code: int | None = None, error_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.error_code = error_code
