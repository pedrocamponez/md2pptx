"""
Slide builder for creating PowerPoint slides from parsed data.
"""

from typing import Optional
from pptx.presentation import Presentation

from ..parsers.models import Presentation as PresentationData, Section, Slide as SlideData
from ..templates.manager import TemplateManager
from ..utils.exceptions import ConversionError


class SlideBuilder:
    """
    Builds PowerPoint slides from parsed presentation data.

    Responsibilities:
    - Coordinate template application across sections
    - Handle section transitions
    - Apply consistent styling within sections
    - Manage slide creation workflow
    """

    def __init__(self, template_manager: TemplateManager):
        """
        Initialize the slide builder.

        Args:
            template_manager: Manager for themes and layouts
        """
        self.template_manager = template_manager
        self._slide_count = 0

    def build(self, pptx: Presentation, presentation_data: PresentationData) -> None:
        """
        Build all slides in the presentation.

        Args:
            pptx: python-pptx Presentation object to add slides to
            presentation_data: Parsed presentation data

        Raises:
            ConversionError: If slide creation fails
        """
        try:
            self._slide_count = 0

            # Build slides for each section
            for section in presentation_data.sections:
                self._build_section(pptx, section)

        except Exception as e:
            raise ConversionError(f"Failed to build slides: {str(e)}")

    def _build_section(self, pptx: Presentation, section: Section) -> None:
        """
        Build all slides for a section.

        Args:
            pptx: python-pptx Presentation object
            section: Section data
        """
        # Get theme for this section
        theme = self.template_manager.get_theme_for_section(section.section_number)

        # Create section title slide (from H1)
        self._create_section_title_slide(pptx, section, theme)

        # Create content slides (from H2s)
        for slide_data in section.slides:
            self._create_content_slide(pptx, slide_data, theme, section.section_number)

    def _create_section_title_slide(
        self,
        pptx: Presentation,
        section: Section,
        theme
    ) -> None:
        """
        Create a section title slide from H1 header.

        Args:
            pptx: python-pptx Presentation object
            section: Section data
            theme: Theme to use
        """
        # Create slide data for section title
        title_slide_data = SlideData(
            title=section.title,
            level=1,
            layout_type='title',
            section_number=section.section_number
        )

        # Get title layout
        layout = self.template_manager.get_layout('title', theme)

        # Apply layout to create slide
        try:
            layout.apply(pptx, title_slide_data)
            self._slide_count += 1
        except Exception as e:
            raise ConversionError(
                f"Failed to create section title slide '{section.title}': {str(e)}"
            )

    def _create_content_slide(
        self,
        pptx: Presentation,
        slide_data: SlideData,
        theme,
        section_number: int
    ) -> None:
        """
        Create a content slide.

        Args:
            pptx: python-pptx Presentation object
            slide_data: Slide data
            theme: Theme to use
            section_number: Section number for accent color
        """
        # Set section number for accent color selection
        slide_data.section_number = section_number

        # Get appropriate layout based on slide type
        layout = self.template_manager.get_layout(slide_data.layout_type, theme)

        # Apply layout to create slide
        try:
            layout.apply(pptx, slide_data)
            self._slide_count += 1
        except Exception as e:
            raise ConversionError(
                f"Failed to create slide '{slide_data.title}': {str(e)}"
            )

    def get_slide_count(self) -> int:
        """Get the total number of slides created."""
        return self._slide_count

    def reset(self) -> None:
        """Reset the slide count."""
        self._slide_count = 0

    def __repr__(self) -> str:
        return f"<SlideBuilder(slides_created={self._slide_count})>"
