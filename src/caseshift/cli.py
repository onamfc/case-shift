"""Click-based CLI interface for var-case."""

import sys
import click
from var_case import __version__
from var_case.converter import convert_case, detect_case


def colorize(original: str, converted: str) -> str:
    """Return colorized output showing conversion."""
    return f"{click.style(original, fg='yellow')} -> {click.style(converted, fg='green', bold=True)}"


@click.command()
@click.argument("text", required=False)
@click.option("-t", "--to", "target",
              type=click.Choice([
                  "camel", "pascal", "snake", "kebab", "screaming",
                  "dot", "title", "train", "upper-kebab"
              ]),
              help="Target case style")
@click.option("-b", "--batch", is_flag=True, help="Process multiple lines from stdin")
@click.option("-q", "--quiet", is_flag=True, help="Output only converted text")
@click.option("-d", "--detect", is_flag=True, help="Show detected case style")
@click.option("-i", "--interactive", is_flag=True, help="Interactive mode with prompts")
@click.version_option(version=__version__)
def main(text: str, target: str, batch: bool, quiet: bool, detect: bool, interactive: bool):
    """Convert variable names between naming conventions.

    Examples:
        var-case myVariable --to snake
        echo "myVariable" | var-case --to kebab
        cat vars.txt | var-case --to pascal --batch
        var-case --interactive
    """
    try:
        # Interactive mode
        if interactive:
            run_interactive_mode()
            return

        # Require target unless in interactive mode
        if not target:
            click.echo("Error: --to option is required (or use --interactive)", err=True)
            click.echo("Run 'var-case --help' for usage information", err=True)
            sys.exit(1)

        if text:
            process_single(text, target, quiet, detect)
        elif batch:
            process_batch(target, quiet, detect)
        else:
            if sys.stdin.isatty():
                click.echo("Error: No input provided. Use argument, pipe input, or --interactive mode.", err=True)
                click.echo("Run 'var-case --help' for usage information", err=True)
                sys.exit(1)
            text = sys.stdin.read().strip()
            if text:
                process_single(text, target, quiet, detect)
            else:
                click.echo("Error: Empty input", err=True)
                sys.exit(1)
    except ValueError as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)
    except KeyboardInterrupt:
        click.echo("\nAborted!", err=True)
        sys.exit(130)


def process_single(text: str, target: str, quiet: bool, show_detect: bool):
    """Process a single variable conversion."""
    if show_detect:
        detected = detect_case(text)
        click.echo(f"Detected: {detected}")
    
    converted = convert_case(text, target)
    
    if quiet:
        click.echo(converted)
    else:
        click.echo(colorize(text, converted))


def process_batch(target: str, quiet: bool, show_detect: bool):
    """Process multiple lines from stdin."""
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue

        if show_detect:
            detected = detect_case(line)
            click.echo(f"Detected: {detected}")

        converted = convert_case(line, target)

        if quiet:
            click.echo(converted)
        else:
            click.echo(colorize(line, converted))


def run_interactive_mode():
    """Run interactive mode with user prompts."""
    click.echo(click.style("=== var-case Interactive Mode ===", fg="cyan", bold=True))
    click.echo("Convert variable names between different naming conventions.\n")

    case_options = {
        "1": ("camel", "camelCase"),
        "2": ("pascal", "PascalCase"),
        "3": ("snake", "snake_case"),
        "4": ("kebab", "kebab-case"),
        "5": ("screaming", "SCREAMING_SNAKE_CASE"),
        "6": ("dot", "dot.case"),
        "7": ("title", "Title_Case"),
        "8": ("train", "Train-Case"),
        "9": ("upper-kebab", "UPPER-KEBAB-CASE"),
    }

    while True:
        # Get input text
        text = click.prompt("\nEnter variable name to convert (or 'q' to quit)", type=str)
        if text.lower() in ("q", "quit", "exit"):
            click.echo("Goodbye!")
            break

        if not text.strip():
            click.echo(click.style("Error: Empty input", fg="red"))
            continue

        # Detect current case
        detected = detect_case(text)
        click.echo(f"\nDetected case style: {click.style(detected, fg='yellow')}")

        # Show options
        click.echo("\nAvailable target case styles:")
        for key, (_, example) in case_options.items():
            click.echo(f"  {key}. {example}")

        # Get target case
        choice = click.prompt("\nSelect target case (1-9)", type=str)
        if choice not in case_options:
            click.echo(click.style(f"Invalid choice: {choice}", fg="red"))
            continue

        target, _ = case_options[choice]

        # Convert and display
        try:
            converted = convert_case(text, target)
            click.echo(f"\n{colorize(text, converted)}\n")
        except ValueError as e:
            click.echo(click.style(f"Error: {e}", fg="red"))


if __name__ == "__main__":
    main()