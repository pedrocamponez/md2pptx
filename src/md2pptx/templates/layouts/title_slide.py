"""
Title slide layout for section titles (H1 headers).
"""

from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

from ..base import SlideLayout, TemplateTheme
from ...parsers.models import Slide as SlideData
from ...utils.colors import hex_to_rgb
from ...utils.measurements import center_horizontal, center_vertical
from ..registry import TemplateRegistry


class TitleSlideLayout(SlideLayout):
    """
    Title slide layout for section dividers.

    Used for:
    - H1 headers (section boundaries)
    - Section title slides
    - Divider slides between content sections

    Features large, centered text with optional subtitle.
    """

    def __init__(self, theme: TemplateTheme):
        super().__init__(theme)
        self.layout_name = "title"

    def apply(self, prs, slide_data: SlideData):
        """Create a title slide."""
        # Create blank slide
        slide = self._get_blank_slide(prs)

        # Get slide dimensions
        slide_width = prs.slide_width
        slide_height = prs.slide_height

        # Apply background
        self._apply_background_color(slide, self.theme.get_background_color())

        # Add large accent stripe across the middle (optional)
        self._add_accent_stripe(slide, slide_data.section_number, slide_width, slide_height)

        # Add centered title
        self._create_centered_title(slide, slide_data.title, slide_width, slide_height)

        # Add subtitle if there's content
        if slide_data.content_blocks:
            subtitle_text = self._extract_subtitle(slide_data)
            if subtitle_text:
                self._create_subtitle(slide, subtitle_text, slide_width, slide_height)

        return slide

    def _add_accent_stripe(self, slide, section_number: int, slide_width: int, slide_height: int) -> None:
        """Add a horizontal accent stripe across the slide."""
        stripe_height = Inches(0.3)

        left = Inches(0)
        top = (slide_height - stripe_height) // 2 + Inches(1.5)  # Slightly below center
        width = slide_width
        height = stripe_height

        # Add rectangle shape
        shape = slide.shapes.add_shape(
            1,  # Rectangle
            left, top, width, height
        )

        # Apply accent color
        accent_color = self.theme.get_accent_color(section_number)
        shape.fill.solid()
        shape.fill.fore_color.rgb = hex_to_rgb(accent_color)

        # No border
        shape.line.fill.background()

    def _create_centered_title(self, slide, title: str, slide_width: int, slide_height: int) -> None:
        """Create a large, centered title."""
        font_config = self.theme.get_title_font()

        # Make title larger for section slides
        title_size = int(font_config['size'] * 1.3)

        left = Inches(1)
        top = (slide_height // 2) - Inches(0.8)  # Slightly above center
        width = slide_width - Inches(2)
        height = Inches(1.5)

        textbox = slide.shapes.add_textbox(left, top, width, height)
        text_frame = textbox.text_frame
        text_frame.text = title
        text_frame.word_wrap = True
        text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE

        # Apply font styling
        paragraph = text_frame.paragraphs[0]
        paragraph.font.name = font_config['name']
        paragraph.font.size = Pt(title_size)
        paragraph.font.bold = font_config.get('bold', True)
        paragraph.font.color.rgb = hex_to_rgb(font_config['color'])
        paragraph.alignment = PP_ALIGN.CENTER

    def _create_subtitle(self, slide, subtitle: str, slide_width: int, slide_height: int) -> None:
        """Create a centered subtitle below the title."""
        font_config = self.theme.get_subtitle_font()

        left = Inches(1.5)
        top = (slide_height // 2) + Inches(0.8)  # Below title
        width = slide_width - Inches(3)
        height = Inches(1)

        textbox = slide.shapes.add_textbox(left, top, width, height)
        text_frame = textbox.text_frame
        text_frame.text = subtitle
        text_frame.word_wrap = True
        text_frame.vertical_anchor = MSO_ANCHOR.TOP

        # Apply font styling
        paragraph = text_frame.paragraphs[0]
        paragraph.font.name = font_config['name']
        paragraph.font.size = Pt(font_config['size'])
        paragraph.font.bold = font_config.get('bold', False)
        paragraph.font.color.rgb = hex_to_rgb(font_config['color'])
        paragraph.alignment = PP_ALIGN.CENTER

    def _extract_subtitle(self, slide_data: SlideData) -> str:
        """Extract subtitle from content blocks if available."""
        # Use first text block as subtitle
        for block in slide_data.content_blocks:
            if block.content.strip():
                return block.content.strip()[:200]  # Limit subtitle length
        return ""


# Auto-register the title slide layout
TemplateRegistry.register_layout('title', TitleSlideLayout)
