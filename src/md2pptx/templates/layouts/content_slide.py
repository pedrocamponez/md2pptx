"""
Content slide layout for standard slides with title and bullet points.
"""

from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor

from ..base import SlideLayout, TemplateTheme
from ...parsers.models import Slide as SlideData, ContentType
from ...utils.colors import hex_to_rgb
from ...utils.measurements import inches, pt
from ..registry import TemplateRegistry


class ContentSlideLayout(SlideLayout):
    """
    Standard content slide with title and bullet points.

    This is the most common slide layout, used for:
    - H2 headers with bullet points
    - Text content
    - Mixed content (text + bullets)
    """

    def __init__(self, theme: TemplateTheme):
        super().__init__(theme)
        self.layout_name = "content"

    def apply(self, prs, slide_data: SlideData):
        """Create a content slide with title and content."""
        # Create blank slide
        slide = self._get_blank_slide(prs)

        # Get slide dimensions
        slide_width = prs.slide_width
        slide_height = prs.slide_height

        # Apply background
        self._apply_background_color(slide, self.theme.get_background_color())

        # Add decorative accent bar on the left
        self._add_accent_bar(slide, slide_data.section_number, slide_height)

        # Add title
        self._create_title(slide, slide_data.title, slide_width)

        # Add content
        self._create_content(slide, slide_data.content_blocks, slide_width, slide_height)

        return slide

    def _add_accent_bar(self, slide, section_number: int, slide_height: int) -> None:
        """Add a decorative accent bar on the left side of the slide."""
        accent_width = self.theme.get_spacing('accent_bar_width', 0.15)

        left = Inches(0)
        top = Inches(0)
        width = Inches(accent_width)
        height = slide_height

        # Add rectangle shape
        shape = slide.shapes.add_shape(
            1,  # AutoShape type 1 is rectangle
            left, top, width, height
        )

        # Apply accent color based on section number
        accent_color = self.theme.get_accent_color(section_number)
        shape.fill.solid()
        shape.fill.fore_color.rgb = hex_to_rgb(accent_color)

        # No border
        shape.line.fill.background()

    def _create_title(self, slide, title: str, slide_width: int) -> None:
        """Create the title text box."""
        font_config = self.theme.get_title_font()
        margin_left = self.theme.get_spacing('margin_left', 0.6)
        margin_top = self.theme.get_spacing('margin_top', 0.5)
        accent_width = self.theme.get_spacing('accent_bar_width', 0.15)

        left = Inches(margin_left + accent_width)
        top = Inches(margin_top)
        width = slide_width - Inches(margin_left + accent_width + 0.5)
        height = Inches(1.2)

        textbox = slide.shapes.add_textbox(left, top, width, height)
        text_frame = textbox.text_frame
        text_frame.text = title
        text_frame.word_wrap = True

        # Apply font styling
        paragraph = text_frame.paragraphs[0]
        paragraph.font.name = font_config['name']
        paragraph.font.size = Pt(font_config['size'])
        paragraph.font.bold = font_config.get('bold', True)
        paragraph.font.color.rgb = hex_to_rgb(font_config['color'])
        paragraph.alignment = PP_ALIGN.LEFT

    def _create_content(self, slide, content_blocks, slide_width: int, slide_height: int) -> None:
        """Create the content area with blocks."""
        font_config = self.theme.get_body_font()
        margin_left = self.theme.get_spacing('margin_left', 0.6)
        accent_width = self.theme.get_spacing('accent_bar_width', 0.15)
        margin_right = self.theme.get_spacing('margin_right', 0.6)

        left = Inches(margin_left + accent_width + 0.1)
        top = Inches(2.0)
        width = slide_width - Inches(margin_left + accent_width + margin_right + 0.2)
        height = slide_height - Inches(2.5)

        textbox = slide.shapes.add_textbox(left, top, width, height)
        text_frame = textbox.text_frame
        text_frame.word_wrap = True
        text_frame.vertical_anchor = MSO_ANCHOR.TOP

        # Process each content block
        for i, block in enumerate(content_blocks):
            if block.type == ContentType.BULLET_LIST:
                self._add_bullets(text_frame, block.content, font_config, first=(i == 0))
            elif block.type == ContentType.TEXT:
                self._add_text(text_frame, block.content, font_config, first=(i == 0))
            elif block.type == ContentType.CODE:
                self._add_code(text_frame, block.content, first=(i == 0))
            elif block.type == ContentType.QUOTE:
                self._add_quote(text_frame, block.content, font_config, first=(i == 0))

    def _add_bullets(self, text_frame, content: str, font_config: dict, first: bool = False) -> None:
        """Add bullet points to the text frame."""
        lines = [line for line in content.split('\n') if line.strip()]

        for i, line in enumerate(lines):
            # Determine indent level based on leading spaces
            stripped = line.lstrip()
            indent_count = len(line) - len(stripped)
            level = min(indent_count // 2, 2)  # Max 3 levels (0, 1, 2)

            # Remove bullet markers if present
            clean_line = stripped.lstrip('-').lstrip('*').lstrip()
            if clean_line.startswith('•'):
                clean_line = clean_line[1:].lstrip()

            # Create paragraph
            if first and i == 0:
                p = text_frame.paragraphs[0]
            else:
                p = text_frame.add_paragraph()

            p.text = clean_line
            p.level = level
            p.font.name = font_config['name']
            p.font.size = Pt(font_config['size'])
            p.font.color.rgb = hex_to_rgb(font_config['color'])
            p.space_after = Pt(6)

    def _add_text(self, text_frame, content: str, font_config: dict, first: bool = False) -> None:
        """Add plain text to the text frame."""
        if first:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()

        p.text = content.strip()
        p.level = 0
        p.font.name = font_config['name']
        p.font.size = Pt(font_config['size'])
        p.font.color.rgb = hex_to_rgb(font_config['color'])
        p.space_after = Pt(12)

    def _add_code(self, text_frame, content: str, first: bool = False) -> None:
        """Add code block to the text frame."""
        code_font = self.theme.get_code_font()

        if first:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()

        p.text = content.strip()
        p.level = 0
        p.font.name = code_font['name']
        p.font.size = Pt(code_font['size'])
        p.font.color.rgb = hex_to_rgb(code_font['color'])
        p.space_after = Pt(12)

    def _add_quote(self, text_frame, content: str, font_config: dict, first: bool = False) -> None:
        """Add a quote to the text frame."""
        if first:
            p = text_frame.paragraphs[0]
        else:
            p = text_frame.add_paragraph()

        p.text = f'"{content.strip()}"'
        p.level = 0
        p.font.name = font_config['name']
        p.font.size = Pt(font_config['size'] - 2)
        p.font.italic = True
        p.font.color.rgb = hex_to_rgb(self.theme.get_text_color(secondary=True))
        p.space_after = Pt(12)


# Auto-register the content slide layout
TemplateRegistry.register_layout('content', ContentSlideLayout)
