class NimbusPipeError(RuntimeError):
    """Base class for NimbusPipe user-facing errors."""


class RouteValidationError(NimbusPipeError):
    """Raised when route request fields cannot be normalized."""


class BindingLookupError(NimbusPipeError):
    """Raised when a checked-in binding table does not contain a symbol."""
