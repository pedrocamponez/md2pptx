"""
Main converter for markdown to PowerPoint conversion.
"""

from pathlib import Path
from typing import Optional
from pptx import Presentation as PptxPresentation

from .parsers.markdown_parser import MarkdownParser, MarkdownValidator
from .templates.manager import create_template_manager
from .builders.slide_builder import SlideBuilder
from .config.settings import Settings
from .utils.exceptions import ConversionError
from .templates import themes  # Import to register themes
from .templates import layouts  # Import to register layouts


class Converter:
    """
    Main orchestrator for markdown to PowerPoint conversion.

    Workflow:
    1. Parse markdown → Presentation data model
    2. Load configuration and themes
    3. Initialize template manager with rotation strategy
    4. Build slides using slide builder
    5. Save PowerPoint file
    """

    def __init__(self, config_path: Optional[str] = None, settings: Optional[Settings] = None):
        """
        Initialize the converter.

        Args:
            config_path: Path to configuration YAML file (optional)
            settings: Settings object (optional, overrides config_path)
        """
        # Load settings
        if settings:
            self.settings = settings
        else:
            self.settings = Settings.load(config_path)

        # Initialize components
        self.parser = MarkdownParser(self.settings.parser_config)
        self.validator = MarkdownValidator()
        self.template_manager = self._initialize_template_manager()
        self.slide_builder = SlideBuilder(self.template_manager)

    def convert(self, markdown_path: str, output_path: str, validate: bool = True) -> Path:
        """
        Convert markdown file to PowerPoint presentation.

        Args:
            markdown_path: Path to input markdown file
            output_path: Path for output .pptx file
            validate: Whether to validate markdown before conversion

        Returns:
            Path to created presentation

        Raises:
            ConversionError: If conversion fails
        """
        try:
            # Read markdown file
            markdown_path_obj = Path(markdown_path)
            if not markdown_path_obj.exists():
                raise ConversionError(f"Markdown file not found: {markdown_path}")

            with open(markdown_path_obj, 'r', encoding='utf-8') as f:
                markdown_text = f.read()

            # Validate markdown (optional)
            if validate:
                is_valid, warnings = self.validator.validate(markdown_text)
                if warnings:
                    print(f"⚠️  Validation warnings for {markdown_path}:")
                    for warning in warnings:
                        print(f"   - {warning}")

            # Parse markdown to data model
            presentation_data = self.parser.parse(markdown_text)

            # Create PowerPoint presentation
            pptx = PptxPresentation()
            pptx.slide_width = self.settings.slide_width
            pptx.slide_height = self.settings.slide_height

            # Set presentation metadata
            if hasattr(pptx.core_properties, 'author'):
                pptx.core_properties.author = self.settings.author
            if hasattr(pptx.core_properties, 'title'):
                pptx.core_properties.title = presentation_data.title
            if self.settings.company and hasattr(pptx.core_properties, 'company'):
                pptx.core_properties.company = self.settings.company

            # Build slides
            self.slide_builder.build(pptx, presentation_data)

            # Save presentation
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)
            pptx.save(str(output))

            return output

        except Exception as e:
            raise ConversionError(f"Conversion failed: {str(e)}")

    def convert_text(self, markdown_text: str, output_path: str) -> Path:
        """
        Convert markdown text (not file) to PowerPoint presentation.

        Args:
            markdown_text: Markdown content as string
            output_path: Path for output .pptx file

        Returns:
            Path to created presentation

        Raises:
            ConversionError: If conversion fails
        """
        try:
            # Parse markdown to data model
            presentation_data = self.parser.parse(markdown_text)

            # Create PowerPoint presentation
            pptx = PptxPresentation()
            pptx.slide_width = self.settings.slide_width
            pptx.slide_height = self.settings.slide_height

            # Set presentation metadata
            if hasattr(pptx.core_properties, 'author'):
                pptx.core_properties.author = self.settings.author
            if hasattr(pptx.core_properties, 'title'):
                pptx.core_properties.title = presentation_data.title

            # Build slides
            self.slide_builder.build(pptx, presentation_data)

            # Save presentation
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)
            pptx.save(str(output))

            return output

        except Exception as e:
            raise ConversionError(f"Conversion failed: {str(e)}")

    def _initialize_template_manager(self):
        """Initialize the template manager with configured themes."""
        return create_template_manager(
            theme_names=self.settings.themes,
            rotation_strategy=self.settings.rotation_strategy
        )

    def get_stats(self) -> dict:
        """
        Get conversion statistics.

        Returns:
            Dictionary with statistics
        """
        return {
            'slides_created': self.slide_builder.get_slide_count(),
            'themes_used': self.template_manager.get_theme_names(),
            'rotation_strategy': self.settings.rotation_strategy,
        }

    def __repr__(self) -> str:
        return f"<Converter(themes={self.settings.themes}, " \
               f"strategy='{self.settings.rotation_strategy}')>"


def convert_markdown(
    markdown_path: str,
    output_path: str,
    config_path: Optional[str] = None,
    themes: Optional[list] = None,
    rotation_strategy: str = "sequential"
) -> Path:
    """
    Convenience function to convert a markdown file to PowerPoint.

    Args:
        markdown_path: Path to input markdown file
        output_path: Path for output .pptx file
        config_path: Path to configuration YAML file (optional)
        themes: List of theme names to use (optional)
        rotation_strategy: Theme rotation strategy (optional)

    Returns:
        Path to created presentation

    Examples:
        >>> convert_markdown("presentation.md", "output.pptx")
        >>> convert_markdown("presentation.md", "output.pptx", themes=["modern", "minimal"])
    """
    # Create settings
    if config_path:
        settings = Settings.load(config_path)
    else:
        settings = Settings.load()

    # Override with provided parameters
    if themes:
        settings.themes = themes
    if rotation_strategy:
        settings.rotation_strategy = rotation_strategy

    # Create converter and convert
    converter = Converter(settings=settings)
    return converter.convert(markdown_path, output_path)
