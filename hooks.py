"""MkDocs hooks: serve the repository README as the site's landing page.

The README stays the single source for the project overview, so the GitHub
repo view and the website never drift apart. Links are written for GitHub
(README -> docs/..., docs -> ../README.md); these hooks rewrite them for the
site at build time.
"""

from pathlib import Path

from mkdocs.structure.files import File

README = Path(__file__).parent / "README.md"


def on_files(files, config):
    content = README.read_text(encoding="utf-8")
    # README links point into docs/; on the site, index.md lives inside docs/.
    content = content.replace("](docs/", "](").replace('src="docs/', 'src="')
    existing = files.get_file_from_path("index.md")
    if existing is not None:
        files.remove(existing)
    files.append(File.generated(config, "index.md", content=content))
    return files


def on_page_markdown(markdown, page, config, files):
    # Doc pages link back to ../README.md, which on the site is index.md.
    return markdown.replace("](../README.md", "](index.md")


def on_serve(server, config, builder):
    # Rebuild on README edits during `mkdocs serve`.
    server.watch(str(README))
    return server
