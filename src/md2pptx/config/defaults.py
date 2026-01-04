"""
Default configuration values for md2pptx.
"""

from pptx.util import Inches

# Default configuration dictionary
DEFAULT_CONFIG = {
    # Slide dimensions (in inches)
    'slide_width': 10,
    'slide_height': 7.5,

    # Theme configuration
    'themes': ['modern'],  # Default to modern theme
    'rotation_strategy': 'sequential',  # sequential, random, or single

    # Parser configuration
    'parser': {
        'h1_as_sections': True,  # Treat H1 as section boundaries
        'h2_as_slides': True,  # Treat H2 as slide titles
        'smart_layout': True,  # Auto-detect layout from content
        'code_highlight': False,  # Syntax highlighting for code blocks (not implemented yet)
        'image_max_height': 5.5,  # Max image height in inches
        'table_style': 'modern',  # Table styling
    },

    # Output configuration
    'output_format': 'pptx',
    'author': 'MD2PPTX Generator',
    'company': '',

    # Advanced options
    'preserve_aspect_ratio': True,  # For images
    'bullet_char': '•',  # Default bullet character
}


def get_default_config() -> dict:
    """
    Get a copy of the default configuration.

    Returns:
        Dictionary with default configuration
    """
    import copy
    return copy.deepcopy(DEFAULT_CONFIG)
