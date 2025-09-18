class UtilsError(Exception):
    """
    Base exception for all errors raised by the utils package.
    Useful if you want to catch all package-specific errors.
    """
    pass


class ConfigError(UtilsError):
    """
    Raised when there is a problem with configuration or environment variables.
    Example: Missing SMTP credentials or invalid Firebase config.
    """
    pass


class EmailError(UtilsError):
    """
    Raised when sending an email fails.
    Example: Authentication failed, connection issue, or invalid recipient.
    """
    pass


class NotificationError(UtilsError):
    """
    Raised when sending a Firebase notification fails.
    Example: Invalid device token or Firebase credentials error.
    """
    pass


class StripeError(UtilsError):
    """
    Raised when there is a problem with Stripe configuration or API operations.
    Example: Missing API key, invalid payment, or webhook verification failed.
    """
    pass
