"""Turn an OpenScientist final_report.md into plain GitHub Markdown.

Replaces `{{figure:plot_N.png|caption=...}}` placeholders with image links
into figures/ and strips Font Awesome icon tags.

    uv run python analyses/single_cell_openscientist/render_report.py results/A/unz/final_report.md results/A/report.md
"""

import re
from pathlib import Path

import typer


def main(src: Path, dest: Path):
    text = src.read_text()
    text = re.sub(
        r"\{\{figure:([^|}]+)\|caption=([^}]*)\}\}",
        lambda m: (
            f"![{m.group(2).strip()}](figures/{m.group(1).strip()})\n\n*{m.group(2).strip()}*"
        ),
        text,
    )
    text = re.sub(r'<i class="[^"]*"></i>\s*', "", text)
    dest.write_text(text)


if __name__ == "__main__":
    typer.run(main)
