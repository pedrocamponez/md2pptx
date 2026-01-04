"""
Entry point for running md2pptx as a module.

Usage:
    python -m md2pptx convert presentation.md
"""

from .cli import cli

if __name__ == '__main__':
    cli()
