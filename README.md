# MD2PPTX - Markdown to PowerPoint Converter

Convert Markdown files to beautiful PowerPoint presentations with automatic section-based template rotation.

## Features

- **Section-Based Template Rotation**: Automatically apply different visual themes to different sections of your presentation
- **Programmatic Templates**: All templates defined in Python code - no external .pptx files needed
- **Smart Layout Detection**: Automatically detects content types (bullets, code, images) and applies appropriate layouts
- **Multiple Themes**: Choose from Modern, Minimal, and Corporate themes, or create your own
- **Easy to Extend**: Simple architecture for adding new themes and layouts
- **CLI Interface**: User-friendly command-line interface with rich terminal output

## Installation

### Using UV (Recommended)

[UV](https://github.com/astral-sh/uv) is a fast Python package installer and resolver. It's the recommended way to manage dependencies for this project.

```bash
# Clone the repository
git clone https://github.com/pedrocamponez/presentation-template-creator.git
cd presentation-template-creator

# Create a virtual environment with UV
uv venv

# Activate the virtual environment
source .venv/bin/activate  # On macOS/Linux
# Or on Windows: .venv\Scripts\activate

# Install the package in development mode with UV
uv pip install -e .
```

### Using pip

Alternatively, you can use pip:

```bash
# Clone the repository
git clone https://github.com/pedrocamponez/presentation-template-creator.git
cd presentation-template-creator

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

## Quick Start

### Basic Usage

```bash
# Convert markdown to PowerPoint
md2pptx convert presentation.md

# Specify output path
md2pptx convert presentation.md -o output.pptx

# Use specific themes (will rotate between them)
md2pptx convert presentation.md -t modern -t minimal
```

### Example Markdown

```markdown
# Introduction
This section will use the first theme (e.g., Modern)

## What is This?
- A markdown to PowerPoint converter
- Built with Python
- Automatic template rotation

## Why Use It?
- Fast presentation creation
- Consistent styling across sections
- Easy to maintain

# Technical Details
This section will use the second theme (e.g., Minimal)

## Architecture
- Parser component
- Template engine
- Slide builder
```

**Result**: Each section (H1) gets a different visual theme, creating clear visual separation throughout your presentation.

## How It Works

1. **H1 Headers** (`# Title`) → Section boundaries + section title slides
2. **H2 Headers** (`## Title`) → New content slides
3. **Bullets** (`- item`) → Bullet points on slides
4. **Code Blocks** (` ```python`) → Code slide layout
5. **Images** (`![](path)`) → Image slide layout

## Configuration

Create a `config.yaml` file to customize behavior:

```yaml
# Slide dimensions (in inches)
slide_width: 10
slide_height: 7.5

# Themes to rotate through
themes:
  - modern
  - minimal
  - corporate

# Rotation strategy
rotation_strategy: sequential  # sequential, random, or single

# Parser configuration
parser:
  h1_as_sections: true
  h2_as_slides: true
  smart_layout: true
```

Use your config:

```bash
md2pptx convert presentation.md -c config.yaml
```

## Available Commands

```bash
# List available themes
md2pptx list-themes

# Preview theme colors and fonts
md2pptx preview-theme modern

# Convert with options
md2pptx convert input.md -o output.pptx -t modern -t minimal
```

## Project Structure

```
presentation-template-creator/
├── src/md2pptx/
│   ├── parsers/          # Markdown parsing
│   ├── templates/        # Template system
│   │   ├── layouts/      # Slide layouts
│   │   └── themes/       # Visual themes
│   ├── builders/         # Slide building
│   ├── config/           # Configuration
│   └── utils/            # Utilities
├── tests/                # Test suite
└── examples/             # Example files
```

## Development

```bash
# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest

# Run tests with coverage
pytest --cov=src/md2pptx --cov-report=html

# Format code
black src/ tests/

# Lint code
ruff check src/ tests/

# Type check
mypy src/
```

## Creating Custom Themes

Creating a custom theme is easy:

```python
from md2pptx.templates.base import TemplateTheme
from md2pptx.templates.registry import TemplateRegistry

class MyCustomTheme(TemplateTheme):
    def __init__(self):
        super().__init__()
        self.name = "my_custom"
        self.colors = {
            'background': '#F0F0F0',
            'primary': '#1A1A1A',
            'accent': ['#FF6B6B', '#4ECDC4'],
        }
        self.fonts = {
            'title': {'name': 'Arial', 'size': 44, 'bold': True},
            'body': {'name': 'Arial', 'size': 18},
        }

    def get_background_color(self):
        return self.colors['background']

    def get_accent_color(self, index=0):
        return self.colors['accent'][index % len(self.colors['accent'])]

    # ... implement other required methods

# Register your theme
TemplateRegistry.register_theme('my_custom', MyCustomTheme)
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

## Roadmap

- [x] Basic markdown to PowerPoint conversion
- [x] Section-based template rotation
- [x] Multiple themes (Modern, Minimal, Corporate)
- [x] Smart layout detection
- [ ] Chart generation from markdown tables
- [ ] Animation support
- [ ] Export themes as PowerPoint master slides
- [ ] Web-based preview
- [ ] Batch processing multiple files
- [ ] Plugin system for custom processors

## Support

If you encounter any issues or have questions, please file an issue on the GitHub repository.
