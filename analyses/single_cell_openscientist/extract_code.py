"""Extract the code OpenScientist executed from a job's iteration transcripts.

Each `execute_code` tool call is written as one numbered .py file so the
analysis can be read and re-run outside the platform.

    uv run python analyses/single_cell_openscientist/extract_code.py results/A/unz/provenance results/A/code
"""

import json
from pathlib import Path

import typer


def main(transcript_dir: Path, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    files = sorted(
        transcript_dir.glob("iter*_transcript.json"),
        key=lambda p: int(p.name[4:].split("_")[0]),
    )
    n = 0
    for f in files:
        it = f.name.split("_")[0]
        for ev in json.loads(f.read_text()):
            if ev.get("type") == "tool_call" and ev.get("tool", "").endswith(
                "execute_code"
            ):
                args = ev.get("arguments") or {}
                code = args.get("code") or args.get("source") or ""
                if not code:
                    continue
                n += 1
                desc = (args.get("description") or "").replace("\n", " ")
                (out_dir / f"{n:03d}_{it}.py").write_text(f"# {it}: {desc}\n{code}\n")
    print(n, "code cells written to", out_dir)


if __name__ == "__main__":
    typer.run(main)
