"""Command-line interface for md2pdf."""

import argparse
import sys
from pathlib import Path

from md2pdf.converter import convert_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="md2pdf",
        description="Convert Markdown files into beautifully formatted PDFs.",
    )
    parser.add_argument(
        "input",
        type=Path,
        help="Path to the Markdown (.md) file to convert.",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=None,
        help="Output PDF path. Defaults to <input>.pdf in the same directory.",
    )
    parser.add_argument(
        "--css",
        type=Path,
        default=None,
        help="Path to a custom CSS stylesheet to override the default theme.",
    )
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)

    input_path: Path = args.input
    if not input_path.exists():
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    css_path: Path | None = args.css
    if css_path is not None and not css_path.exists():
        print(f"Error: CSS file not found: {css_path}", file=sys.stderr)
        sys.exit(1)

    try:
        result = convert_file(input_path, args.output, css_path=css_path)
        print(f"PDF generated: {result}")
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
