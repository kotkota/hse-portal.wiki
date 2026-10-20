
from pathlib import Path
import re

WIKI_DIR = Path(".")
HOME = WIKI_DIR / "Home.md"

START = "<!-- WIKI-TOC-START -->"
END = "<!-- WIKI-TOC-END -->"

# Служебные страницы, которые не нужно показывать в оглавлении.
EXCLUDED = {"Home", "_Sidebar", "_Footer"}


def get_title(path: Path) -> str:
    """Берём первый H1, иначе формируем заголовок из имени файла."""
    content = path.read_text(encoding="utf-8")
    match = re.search(r"(?m)^#\s+(.+?)\s*#*\s*$", content)

    if match:
        return match.group(1).strip()

    return path.stem.replace("-", " ").strip()


def main():
    pages = sorted(
        (
            p for p in WIKI_DIR.glob("*.md")
            if p.stem not in EXCLUDED and not p.stem.startswith("_")
        ),
        key=lambda p: get_title(p).casefold(),
    )

    toc = "\n".join(
        f"- [{get_title(page)}]({page.stem})"
        for page in pages
    )

    home = HOME.read_text(encoding="utf-8")

    if START not in home or END not in home:
        raise ValueError(
            f"Add {START} and {END} markers to Home.md"
        )

    before, rest = home.split(START, 1)
    _, after = rest.split(END, 1)

    HOME.write_text(
        f"{before}{START}\n{toc}\n{END}{after}",
        encoding="utf-8",
    )

    print(f"Generated TOC for {len(pages)} pages.")


if __name__ == "__main__":
    main()
