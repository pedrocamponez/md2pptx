# Introduction

Welcome to MD2PPTX - the markdown to PowerPoint converter!

## What is MD2PPTX?

- A powerful tool for converting markdown to presentations
- Supports section-based template rotation
- Beautiful, professional themes
- Easy to use command-line interface

## Why Use MD2PPTX?

- **Speed**: Create presentations faster than ever
- **Consistency**: Maintain consistent styling across sections
- **Flexibility**: Easy to customize and extend
- **Version Control**: Keep your presentations in markdown format

# Features

This section demonstrates different features of MD2PPTX.

## Template Rotation

- Each section (H1) gets a different visual theme
- Automatic rotation through selected themes
- Creates clear visual separation between topics
- Professional and engaging presentations

## Content Types

MD2PPTX supports various content types:

- Bullet lists (like this one)
- Numbered lists
- Code blocks
- Images
- Plain text paragraphs

## Smart Layout Detection

The system automatically detects the best layout based on content:

- Text content → Content layout
- Code blocks → Code layout
- Images → Image layout
- Mixed content → Smart selection

# Technical Details

Learn about the technical implementation.

## Architecture

- **Parser**: Converts markdown to structured data
- **Template System**: Manages themes and layouts
- **Builder**: Creates PowerPoint slides
- **CLI**: User-friendly command-line interface

## Technologies Used

- Python 3.8+
- python-pptx library
- markdown-it-py parser
- Click for CLI
- Rich for beautiful terminal output

# Getting Started

Quick start guide for new users.

## Installation

```bash
pip install md2pptx
```

## Basic Usage

```bash
# Convert a markdown file
md2pptx convert presentation.md

# Use specific themes
md2pptx convert presentation.md -t modern -t minimal

# Specify output path
md2pptx convert presentation.md -o output.pptx
```

## Configuration

Create a `config.yaml` file to customize behavior:

- Slide dimensions
- Theme selection
- Parser options
- Output settings

# Conclusion

Thank you for using MD2PPTX!

## Key Takeaways

- Fast and easy presentation creation
- Professional templates with automatic rotation
- Highly customizable and extensible
- Perfect for version-controlled presentations

## Next Steps

- Try creating your own presentations
- Explore different themes
- Customize templates to match your brand
- Share your feedback and suggestions

## Resources

- Documentation: github.com/user/md2pptx
- Examples: See the examples/ directory
- Support: Open an issue on GitHub
- Contribute: Pull requests welcome!
