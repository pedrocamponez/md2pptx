"""
Markdown parser for converting markdown text to presentation data models.
"""

from typing import List, Optional, Dict, Any
from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

from .models import (
    Presentation, Section, Slide, ContentBlock, ContentType,
    create_bullet_list_block, create_numbered_list_block,
    create_code_block, create_image_block, create_text_block,
    create_table_block, create_quote_block
)
from ..utils.exceptions import ParseError


class MarkdownParser:
    """
    Parses markdown files into structured Presentation objects.

    The parser follows these rules:
    - H1 headers (#) create section boundaries
    - H2 headers (##) create new slides
    - Content between headers becomes slide content
    - Smart layout detection based on content type
    """

    def __init__(self, config: Optional[Dict[str, Any]] = None):
        """
        Initialize the markdown parser.

        Args:
            config: Optional configuration dictionary
        """
        self.config = config or {}
        self.md = MarkdownIt("commonmark", {"breaks": True, "html": False})
        self.md.enable(["table", "strikethrough"])

        # Configuration options
        self.h1_as_sections = self.config.get('h1_as_sections', True)
        self.h2_as_slides = self.config.get('h2_as_slides', True)
        self.smart_layout = self.config.get('smart_layout', True)

    def parse(self, markdown_text: str) -> Presentation:
        """
        Parse markdown text into a Presentation object.

        Args:
            markdown_text: The markdown content as a string

        Returns:
            Presentation object with structured data

        Raises:
            ParseError: If markdown parsing fails
        """
        try:
            # Parse markdown to tokens
            tokens = self.md.parse(markdown_text)

            # Extract title (first H1 or default)
            title = self._extract_title(tokens)

            # Create presentation
            presentation = Presentation(title=title)

            # Parse sections
            sections = self._parse_sections(tokens)

            for section in sections:
                presentation.add_section(section)

            return presentation

        except Exception as e:
            raise ParseError(f"Failed to parse markdown: {str(e)}")

    def _extract_title(self, tokens: List) -> str:
        """Extract presentation title from tokens (first H1 if present)."""
        for i, token in enumerate(tokens):
            if token.type == "heading_open" and token.tag == "h1":
                # Find the inline token with the title text
                if i + 1 < len(tokens) and tokens[i + 1].type == "inline":
                    return tokens[i + 1].content
        return "Untitled Presentation"

    def _parse_sections(self, tokens: List) -> List[Section]:
        """
        Parse tokens into sections.

        Each H1 creates a new section. Content before the first H1
        goes into a default "Introduction" section.
        """
        sections = []
        current_section = None
        current_slide = None
        i = 0

        while i < len(tokens):
            token = tokens[i]

            # H1 - Start new section
            if token.type == "heading_open" and token.tag == "h1":
                # Save previous section if exists
                if current_section and (current_section.slides or current_slide):
                    if current_slide and not current_slide.is_empty():
                        current_section.add_slide(current_slide)
                    sections.append(current_section)

                # Create new section
                section_title = tokens[i + 1].content if i + 1 < len(tokens) else "Untitled Section"
                current_section = Section(title=section_title)
                current_slide = None
                i += 3  # Skip heading_open, inline, heading_close
                continue

            # H2 - Start new slide
            elif token.type == "heading_open" and token.tag == "h2":
                # If we don't have a section yet, create a default one
                if current_section is None:
                    current_section = Section(title="Introduction")

                # Save previous slide if exists
                if current_slide and not current_slide.is_empty():
                    current_section.add_slide(current_slide)

                # Create new slide
                slide_title = tokens[i + 1].content if i + 1 < len(tokens) else "Untitled Slide"
                current_slide = Slide(title=slide_title, level=2)
                i += 3  # Skip heading_open, inline, heading_close
                continue

            # Content - Add to current slide
            else:
                if current_section is None:
                    current_section = Section(title="Introduction")
                if current_slide is None:
                    current_slide = Slide(title=current_section.title, level=1)

                # Parse content block
                content_block = self._parse_content_block(token, tokens, i)
                if content_block:
                    current_slide.content_blocks.append(content_block)

            i += 1

        # Save last slide and section
        if current_slide and not current_slide.is_empty():
            if current_section is None:
                current_section = Section(title="Introduction")
            current_section.add_slide(current_slide)

        if current_section:
            sections.append(current_section)

        # Infer layout types if smart layout is enabled
        if self.smart_layout:
            for section in sections:
                for slide in section.slides:
                    slide.layout_type = self._infer_layout_type(slide)

        return sections

    def _parse_content_block(self, token, tokens: List, index: int) -> Optional[ContentBlock]:
        """Parse a single content block from tokens."""

        # Bullet list
        if token.type == "bullet_list_open":
            content = self._extract_list_content(tokens, index, "bullet_list")
            return create_bullet_list_block(content)

        # Numbered list
        elif token.type == "ordered_list_open":
            content = self._extract_list_content(tokens, index, "ordered_list")
            return create_numbered_list_block(content)

        # Code block
        elif token.type == "fence" or token.type == "code_block":
            language = token.info if hasattr(token, 'info') else ""
            return create_code_block(token.content, language)

        # Image
        elif token.type == "inline":
            # Check for images in inline content
            for child_token in getattr(token, 'children', []):
                if child_token.type == "image":
                    alt_text = self._get_image_alt_text(child_token)
                    image_src = getattr(child_token, 'attrGet', lambda x: '')('src') or ''
                    if image_src:
                        return create_image_block(image_src, alt_text)

        # Paragraph (text)
        elif token.type == "paragraph_open":
            if index + 1 < len(tokens) and tokens[index + 1].type == "inline":
                # Check if this inline contains an image (handled separately)
                inline_token = tokens[index + 1]
                has_image = any(
                    child.type == "image"
                    for child in getattr(inline_token, 'children', [])
                )
                if not has_image:
                    content = tokens[index + 1].content
                    if content.strip():
                        return create_text_block(content)

        # Table
        elif token.type == "table_open":
            content = self._extract_table_content(tokens, index)
            if content:
                return create_table_block(content)

        # Blockquote
        elif token.type == "blockquote_open":
            content = self._extract_blockquote_content(tokens, index)
            if content:
                return create_quote_block(content)

        return None

    def _extract_list_content(self, tokens: List, start_index: int, list_type: str) -> str:
        """Extract content from a bullet or numbered list."""
        content_lines = []
        i = start_index + 1
        depth = 0
        close_tag = f"{list_type}_close"

        while i < len(tokens):
            token = tokens[i]

            if token.type == f"{list_type}_open":
                depth += 1
            elif token.type == close_tag:
                if depth == 0:
                    break
                depth -= 1
            elif token.type == "list_item_open":
                indent = "  " * depth
                # Get the inline content
                if i + 2 < len(tokens) and tokens[i + 2].type == "inline":
                    list_marker = "-" if list_type == "bullet_list" else f"{len(content_lines) + 1}."
                    content_lines.append(f"{indent}{list_marker} {tokens[i + 2].content}")

            i += 1

        return "\n".join(content_lines)

    def _extract_table_content(self, tokens: List, start_index: int) -> str:
        """Extract content from a table."""
        # For now, return a simple representation
        # Could be enhanced to parse table structure
        return "[Table content]"

    def _extract_blockquote_content(self, tokens: List, start_index: int) -> str:
        """Extract content from a blockquote."""
        content_parts = []
        i = start_index + 1

        while i < len(tokens):
            token = tokens[i]
            if token.type == "blockquote_close":
                break
            elif token.type == "inline":
                content_parts.append(token.content)
            i += 1

        return " ".join(content_parts)

    def _get_image_alt_text(self, image_token) -> str:
        """Get alt text from image token."""
        for child in getattr(image_token, 'children', []):
            if child.type == "text":
                return child.content
        return ""

    def _infer_layout_type(self, slide: Slide) -> str:
        """
        Infer the best layout type based on slide content.

        Layout types:
        - "title": Section title slides (H1)
        - "content": Standard content slides (H2 with bullets/text)
        - "image": Image-focused slides
        - "code": Code block slides
        - "table": Table slides
        """
        # Title slide (level 1)
        if slide.level == 1:
            return "title"

        # Check content types
        if slide.has_content_type(ContentType.CODE):
            return "code"

        if slide.has_content_type(ContentType.IMAGE):
            # If only image or image-dominant
            image_blocks = slide.get_content_by_type(ContentType.IMAGE)
            if len(image_blocks) >= len(slide.content_blocks) / 2:
                return "image"

        if slide.has_content_type(ContentType.TABLE):
            return "table"

        # Default to content layout
        return "content"


class MarkdownValidator:
    """Validates markdown structure before conversion."""

    def validate(self, markdown_text: str) -> tuple[bool, List[str]]:
        """
        Validate markdown structure.

        Args:
            markdown_text: The markdown content to validate

        Returns:
            Tuple of (is_valid, list_of_warnings)
        """
        warnings = []

        # Check for at least one H1 or H2
        if not ('# ' in markdown_text or '## ' in markdown_text):
            warnings.append("No headers found - presentation may lack structure")

        # Check minimum content length
        if len(markdown_text.strip()) < 20:
            warnings.append("Markdown content is very short")

        # Check for empty sections
        sections = markdown_text.split('\n# ')
        for i, section in enumerate(sections[1:], 1):  # Skip first split
            if len(section.strip()) < 10:
                warnings.append(f"Section {i} appears empty or very short")

        return len(warnings) == 0, warnings
