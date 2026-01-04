"""
Color utility functions for working with PowerPoint colors.
"""

from typing import Tuple
from pptx.dml.color import RGBColor


def hex_to_rgb(hex_color: str) -> RGBColor:
    """
    Convert hex color string to python-pptx RGBColor.

    Args:
        hex_color: Hex color string (e.g., "#FF5733" or "FF5733")

    Returns:
        RGBColor object for use with python-pptx

    Examples:
        >>> color = hex_to_rgb("#FF5733")
        >>> color = hex_to_rgb("FF5733")
    """
    # Remove '#' if present
    hex_color = hex_color.lstrip('#')

    # Validate hex color
    if len(hex_color) != 6:
        raise ValueError(f"Invalid hex color: #{hex_color}. Must be 6 characters.")

    try:
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
    except ValueError:
        raise ValueError(f"Invalid hex color: #{hex_color}. Must contain valid hex digits.")

    return RGBColor(r, g, b)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    """
    Convert RGB values to hex color string.

    Args:
        r: Red component (0-255)
        g: Green component (0-255)
        b: Blue component (0-255)

    Returns:
        Hex color string with '#' prefix

    Examples:
        >>> rgb_to_hex(255, 87, 51)
        '#FF5733'
    """
    # Validate RGB values
    for value, name in [(r, 'red'), (g, 'green'), (b, 'blue')]:
        if not 0 <= value <= 255:
            raise ValueError(f"Invalid {name} value: {value}. Must be 0-255.")

    return f"#{r:02X}{g:02X}{b:02X}"


def parse_color(color: str) -> RGBColor:
    """
    Parse a color string in various formats to RGBColor.

    Supported formats:
    - Hex: "#FF5733" or "FF5733"
    - RGB tuple as string: "255,87,51"

    Args:
        color: Color string in supported format

    Returns:
        RGBColor object

    Examples:
        >>> parse_color("#FF5733")
        >>> parse_color("255,87,51")
    """
    color = color.strip()

    # Check if it's hex format
    if color.startswith('#') or (len(color) == 6 and all(c in '0123456789ABCDEFabcdef' for c in color)):
        return hex_to_rgb(color)

    # Check if it's RGB format
    if ',' in color:
        try:
            r, g, b = map(int, color.split(','))
            return RGBColor(r, g, b)
        except (ValueError, TypeError):
            raise ValueError(f"Invalid RGB color format: {color}")

    raise ValueError(f"Unsupported color format: {color}")


def lighten_color(hex_color: str, factor: float = 0.2) -> str:
    """
    Lighten a hex color by a given factor.

    Args:
        hex_color: Hex color string
        factor: Amount to lighten (0.0 to 1.0, where 1.0 is white)

    Returns:
        Lightened hex color string

    Examples:
        >>> lighten_color("#FF5733", 0.2)
        '#FF7A59'
    """
    hex_color = hex_color.lstrip('#')
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)

    # Lighten by moving towards white (255, 255, 255)
    r = int(r + (255 - r) * factor)
    g = int(g + (255 - g) * factor)
    b = int(b + (255 - b) * factor)

    return rgb_to_hex(r, g, b)


def darken_color(hex_color: str, factor: float = 0.2) -> str:
    """
    Darken a hex color by a given factor.

    Args:
        hex_color: Hex color string
        factor: Amount to darken (0.0 to 1.0, where 1.0 is black)

    Returns:
        Darkened hex color string

    Examples:
        >>> darken_color("#FF5733", 0.2)
        '#CC4629'
    """
    hex_color = hex_color.lstrip('#')
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)

    # Darken by moving towards black (0, 0, 0)
    r = int(r * (1 - factor))
    g = int(g * (1 - factor))
    b = int(b * (1 - factor))

    return rgb_to_hex(r, g, b)


# Common color palette
class Colors:
    """Common color palette for easy access."""

    # Grays
    WHITE = "#FFFFFF"
    LIGHT_GRAY = "#F5F5F5"
    MEDIUM_GRAY = "#CCCCCC"
    DARK_GRAY = "#666666"
    BLACK = "#000000"

    # Blues
    LIGHT_BLUE = "#E3F2FD"
    BLUE = "#2196F3"
    DARK_BLUE = "#0D47A1"

    # Greens
    LIGHT_GREEN = "#E8F5E9"
    GREEN = "#4CAF50"
    DARK_GREEN = "#1B5E20"

    # Reds
    LIGHT_RED = "#FFEBEE"
    RED = "#F44336"
    DARK_RED = "#B71C1C"

    # Yellows
    LIGHT_YELLOW = "#FFFDE7"
    YELLOW = "#FFEB3B"
    DARK_YELLOW = "#F57F17"

    # Purples
    LIGHT_PURPLE = "#F3E5F5"
    PURPLE = "#9C27B0"
    DARK_PURPLE = "#4A148C"
