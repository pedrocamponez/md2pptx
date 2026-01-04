"""
Theme modules for md2pptx.

Importing this module automatically registers all built-in themes.
"""

# Import all themes to trigger auto-registration
from .modern import ModernTheme
from .minimal import MinimalTheme
from .corporate import CorporateTheme

__all__ = [
    'ModernTheme',
    'MinimalTheme',
    'CorporateTheme',
]
