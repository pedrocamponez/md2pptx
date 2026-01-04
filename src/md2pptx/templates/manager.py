"""
Template manager for handling theme rotation and layout selection.
"""

from typing import List, Optional
import random

from .base import TemplateTheme, SlideLayout
from .registry import TemplateRegistry
from ..utils.exceptions import TemplateError


class TemplateManager:
    """
    Manages template rotation and application.

    Responsibilities:
    - Track which theme to use for each section
    - Rotate themes across sections based on strategy
    - Select appropriate layout for slide type
    - Cache template instances for performance
    """

    def __init__(self, themes: List[TemplateTheme], rotation_strategy: str = "sequential"):
        """
        Initialize the template manager.

        Args:
            themes: List of theme instances to rotate through
            rotation_strategy: Strategy for rotating themes
                - "sequential": Rotate through themes in order
                - "random": Randomly select theme for each section
                - "single": Use only the first theme for all sections

        Raises:
            TemplateError: If themes list is empty or strategy is invalid
        """
        if not themes:
            raise TemplateError("At least one theme must be provided")

        if rotation_strategy not in ["sequential", "random", "single"]:
            raise TemplateError(
                f"Invalid rotation strategy: {rotation_strategy}. "
                "Must be 'sequential', 'random', or 'single'"
            )

        self.themes = themes
        self.rotation_strategy = rotation_strategy
        self._layout_cache = {}
        self._random_seed = None

        # For random strategy, seed for reproducibility
        if rotation_strategy == "random":
            self._random_seed = random.Random(42)  # Fixed seed for reproducibility

    def get_theme_for_section(self, section_number: int) -> TemplateTheme:
        """
        Get the theme to use for a given section.

        Args:
            section_number: Section index (0-based)

        Returns:
            Theme instance for the section
        """
        if self.rotation_strategy == "single":
            return self.themes[0]

        elif self.rotation_strategy == "sequential":
            index = section_number % len(self.themes)
            return self.themes[index]

        elif self.rotation_strategy == "random":
            # Use seeded random for reproducibility
            if self._random_seed:
                return self._random_seed.choice(self.themes)
            return random.choice(self.themes)

        # Fallback to first theme
        return self.themes[0]

    def get_layout(self, layout_type: str, theme: TemplateTheme) -> SlideLayout:
        """
        Get a layout instance for the given type and theme.

        Uses caching to avoid creating duplicate instances.

        Args:
            layout_type: Type of layout ("title", "content", "image", "code", etc.)
            theme: Theme instance to use with the layout

        Returns:
            Layout instance

        Raises:
            TemplateError: If layout type is not registered
        """
        # Create cache key
        cache_key = f"{layout_type}:{theme.name}"

        # Check cache
        if cache_key in self._layout_cache:
            return self._layout_cache[cache_key]

        # Get layout from registry
        try:
            layout = TemplateRegistry.get_layout(layout_type, theme)
            self._layout_cache[cache_key] = layout
            return layout
        except Exception as e:
            # If specific layout not found, try to fall back to content layout
            if layout_type != "content":
                try:
                    layout = TemplateRegistry.get_layout("content", theme)
                    self._layout_cache[cache_key] = layout
                    return layout
                except Exception:
                    pass

            raise TemplateError(f"Failed to get layout '{layout_type}': {str(e)}")

    def get_theme_count(self) -> int:
        """Get the number of themes available."""
        return len(self.themes)

    def get_theme_names(self) -> List[str]:
        """Get list of theme names."""
        return [theme.name for theme in self.themes]

    def clear_cache(self) -> None:
        """Clear the layout cache."""
        self._layout_cache.clear()

    def __repr__(self) -> str:
        theme_names = ', '.join(self.get_theme_names())
        return f"<TemplateManager(themes=[{theme_names}], strategy='{self.rotation_strategy}')>"


def create_template_manager(
    theme_names: Optional[List[str]] = None,
    rotation_strategy: str = "sequential"
) -> TemplateManager:
    """
    Factory function to create a TemplateManager from theme names.

    Args:
        theme_names: List of theme names to use (defaults to ['modern'])
        rotation_strategy: Rotation strategy to use

    Returns:
        Configured TemplateManager instance

    Raises:
        TemplateError: If any theme name is invalid

    Examples:
        >>> manager = create_template_manager(['modern', 'minimal'])
        >>> manager = create_template_manager(['corporate'], 'single')
    """
    if theme_names is None:
        theme_names = ['modern']

    # Get theme instances from registry
    themes = []
    for name in theme_names:
        try:
            theme = TemplateRegistry.get_theme(name)
            themes.append(theme)
        except Exception as e:
            raise TemplateError(f"Failed to load theme '{name}': {str(e)}")

    return TemplateManager(themes, rotation_strategy)
