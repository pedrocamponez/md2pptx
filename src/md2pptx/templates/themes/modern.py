"""
Modern theme with bold colors and clean sans-serif fonts.
"""

from typing import Dict, Any
from ..base import TemplateTheme
from ..registry import TemplateRegistry


class ModernTheme(TemplateTheme):
    """
    Modern, clean theme with bold colors and contemporary design.

    Features:
    - Vibrant accent colors (blue, red, green, orange)
    - Clean sans-serif fonts (Helvetica Neue or Arial)
    - Generous white space
    - Bold, confident typography
    """

    def __init__(self):
        super().__init__()
        self.name = "modern"

        # Color palette - vibrant and modern
        self.colors = {
            'background': '#FFFFFF',  # Clean white
            'primary': '#2C3E50',  # Dark blue-gray for text
            'accent': [
                '#3498DB',  # Bright blue
                '#E74C3C',  # Vibrant red
                '#2ECC71',  # Fresh green
                '#F39C12'  # Warm orange
            ],
            'text_primary': '#2C3E50',  # Same as primary
            'text_secondary': '#7F8C8D',  # Medium gray
            'background_alt': '#ECF0F1',  # Light gray for contrast
        }

        # Font configuration - clean and modern
        self.fonts = {
            'title': {
                'name': 'Arial',  # Fallback to Arial (more universally available)
                'size': 48,
                'bold': True,
                'color': self.colors['primary']
            },
            'subtitle': {
                'name': 'Arial',
                'size': 28,
                'bold': False,
                'color': self.colors['text_secondary']
            },
            'body': {
                'name': 'Arial',
                'size': 20,
                'bold': False,
                'color': self.colors['text_primary']
            },
            'code': {
                'name': 'Courier New',
                'size': 16,
                'bold': False,
                'color': self.colors['text_primary']
            }
        }

        # Spacing configuration (in inches)
        self.spacing = {
            'margin_top': 0.5,
            'margin_bottom': 0.5,
            'margin_left': 0.6,
            'margin_right': 0.6,
            'title_spacing': 0.4,
            'content_spacing': 0.25,
            'bullet_indent': 0.5,
            'line_spacing': 1.3,
            'accent_bar_width': 0.15,  # Width of decorative accent bar
        }

    def get_background_color(self) -> str:
        return self.colors['background']

    def get_accent_color(self, index: int = 0) -> str:
        accents = self.colors['accent']
        return accents[index % len(accents)]

    def get_title_font(self) -> Dict[str, Any]:
        return self.fonts['title']

    def get_body_font(self) -> Dict[str, Any]:
        return self.fonts['body']

    def get_subtitle_font(self) -> Dict[str, Any]:
        return self.fonts['subtitle']

    def get_code_font(self) -> Dict[str, Any]:
        return self.fonts['code']

    def get_background_alt_color(self) -> str:
        """Get alternative background color for contrast."""
        return self.colors['background_alt']


# Auto-register the modern theme
TemplateRegistry.register_theme('modern', ModernTheme)
