"""
Layout modules for md2pptx.

Importing this module automatically registers all built-in layouts.
"""

# Import all layouts to trigger auto-registration
from .content_slide import ContentSlideLayout
from .title_slide import TitleSlideLayout

__all__ = [
    'ContentSlideLayout',
    'TitleSlideLayout',
]
