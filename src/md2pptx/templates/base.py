"""
Abstract base classes for the template system.

This module defines the core abstractions for themes and layouts:
- TemplateTheme: Defines visual styling (colors, fonts, spacing)
- SlideLayout: Defines structural arrangement and content rendering
"""

from abc import ABC, abstractmethod
from typing import Dict, Any, Optional, List
from pptx.presentation import Presentation
from pptx.slide import Slide

from ..parsers.models import Slide as SlideData
from ..utils.colors import hex_to_rgb
from ..utils.exceptions import TemplateError


class TemplateTheme(ABC):
    """
    Abstract base class for visual themes.

    A theme defines the visual appearance:
    - Color schemes (background, primary, accents)
    - Font families and sizes
    - Spacing and margins
    - Visual styling preferences

    Themes are separate from layouts - they define the "what"
    while layouts define the "how".
    """

    def __init__(self):
        """Initialize the theme with default values."""
        self.name = "base"
        self.colors: Dict[str, Any] = {}
        self.fonts: Dict[str, Dict[str, Any]] = {}
        self.spacing: Dict[str, float] = {}

    @abstractmethod
    def get_background_color(self) -> str:
        """
        Get the primary background color as hex string.

        Returns:
            Hex color string (e.g., "#FFFFFF")
        """
        pass

    @abstractmethod
    def get_accent_color(self, index: int = 0) -> str:
        """
        Get an accent color by index.

        Themes can have multiple accent colors for variety.
        The index wraps around if it exceeds available colors.

        Args:
            index: Index of the accent color (0-based)

        Returns:
            Hex color string
        """
        pass

    @abstractmethod
    def get_title_font(self) -> Dict[str, Any]:
        """
        Get title font configuration.

        Returns:
            Dictionary with keys: name, size, bold, color
        """
        pass

    @abstractmethod
    def get_body_font(self) -> Dict[str, Any]:
        """
        Get body text font configuration.

        Returns:
            Dictionary with keys: name, size, bold, color
        """
        pass

    def get_subtitle_font(self) -> Dict[str, Any]:
        """
        Get subtitle font configuration.

        Default implementation returns a variation of title font.
        Override for custom subtitle styling.

        Returns:
            Dictionary with keys: name, size, bold, color
        """
        title_font = self.get_title_font()
        return {
            'name': title_font['name'],
            'size': int(title_font['size'] * 0.6),
            'bold': False,
            'color': self.colors.get('text_secondary', title_font.get('color', '#666666'))
        }

    def get_code_font(self) -> Dict[str, Any]:
        """
        Get code font configuration.

        Default implementation uses a monospace font.
        Override for custom code styling.

        Returns:
            Dictionary with keys: name, size, bold, color
        """
        return {
            'name': 'Courier New',
            'size': 14,
            'bold': False,
            'color': self.colors.get('text_primary', '#000000')
        }

    def get_primary_color(self) -> str:
        """
        Get the primary theme color.

        Returns:
            Hex color string
        """
        return self.colors.get('primary', '#000000')

    def get_text_color(self, secondary: bool = False) -> str:
        """
        Get text color (primary or secondary).

        Args:
            secondary: If True, return secondary text color

        Returns:
            Hex color string
        """
        if secondary:
            return self.colors.get('text_secondary', '#666666')
        return self.colors.get('text_primary', '#000000')

    def get_spacing(self, key: str, default: float = 0.5) -> float:
        """
        Get a spacing value by key.

        Args:
            key: Spacing key (e.g., 'margin_top', 'padding_left')
            default: Default value if key not found

        Returns:
            Spacing value in inches
        """
        return self.spacing.get(key, default)

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(name='{self.name}')>"


class SlideLayout(ABC):
    """
    Abstract base class for slide layouts.

    A layout defines the structural arrangement:
    - Positioning of elements (title, content, images)
    - How to render different content types
    - Spatial organization of the slide

    Layouts use themes for styling but are independent of them.
    """

    def __init__(self, theme: TemplateTheme):
        """
        Initialize the layout with a theme.

        Args:
            theme: The theme to use for visual styling
        """
        self.theme = theme
        self.layout_name = "base"

    @abstractmethod
    def apply(self, prs: Presentation, slide_data: SlideData) -> Slide:
        """
        Apply this layout to create a PowerPoint slide.

        This is the main method that creates and returns a slide.
        Implementations should:
        1. Create a blank slide
        2. Apply background and styling
        3. Add title
        4. Add content based on content_blocks
        5. Return the created slide

        Args:
            prs: python-pptx Presentation object
            slide_data: Parsed slide data with title and content

        Returns:
            Created PowerPoint slide

        Raises:
            TemplateError: If slide creation fails
        """
        pass

    def _get_blank_slide(self, prs: Presentation) -> Slide:
        """
        Get a blank slide from the presentation.

        Args:
            prs: python-pptx Presentation object

        Returns:
            Blank slide
        """
        blank_layout = prs.slide_layouts[6]  # Layout index 6 is typically blank
        return prs.slides.add_slide(blank_layout)

    def _apply_background_color(self, slide: Slide, color: str) -> None:
        """
        Apply solid background color to slide.

        Args:
            slide: The slide to modify
            color: Hex color string
        """
        try:
            background = slide.background
            fill = background.fill
            fill.solid()
            fill.fore_color.rgb = hex_to_rgb(color)
        except Exception as e:
            raise TemplateError(f"Failed to apply background color: {str(e)}")

    def _hex_to_rgb(self, hex_color: str):
        """
        Convert hex color to RGB (convenience method).

        Args:
            hex_color: Hex color string

        Returns:
            RGBColor object
        """
        return hex_to_rgb(hex_color)

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__}(layout='{self.layout_name}', " \
               f"theme='{self.theme.name}')>"


class BaseTheme(TemplateTheme):
    """
    A basic concrete theme implementation for reference.

    This serves as an example and fallback theme.
    """

    def __init__(self):
        super().__init__()
        self.name = "base"

        self.colors = {
            'background': '#FFFFFF',
            'primary': '#333333',
            'accent': ['#0066CC', '#00AA66', '#CC6600'],
            'text_primary': '#000000',
            'text_secondary': '#666666',
        }

        self.fonts = {
            'title': {
                'name': 'Arial',
                'size': 44,
                'bold': True,
                'color': '#333333'
            },
            'body': {
                'name': 'Arial',
                'size': 18,
                'bold': False,
                'color': '#000000'
            }
        }

        self.spacing = {
            'margin_top': 0.5,
            'margin_bottom': 0.5,
            'margin_left': 0.5,
            'margin_right': 0.5,
            'title_spacing': 0.3,
            'content_spacing': 0.2,
            'bullet_indent': 0.5,
            'line_spacing': 1.2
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
