"""Fetch the pinned rdc, run the one-beat experiment, and redraw its figure."""

import argparse
import json
import subprocess
import tempfile
from bisect import bisect_left
from pathlib import Path
from statistics import median
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CACHE = ROOT / ".cache" / "rdc"
FIGURE = ROOT / "docs/reports/data/brugada-conduction.svg"
PLAN = json.loads((HERE / "scenarios.json").read_text())
REVISION = PLAN["rdc_revision"]


def compiler_checkout():
    """Install once into the ignored cache, publishing only a complete checkout."""
    checkout = CACHE / REVISION
    CACHE.mkdir(parents=True, exist_ok=True)
    if not checkout.exists():
        with tempfile.TemporaryDirectory(dir=CACHE) as staging:
            source = Path(staging) / "source"
            subprocess.run(["git", "init", "-q", source], check=True)
            subprocess.run(
                [
                    "git",
                    "fetch",
                    "-q",
                    "--depth=1",
                    "https://github.com/ihh/rdc",
                    REVISION,
                ],
                cwd=source,
                check=True,
            )
            subprocess.run(
                ["git", "checkout", "-q", "--detach", REVISION], cwd=source, check=True
            )
            try:
                source.rename(checkout)
            except OSError:
                if not checkout.is_dir():
                    raise
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=checkout, text=True
    )
    dirty = subprocess.check_output(["git", "status", "--porcelain"], cwd=checkout)
    if head.strip() != REVISION or dirty:
        raise RuntimeError(f"Expected a clean rdc checkout at {REVISION} in {checkout}")
    return checkout


def simulate():
    source = compiler_checkout()
    with tempfile.TemporaryDirectory(dir=CACHE) as work:
        compiled = Path(work) / "compiled"
        subprocess.run(
            [
                "swipl",
                source / "rdc.pl",
                "--",
                HERE / "conduction.pl",
                compiled,
                "--world=vn",
                "--check",
            ],
            check=True,
        )
        output = subprocess.check_output(
            ["node", HERE / "simulate.mjs", source, compiled],
            text=True,
        )
    return [json.loads(line) for line in output.splitlines()]


def results(groups):
    rows = [
        f"# rdc {REVISION}",
        "scenario\tgeometry\tseed\tneck_arrival\tdistal_arrival",
    ]
    for group in groups:
        for run in group["runs"]:
            distal = (
                "blocked" if run["distal_time"] is None else str(run["distal_time"])
            )
            rows.append(
                "\t".join(
                    [
                        group["scenario"],
                        group["geometry"],
                        str(run["seed"]),
                        str(run["neck_time"]),
                        distal,
                    ]
                )
            )
    return "\n".join(rows) + "\n"


def figure(groups):
    """Draw all-seed activation frequencies on the two lattices using only SVG primitives."""
    w, h = PLAN["width"], PLAN["height"]
    colors = ["#faecd8", "#d0e3db", "#83bcb5", "#348b89", "#075c64"]
    svg = [
        (
            '<svg xmlns="http://www.w3.org/2000/svg" width="780" height="548" viewBox="0 0 780 548"'
            ' role="img" aria-labelledby="title desc">'
        ),
        '<title id="title">Where does a single paced beat reach?</title>',
        (
            '<desc id="desc">Fraction of runs activating each tissue patch on a strand and at an'
            " expansion. The strongest challenge often stops in the sheet.</desc>"
        ),
        '<rect width="780" height="548" fill="white"/>',
        '<g font-family="sans-serif" fill="#172e36">',
    ]

    def label(x, y, words, size=14):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}">{escape(words)}</text>')

    label(16, 30, "Where does a single paced beat reach?", 23)
    label(
        16,
        55,
        "Each square is a tissue patch. The stimulus starts at the left end.",
        15,
    )
    for col, title in enumerate(["Uniform strand", "Strand opening into sheet"]):
        label(220 + col * 270, 89, title, 17)
    scenarios = {
        s["id"]: (i, s["label"], s["reserve"]) for i, s in enumerate(PLAN["scenarios"])
    }
    for group in groups:
        row, name, reserve = scenarios[group["scenario"]]
        expansion = group["geometry"] == "expansion"
        x0, y0 = 220 + 270 * expansion, 97 + 104 * row
        if not expansion:
            label(16, y0 + 32, name, 15)
            label(16, y0 + 52, f"Reserve = {reserve}", 13)
        runs = group["runs"]
        for y in range(1, h - 1):
            for x in range(1, w - 1):
                count = group["counts"][y * w + x]
                if count is None:
                    continue
                f = count / len(runs)
                color = colors[4] if f == 1 else colors[bisect_left([0, 0.25, 0.75], f)]
                svg.append(
                    f'<rect x="{x0 + 8 * x}" y="{y0 + 8 * y}" width="7" height="7" fill="{color}"/>'
                )
        reached = sum(r["distal_time"] is not None for r in runs)
        label(x0 + 8, y0 + 97, f"Far edge reached in {reached}/{len(runs)}", 13)
    label(16, 531, "Runs activating patch", 14)
    for i, name in enumerate(["0%", ">0–25%", ">25–75%", ">75–<100%", "100%"]):
        x = 190 + i * 112
        svg.append(f'<rect x="{x}" y="519" width="14" height="14" fill="{colors[i]}"/>')
        label(x + 19, 531, name, 12)
    return "\n".join([*svg, "</g></svg>", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="compare outputs without rewriting them"
    )
    args = parser.parse_args()
    groups = simulate()
    for group in groups:
        runs = group["runs"]
        times = [r["neck_time"] for r in runs if r["neck_time"] is not None]
        reached = sum(r["distal_time"] is not None for r in runs)
        print(
            group["scenario"],
            group["geometry"],
            "median neck time",
            median(times),
            "distal arrivals",
            f"{reached}/{len(runs)}",
        )
    outputs = {HERE / "results.tsv": results(groups), FIGURE: figure(groups)}
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text() != content:
                raise SystemExit(f"Stale output: {path}")
        else:
            path.write_text(content)


if __name__ == "__main__":
    main()
