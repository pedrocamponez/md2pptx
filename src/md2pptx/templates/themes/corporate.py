"""
Corporate theme with professional colors and traditional design.
"""

from typing import Dict, Any
from ..base import TemplateTheme
from ..registry import TemplateRegistry


class CorporateTheme(TemplateTheme):
    """
    Professional corporate theme with traditional business colors.

    Features:
    - Professional blue and gray color scheme
    - Traditional serif or professional fonts
    - Conservative, business-appropriate design
    - Formal and trustworthy appearance
    """

    def __init__(self):
        super().__init__()
        self.name = "corporate"

        # Color palette - professional and corporate
        self.colors = {
            'background': '#FFFFFF',  # White
            'primary': '#003366',  # Deep corporate blue
            'accent': [
                '#0066CC',  # Professional blue
                '#336699',  # Medium blue
                '#999999',  # Corporate gray
                '#666666'  # Dark gray
            ],
            'text_primary': '#333333',  # Dark gray for readability
            'text_secondary': '#666666',  # Medium gray
            'header_bg': '#F5F5F5',  # Light gray background
        }

        # Font configuration - professional and traditional
        self.fonts = {
            'title': {
                'name': 'Calibri',  # Professional sans-serif
                'size': 44,
                'bold': True,
                'color': self.colors['primary']
            },
            'subtitle': {
                'name': 'Calibri',
                'size': 26,
                'bold': False,
                'color': self.colors['text_secondary']
            },
            'body': {
                'name': 'Calibri',
                'size': 18,
                'bold': False,
                'color': self.colors['text_primary']
            },
            'code': {
                'name': 'Consolas',  # Professional monospace
                'size': 14,
                'bold': False,
                'color': self.colors['text_primary']
            }
        }

        # Spacing configuration - balanced and professional
        self.spacing = {
            'margin_top': 0.5,
            'margin_bottom': 0.5,
            'margin_left': 0.75,
            'margin_right': 0.75,
            'title_spacing': 0.35,
            'content_spacing': 0.2,
            'bullet_indent': 0.5,
            'line_spacing': 1.25,
            'accent_bar_width': 0.2,  # Solid accent bar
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

    def get_header_background_color(self) -> str:
        """Get background color for header areas."""
        return self.colors['header_bg']


# Auto-register the corporate theme
TemplateRegistry.register_theme('corporate', CorporateTheme)
