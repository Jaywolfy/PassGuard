"""Custom exceptions for PassGuard."""


class PassGuardException(Exception):
    """Base exception for PassGuard."""

    pass


class AuthenticationError(PassGuardException):
    """Raised when authentication fails."""

    pass


class PasswordNotFoundError(PassGuardException):
    """Raised when a password is not found."""

    pass


class EncryptionError(PassGuardException):
    """Raised when encryption/decryption fails."""

    pass


class StorageError(PassGuardException):
    """Raised when storage operation fails."""

    pass
