"""
Minimal theme with clean design and subtle colors.
"""

from typing import Dict, Any
from ..base import TemplateTheme
from ..registry import TemplateRegistry


class MinimalTheme(TemplateTheme):
    """
    Minimal, clean theme with lots of white space and subtle colors.

    Features:
    - Subtle, muted color palette
    - Lots of white space
    - Simple, elegant typography
    - Focus on content over decoration
    """

    def __init__(self):
        super().__init__()
        self.name = "minimal"

        # Color palette - subtle and minimal
        self.colors = {
            'background': '#FFFFFF',  # Pure white
            'primary': '#1A1A1A',  # Almost black for text
            'accent': [
                '#4A90E2',  # Soft blue
                '#E8E8E8',  # Very light gray
                '#B8B8B8',  # Medium gray
                '#6C6C6C'  # Dark gray
            ],
            'text_primary': '#1A1A1A',
            'text_secondary': '#999999',  # Light gray
            'line_color': '#E0E0E0',  # Very light gray for lines
        }

        # Font configuration - clean and simple
        self.fonts = {
            'title': {
                'name': 'Arial',
                'size': 42,
                'bold': False,  # Not bold for minimal look
                'color': self.colors['primary']
            },
            'subtitle': {
                'name': 'Arial',
                'size': 24,
                'bold': False,
                'color': self.colors['text_secondary']
            },
            'body': {
                'name': 'Arial',
                'size': 18,
                'bold': False,
                'color': self.colors['text_primary']
            },
            'code': {
                'name': 'Courier New',
                'size': 14,
                'bold': False,
                'color': self.colors['text_primary']
            }
        }

        # Spacing configuration - generous spacing for minimal look
        self.spacing = {
            'margin_top': 0.8,
            'margin_bottom': 0.8,
            'margin_left': 0.8,
            'margin_right': 0.8,
            'title_spacing': 0.5,
            'content_spacing': 0.3,
            'bullet_indent': 0.4,
            'line_spacing': 1.5,
            'accent_bar_width': 0.05,  # Very thin accent bar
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


# Auto-register the minimal theme
TemplateRegistry.register_theme('minimal', MinimalTheme)
