"""
Template registry for themes and layouts.

Provides a centralized registry for registering and retrieving
themes and layouts by name.
"""

from typing import Dict, List, Type, Optional
from .base import TemplateTheme, SlideLayout
from ..utils.exceptions import RegistryError


class TemplateRegistry:
    """
    Registry for themes and layouts using the Registry pattern.

    This allows:
    - Central registration of all available themes
    - Easy retrieval by name
    - Discovery of available themes
    - Plugin-style extensibility
    """

    _themes: Dict[str, Type[TemplateTheme]] = {}
    _layouts: Dict[str, Type[SlideLayout]] = {}

    @classmethod
    def register_theme(cls, name: str, theme_class: Type[TemplateTheme]) -> None:
        """
        Register a theme class.

        Args:
            name: Unique name for the theme
            theme_class: Theme class (not instance)

        Raises:
            RegistryError: If theme name already registered
        """
        if name in cls._themes:
            raise RegistryError(f"Theme '{name}' is already registered")

        if not issubclass(theme_class, TemplateTheme):
            raise RegistryError(
                f"Theme class must be a subclass of TemplateTheme, got {theme_class}"
            )

        cls._themes[name] = theme_class

    @classmethod
    def register_layout(cls, name: str, layout_class: Type[SlideLayout]) -> None:
        """
        Register a layout class.

        Args:
            name: Unique name for the layout
            layout_class: Layout class (not instance)

        Raises:
            RegistryError: If layout name already registered
        """
        if name in cls._layouts:
            raise RegistryError(f"Layout '{name}' is already registered")

        if not issubclass(layout_class, SlideLayout):
            raise RegistryError(
                f"Layout class must be a subclass of SlideLayout, got {layout_class}"
            )

        cls._layouts[name] = layout_class

    @classmethod
    def get_theme(cls, name: str) -> TemplateTheme:
        """
        Get a theme instance by name.

        Args:
            name: Theme name

        Returns:
            Theme instance

        Raises:
            RegistryError: If theme not found
        """
        if name not in cls._themes:
            available = ', '.join(cls.list_themes())
            raise RegistryError(
                f"Theme '{name}' not registered. Available themes: {available}"
            )

        theme_class = cls._themes[name]
        return theme_class()

    @classmethod
    def get_layout(cls, name: str, theme: TemplateTheme) -> SlideLayout:
        """
        Get a layout instance by name.

        Args:
            name: Layout name
            theme: Theme instance to use with the layout

        Returns:
            Layout instance

        Raises:
            RegistryError: If layout not found
        """
        if name not in cls._layouts:
            available = ', '.join(cls.list_layouts())
            raise RegistryError(
                f"Layout '{name}' not registered. Available layouts: {available}"
            )

        layout_class = cls._layouts[name]
        return layout_class(theme)

    @classmethod
    def list_themes(cls) -> List[str]:
        """
        List all registered theme names.

        Returns:
            List of theme names
        """
        return sorted(list(cls._themes.keys()))

    @classmethod
    def list_layouts(cls) -> List[str]:
        """
        List all registered layout names.

        Returns:
            List of layout names
        """
        return sorted(list(cls._layouts.keys()))

    @classmethod
    def has_theme(cls, name: str) -> bool:
        """
        Check if a theme is registered.

        Args:
            name: Theme name

        Returns:
            True if theme is registered
        """
        return name in cls._themes

    @classmethod
    def has_layout(cls, name: str) -> bool:
        """
        Check if a layout is registered.

        Args:
            name: Layout name

        Returns:
            True if layout is registered
        """
        return name in cls._layouts

    @classmethod
    def unregister_theme(cls, name: str) -> None:
        """
        Unregister a theme.

        Args:
            name: Theme name

        Raises:
            RegistryError: If theme not found
        """
        if name not in cls._themes:
            raise RegistryError(f"Theme '{name}' not registered")
        del cls._themes[name]

    @classmethod
    def unregister_layout(cls, name: str) -> None:
        """
        Unregister a layout.

        Args:
            name: Layout name

        Raises:
            RegistryError: If layout not found
        """
        if name not in cls._layouts:
            raise RegistryError(f"Layout '{name}' not registered")
        del cls._layouts[name]

    @classmethod
    def clear(cls) -> None:
        """Clear all registered themes and layouts (mainly for testing)."""
        cls._themes.clear()
        cls._layouts.clear()

    @classmethod
    def get_theme_info(cls, name: str) -> Dict:
        """
        Get information about a theme.

        Args:
            name: Theme name

        Returns:
            Dictionary with theme information

        Raises:
            RegistryError: If theme not found
        """
        theme = cls.get_theme(name)
        return {
            'name': theme.name,
            'background_color': theme.get_background_color(),
            'primary_color': theme.get_primary_color(),
            'accent_colors': [theme.get_accent_color(i) for i in range(4)],
            'title_font': theme.get_title_font(),
            'body_font': theme.get_body_font(),
        }


# Auto-register built-in base theme
from .base import BaseTheme
TemplateRegistry.register_theme('base', BaseTheme)
