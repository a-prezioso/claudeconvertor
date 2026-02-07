"""Core conversion logic: Markdown -> HTML -> PDF."""

import importlib.resources
from pathlib import Path

import markdown
from markdown.extensions.codehilite import CodeHiliteExtension
from markdown.extensions.toc import TocExtension
from weasyprint import HTML


DEFAULT_EXTENSIONS = [
    "extra",               # tables, fenced_code, footnotes, attr_list, etc.
    "sane_lists",          # better list handling
    "smarty",              # smart quotes and dashes
    TocExtension(permalink=False),
    CodeHiliteExtension(css_class="highlight", linenums=False, guess_lang=True),
]

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <style>{css}</style>
</head>
<body>
<article class="markdown-body">
{body}
</article>
</body>
</html>
"""


def _default_css() -> str:
    """Load the bundled default stylesheet."""
    css_path = Path(__file__).parent / "styles" / "default.css"
    return css_path.read_text(encoding="utf-8")


def md_to_html(md_text: str, css: str | None = None) -> str:
    """Convert Markdown text to a full HTML document."""
    body = markdown.markdown(md_text, extensions=DEFAULT_EXTENSIONS)
    stylesheet = css if css is not None else _default_css()
    return HTML_TEMPLATE.format(css=stylesheet, body=body)


def md_to_pdf(
    md_text: str,
    output_path: str | Path,
    css: str | None = None,
) -> Path:
    """Convert Markdown text to a PDF file.

    Args:
        md_text: Raw Markdown content.
        output_path: Destination path for the PDF.
        css: Optional custom CSS. Falls back to the bundled default stylesheet.

    Returns:
        The resolved Path of the generated PDF.
    """
    output_path = Path(output_path)
    html_string = md_to_html(md_text, css=css)
    HTML(string=html_string).write_pdf(output_path)
    return output_path.resolve()


def convert_file(
    input_path: str | Path,
    output_path: str | Path | None = None,
    css_path: str | Path | None = None,
) -> Path:
    """Read a Markdown file and produce a PDF.

    Args:
        input_path: Path to the .md file.
        output_path: Destination PDF path. Defaults to same name with .pdf extension.
        css_path: Optional path to a custom CSS file.

    Returns:
        The resolved Path of the generated PDF.
    """
    input_path = Path(input_path)
    if output_path is None:
        output_path = input_path.with_suffix(".pdf")

    md_text = input_path.read_text(encoding="utf-8")
    css = None
    if css_path is not None:
        css = Path(css_path).read_text(encoding="utf-8")

    return md_to_pdf(md_text, output_path, css=css)
