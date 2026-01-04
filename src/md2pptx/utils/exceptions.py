"""
Custom exceptions for the md2pptx package.
"""


class MD2PPTXError(Exception):
    """Base exception for all md2pptx errors."""
    pass


class ParseError(MD2PPTXError):
    """Raised when markdown parsing fails."""
    pass


class TemplateError(MD2PPTXError):
    """Raised when there's an error with templates (themes or layouts)."""
    pass


class ConfigurationError(MD2PPTXError):
    """Raised when there's an error in configuration."""
    pass


class ValidationError(MD2PPTXError):
    """Raised when input validation fails."""
    pass


class ConversionError(MD2PPTXError):
    """Raised when the conversion process fails."""
    pass


class RegistryError(MD2PPTXError):
    """Raised when there's an error with the template registry."""
    pass
