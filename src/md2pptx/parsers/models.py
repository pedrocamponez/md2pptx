"""
Data models for markdown-to-PowerPoint conversion.

These models represent the structured presentation data extracted from markdown.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from enum import Enum


class ContentType(Enum):
    """Types of content that can appear in a slide."""
    TEXT = "text"
    BULLET_LIST = "bullet_list"
    NUMBERED_LIST = "numbered_list"
    CODE = "code"
    IMAGE = "image"
    TABLE = "table"
    QUOTE = "quote"


@dataclass
class ContentBlock:
    """
    Represents a block of content within a slide.

    Attributes:
        type: The type of content (bullet list, code, image, etc.)
        content: The actual content as a string
        metadata: Additional information (e.g., language for code, alt text for images)
    """
    type: ContentType
    content: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __repr__(self) -> str:
        content_preview = self.content[:50] + "..." if len(self.content) > 50 else self.content
        return f"ContentBlock(type={self.type.value}, content='{content_preview}')"


@dataclass
class Slide:
    """
    Represents a single slide in the presentation.

    Attributes:
        title: The slide title (from H2 or H3 header)
        level: Header level (1 for H1, 2 for H2, etc.)
        content_blocks: List of content blocks on this slide
        layout_type: The layout to use ("title", "content", "image", "code", etc.)
        notes: Speaker notes for this slide
        section_number: Which section this slide belongs to (set by builder)
    """
    title: str
    level: int
    content_blocks: List[ContentBlock] = field(default_factory=list)
    layout_type: str = "content"
    notes: Optional[str] = None
    section_number: int = 0

    def has_content_type(self, content_type: ContentType) -> bool:
        """Check if slide contains a specific content type."""
        return any(block.type == content_type for block in self.content_blocks)

    def get_content_by_type(self, content_type: ContentType) -> List[ContentBlock]:
        """Get all content blocks of a specific type."""
        return [block for block in self.content_blocks if block.type == content_type]

    def is_empty(self) -> bool:
        """Check if slide has no content."""
        return len(self.content_blocks) == 0

    def __repr__(self) -> str:
        return f"Slide(title='{self.title}', level={self.level}, " \
               f"blocks={len(self.content_blocks)}, layout='{self.layout_type}')"


@dataclass
class Section:
    """
    Represents a section of the presentation (group of slides under an H1 header).

    Attributes:
        title: The section title (from H1 header)
        slides: List of slides in this section
        section_number: The index of this section (0-based)
        theme_index: Which theme to apply to this section (set by template manager)
    """
    title: str
    slides: List[Slide] = field(default_factory=list)
    section_number: int = 0
    theme_index: int = 0

    def add_slide(self, slide: Slide) -> None:
        """Add a slide to this section."""
        slide.section_number = self.section_number
        self.slides.append(slide)

    def get_slide_count(self) -> int:
        """Get the number of slides in this section."""
        return len(self.slides)

    def is_empty(self) -> bool:
        """Check if section has no slides."""
        return len(self.slides) == 0

    def __repr__(self) -> str:
        return f"Section(title='{self.title}', number={self.section_number}, " \
               f"slides={len(self.slides)})"


@dataclass
class Presentation:
    """
    Represents the complete presentation.

    Attributes:
        title: The presentation title (usually from first H1 or filename)
        sections: List of sections in the presentation
        metadata: Additional presentation metadata (author, date, etc.)
    """
    title: str
    sections: List[Section] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def add_section(self, section: Section) -> None:
        """Add a section to the presentation."""
        section.section_number = len(self.sections)
        self.sections.append(section)

    def get_section_count(self) -> int:
        """Get the number of sections."""
        return len(self.sections)

    def get_total_slide_count(self) -> int:
        """Get the total number of slides across all sections."""
        return sum(section.get_slide_count() for section in self.sections)

    def get_section_by_number(self, number: int) -> Optional[Section]:
        """Get a section by its number."""
        if 0 <= number < len(self.sections):
            return self.sections[number]
        return None

    def __repr__(self) -> str:
        return f"Presentation(title='{self.title}', sections={len(self.sections)}, " \
               f"total_slides={self.get_total_slide_count()})"


# Helper functions for creating common content types

def create_text_block(content: str) -> ContentBlock:
    """Create a text content block."""
    return ContentBlock(type=ContentType.TEXT, content=content)


def create_bullet_list_block(content: str) -> ContentBlock:
    """Create a bullet list content block."""
    return ContentBlock(type=ContentType.BULLET_LIST, content=content)


def create_numbered_list_block(content: str) -> ContentBlock:
    """Create a numbered list content block."""
    return ContentBlock(type=ContentType.NUMBERED_LIST, content=content)


def create_code_block(content: str, language: str = "") -> ContentBlock:
    """Create a code block with optional language specification."""
    return ContentBlock(
        type=ContentType.CODE,
        content=content,
        metadata={"language": language}
    )


def create_image_block(path: str, alt_text: str = "") -> ContentBlock:
    """Create an image block with path and optional alt text."""
    return ContentBlock(
        type=ContentType.IMAGE,
        content=path,
        metadata={"alt_text": alt_text}
    )


def create_table_block(content: str) -> ContentBlock:
    """Create a table content block."""
    return ContentBlock(type=ContentType.TABLE, content=content)


def create_quote_block(content: str, author: str = "") -> ContentBlock:
    """Create a quote block with optional author."""
    return ContentBlock(
        type=ContentType.QUOTE,
        content=content,
        metadata={"author": author}
    )
