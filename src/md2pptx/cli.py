"""
Command-line interface for md2pptx.
"""

from pathlib import Path
from typing import Optional, Tuple
import click
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.table import Table
from rich import box

from .converter import Converter
from .templates.registry import TemplateRegistry
from .utils.exceptions import MD2PPTXError

console = Console()


@click.group()
@click.version_option(version='0.1.0', prog_name='md2pptx')
def cli():
    """
    MD2PPTX - Convert Markdown files to PowerPoint presentations.

    Transform your markdown documents into beautiful, professional
    PowerPoint presentations with automatic section-based template rotation.
    """
    pass


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(), help='Output file path (.pptx)')
@click.option('--config', '-c', type=click.Path(exists=True), help='Config file (YAML)')
@click.option('--themes', '-t', multiple=True, help='Themes to use (can specify multiple)')
@click.option('--strategy', type=click.Choice(['sequential', 'random', 'single']),
              default='sequential', help='Theme rotation strategy')
@click.option('--no-validate', is_flag=True, help='Skip markdown validation')
def convert(
    input_file: str,
    output: Optional[str],
    config: Optional[str],
    themes: Tuple[str],
    strategy: str,
    no_validate: bool
):
    """
    Convert a markdown file to PowerPoint presentation.

    INPUT_FILE: Path to the markdown file to convert

    Examples:

      md2pptx convert presentation.md

      md2pptx convert presentation.md -o output.pptx

      md2pptx convert presentation.md -t modern -t minimal

      md2pptx convert presentation.md -c config.yaml
    """
    # Determine output path
    if not output:
        input_path = Path(input_file)
        output = str(input_path.with_suffix('.pptx'))

    console.print(f"\n[bold cyan]MD2PPTX Converter[/bold cyan]")
    console.print(f"[dim]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/dim]\n")
    console.print(f"[bold]Input:[/bold]  {input_file}")
    console.print(f"[bold]Output:[/bold] {output}\n")

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console
    ) as progress:
        task = progress.add_task("Converting...", total=None)

        try:
            # Create converter
            converter = Converter(config_path=config)

            # Override settings with CLI options
            if themes:
                converter.settings.themes = list(themes)
                converter.template_manager = converter._initialize_template_manager()

            if strategy:
                converter.settings.rotation_strategy = strategy
                converter.template_manager = converter._initialize_template_manager()

            # Perform conversion
            result = converter.convert(input_file, output, validate=not no_validate)

            # Get stats
            stats = converter.get_stats()

            progress.update(task, completed=True)

            # Success message
            console.print(f"\n[bold green]✓ Success![/bold green]")
            console.print(f"\nPresentation created: [bold]{result}[/bold]")
            console.print(f"Slides created: [cyan]{stats['slides_created']}[/cyan]")
            console.print(f"Themes used: [cyan]{', '.join(stats['themes_used'])}[/cyan]")
            console.print(f"Rotation: [cyan]{stats['rotation_strategy']}[/cyan]\n")

        except MD2PPTXError as e:
            progress.update(task, completed=True)
            console.print(f"\n[bold red]✗ Error:[/bold red] {str(e)}\n")
            raise click.Abort()
        except Exception as e:
            progress.update(task, completed=True)
            console.print(f"\n[bold red]✗ Unexpected error:[/bold red] {str(e)}\n")
            raise click.Abort()


@cli.command()
def list_themes():
    """
    List all available themes.

    Shows the names of all registered themes that can be used
    for presentation generation.
    """
    themes = TemplateRegistry.list_themes()

    console.print("\n[bold cyan]Available Themes[/bold cyan]")
    console.print(f"[dim]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/dim]\n")

    if not themes:
        console.print("[yellow]No themes registered[/yellow]\n")
        return

    for theme_name in themes:
        console.print(f"  [bold green]•[/bold green] {theme_name}")

    console.print(f"\n[dim]Total: {len(themes)} themes[/dim]\n")


@cli.command()
@click.argument('theme_name')
def preview_theme(theme_name: str):
    """
    Preview a theme's color scheme and fonts.

    THEME_NAME: Name of the theme to preview

    Example:

      md2pptx preview-theme modern
    """
    try:
        # Get theme info
        theme_info = TemplateRegistry.get_theme_info(theme_name)

        # Create table
        table = Table(
            title=f"Theme: {theme_name}",
            box=box.ROUNDED,
            show_header=True,
            header_style="bold cyan"
        )

        table.add_column("Property", style="cyan", width=20)
        table.add_column("Value", style="green")

        # Add theme properties
        table.add_row("Background", theme_info['background_color'])
        table.add_row("Primary Color", theme_info['primary_color'])
        table.add_row(
            "Accent Colors",
            ", ".join(theme_info['accent_colors'][:4])
        )
        table.add_row("Title Font", f"{theme_info['title_font']['name']} ({theme_info['title_font']['size']}pt)")
        table.add_row("Body Font", f"{theme_info['body_font']['name']} ({theme_info['body_font']['size']}pt)")

        console.print()
        console.print(table)
        console.print()

    except Exception as e:
        console.print(f"\n[bold red]✗ Error:[/bold red] {str(e)}\n")
        raise click.Abort()


@cli.command()
def list_layouts():
    """
    List all available slide layouts.

    Shows the names of all registered layouts that can be applied
    to slides based on content type.
    """
    layouts = TemplateRegistry.list_layouts()

    console.print("\n[bold cyan]Available Layouts[/bold cyan]")
    console.print(f"[dim]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/dim]\n")

    if not layouts:
        console.print("[yellow]No layouts registered[/yellow]\n")
        return

    for layout_name in layouts:
        console.print(f"  [bold green]•[/bold green] {layout_name}")

    console.print(f"\n[dim]Total: {len(layouts)} layouts[/dim]\n")


@cli.command()
@click.argument('markdown_file', type=click.Path(exists=True))
def validate(markdown_file: str):
    """
    Validate a markdown file for conversion.

    Checks the markdown structure and reports any warnings
    or potential issues.

    MARKDOWN_FILE: Path to the markdown file to validate
    """
    from .parsers.markdown_parser import MarkdownValidator

    console.print(f"\n[bold cyan]Validating Markdown[/bold cyan]")
    console.print(f"[dim]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/dim]\n")
    console.print(f"File: [bold]{markdown_file}[/bold]\n")

    try:
        # Read markdown
        with open(markdown_file, 'r', encoding='utf-8') as f:
            markdown_text = f.read()

        # Validate
        validator = MarkdownValidator()
        is_valid, warnings = validator.validate(markdown_text)

        if is_valid:
            console.print("[bold green]✓ Validation passed[/bold green]\n")
        else:
            console.print("[bold yellow]⚠ Validation warnings:[/bold yellow]\n")
            for warning in warnings:
                console.print(f"  [yellow]•[/yellow] {warning}")
            console.print()

    except Exception as e:
        console.print(f"[bold red]✗ Error:[/bold red] {str(e)}\n")
        raise click.Abort()


if __name__ == '__main__':
    cli()
