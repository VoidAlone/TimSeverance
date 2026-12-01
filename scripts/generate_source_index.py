"""Generate a browsable list of Programming Essentials source files."""

from pathlib import Path
from urllib.parse import quote

import mkdocs_gen_files


DOCS_DIR = Path("docs")
SOURCE_ROOT = DOCS_DIR / "Teaching" / "Programming Essentials"
SOURCE_EXTENSIONS = {
    ".c": "C",
    ".cc": "C++",
    ".cpp": "C++",
    ".cxx": "C++",
    ".h": "C/C++ header",
    ".hpp": "C++ header",
    ".py": "Python",
    ".java": "Java",
    ".cs": "C#",
    ".go": "Go",
    ".rs": "Rust",
    ".sh": "Shell",
}


def site_path(path: Path) -> str:
    """Return a URL-safe path relative to MkDocs' docs directory."""
    return quote(path.relative_to(DOCS_DIR).as_posix())


source_files = sorted(
    path
    for path in SOURCE_ROOT.rglob("*")
    if path.is_file()
    and path.suffix.lower() in SOURCE_EXTENSIONS
    and "build" not in path.relative_to(SOURCE_ROOT).parts
)

lines = [
    "# Programming Essentials source files",
    "",
    "This page is generated during each site build. Add a supported source file under "
    "`Teaching/Programming Essentials` and it will appear here automatically.",
    "",
]

current_directory = None
for source_file in source_files:
    relative_path = source_file.relative_to(SOURCE_ROOT)

    if relative_path.parent != current_directory:
        current_directory = relative_path.parent
        heading = current_directory if current_directory != Path(".") else "Source files"
        lines.extend([f"## `{heading}`", ""])

    language = SOURCE_EXTENSIONS[source_file.suffix.lower()]
    url = site_path(source_file)
    lines.extend(
        [
            f"- [`{relative_path.name}`]({url}) — {language} "
            f"([download]({url}){{ download }})",
            "",
        ]
    )

with mkdocs_gen_files.open("programming-essentials-source.md", "w") as generated_file:
    generated_file.write("\n".join(lines))
