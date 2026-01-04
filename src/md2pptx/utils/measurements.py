"""
Measurement utility functions for working with PowerPoint dimensions.

PowerPoint uses English Metric Units (EMU) internally:
- 1 inch = 914,400 EMU
- 1 cm = 360,000 EMU
- 1 point = 12,700 EMU
"""

from pptx.util import Inches, Cm, Pt, Emu


# Convenience functions for common measurements

def inches(value: float) -> int:
    """
    Convert inches to EMU.

    Args:
        value: Size in inches

    Returns:
        Size in EMU

    Examples:
        >>> inches(1.5)
        1371600
    """
    return Inches(value)


def cm(value: float) -> int:
    """
    Convert centimeters to EMU.

    Args:
        value: Size in centimeters

    Returns:
        Size in EMU

    Examples:
        >>> cm(2.5)
        900000
    """
    return Cm(value)


def pt(value: float) -> int:
    """
    Convert points to EMU.

    Args:
        value: Size in points

    Returns:
        Size in EMU

    Examples:
        >>> pt(12)
        152400
    """
    return Pt(value)


def emu(value: int) -> int:
    """
    Return EMU value (for consistency with other functions).

    Args:
        value: Size in EMU

    Returns:
        Size in EMU

    Examples:
        >>> emu(914400)
        914400
    """
    return value


# Standard PowerPoint slide dimensions

class SlideDimensions:
    """Standard PowerPoint slide dimensions in EMU."""

    # Standard (4:3 aspect ratio)
    STANDARD_WIDTH = Inches(10)
    STANDARD_HEIGHT = Inches(7.5)

    # Widescreen (16:9 aspect ratio)
    WIDESCREEN_WIDTH = Inches(13.333)
    WIDESCREEN_HEIGHT = Inches(7.5)

    # Letter size (8.5" x 11")
    LETTER_WIDTH = Inches(10)
    LETTER_HEIGHT = Inches(7.5)

    @classmethod
    def get_standard(cls) -> tuple:
        """Get standard 4:3 slide dimensions."""
        return (cls.STANDARD_WIDTH, cls.STANDARD_HEIGHT)

    @classmethod
    def get_widescreen(cls) -> tuple:
        """Get widescreen 16:9 slide dimensions."""
        return (cls.WIDESCREEN_WIDTH, cls.WIDESCREEN_HEIGHT)


# Common spacing values

class Spacing:
    """Common spacing values in EMU."""

    # Margins
    MARGIN_SMALL = Inches(0.25)
    MARGIN_MEDIUM = Inches(0.5)
    MARGIN_LARGE = Inches(1.0)

    # Padding
    PADDING_SMALL = Inches(0.1)
    PADDING_MEDIUM = Inches(0.2)
    PADDING_LARGE = Inches(0.3)

    # Line spacing (as ratio)
    LINE_SPACING_SINGLE = 1.0
    LINE_SPACING_1_5 = 1.5
    LINE_SPACING_DOUBLE = 2.0


# Font sizes

class FontSizes:
    """Common font sizes in points."""

    # Title sizes
    TITLE_HUGE = 60
    TITLE_LARGE = 48
    TITLE_MEDIUM = 36
    TITLE_SMALL = 28

    # Body text sizes
    BODY_LARGE = 24
    BODY_MEDIUM = 18
    BODY_SMALL = 14
    BODY_TINY = 12

    # Code sizes
    CODE_LARGE = 16
    CODE_MEDIUM = 14
    CODE_SMALL = 12


# Helper functions for positioning

def center_horizontal(slide_width: int, element_width: int) -> int:
    """
    Calculate left position to center an element horizontally.

    Args:
        slide_width: Total slide width in EMU
        element_width: Element width in EMU

    Returns:
        Left position in EMU

    Examples:
        >>> center_horizontal(Inches(10), Inches(5))
        2286000
    """
    return (slide_width - element_width) // 2


def center_vertical(slide_height: int, element_height: int) -> int:
    """
    Calculate top position to center an element vertically.

    Args:
        slide_height: Total slide height in EMU
        element_height: Element height in EMU

    Returns:
        Top position in EMU

    Examples:
        >>> center_vertical(Inches(7.5), Inches(3))
        2057400
    """
    return (slide_height - element_height) // 2


def align_right(slide_width: int, element_width: int, margin: int = 0) -> int:
    """
    Calculate left position to align an element to the right.

    Args:
        slide_width: Total slide width in EMU
        element_width: Element width in EMU
        margin: Right margin in EMU

    Returns:
        Left position in EMU

    Examples:
        >>> align_right(Inches(10), Inches(2), Inches(0.5))
        6858000
    """
    return slide_width - element_width - margin


def align_bottom(slide_height: int, element_height: int, margin: int = 0) -> int:
    """
    Calculate top position to align an element to the bottom.

    Args:
        slide_height: Total slide height in EMU
        element_height: Element height in EMU
        margin: Bottom margin in EMU

    Returns:
        Top position in EMU

    Examples:
        >>> align_bottom(Inches(7.5), Inches(1), Inches(0.5))
        5486400
    """
    return slide_height - element_height - margin


# Conversion helpers

def emu_to_inches(emu_value: int) -> float:
    """
    Convert EMU to inches.

    Args:
        emu_value: Size in EMU

    Returns:
        Size in inches

    Examples:
        >>> emu_to_inches(914400)
        1.0
    """
    return emu_value / 914400.0


def emu_to_cm(emu_value: int) -> float:
    """
    Convert EMU to centimeters.

    Args:
        emu_value: Size in EMU

    Returns:
        Size in centimeters

    Examples:
        >>> emu_to_cm(360000)
        1.0
    """
    return emu_value / 360000.0


def emu_to_pt(emu_value: int) -> float:
    """
    Convert EMU to points.

    Args:
        emu_value: Size in EMU

    Returns:
        Size in points

    Examples:
        >>> emu_to_pt(12700)
        1.0
    """
    return emu_value / 12700.0
