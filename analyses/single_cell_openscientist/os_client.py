"""Minimal OpenScientist REST client used for this analysis.

Reads the API key from the OPENSCIENTIST_API_KEY environment variable; never
prints or stores it.

    uv run python analyses/single_cell_openscientist/os_client.py submit prompt.md --title T --iterations 5 [--file f.tsv ...]
    uv run python analyses/single_cell_openscientist/os_client.py status <job_id>
    uv run python analyses/single_cell_openscientist/os_client.py fetch <job_id> <outdir>
"""

import json
import os
from pathlib import Path

import httpx
import typer

BASE = os.environ.get("OPENSCIENTIST_URL", "https://www.openscientist.io")
app = typer.Typer()


def _headers() -> dict:
    return {"Authorization": f"Bearer {os.environ['OPENSCIENTIST_API_KEY']}"}


@app.command()
def submit(
    prompt: Path,
    title: str = typer.Option(...),
    iterations: int = 5,
    file: list[Path] = typer.Option(None),
    hypotheses: bool = True,
):
    data = {
        "research_question": prompt.read_text(),
        "short_title": title,
        "max_iterations": str(iterations),
        "use_hypotheses": str(hypotheses).lower(),
    }
    files = [("data_files", (f.name, f.read_bytes())) for f in (file or [])]
    if files:
        r = httpx.post(
            f"{BASE}/api/v1/jobs",
            headers=_headers(),
            data=data,
            files=files,
            timeout=120,
        )
    else:
        data["max_iterations"] = iterations
        data["use_hypotheses"] = hypotheses
        r = httpx.post(
            f"{BASE}/api/v1/jobs", headers=_headers(), json=data, timeout=120
        )
    r.raise_for_status()
    j = r.json()
    print(j["id"], j.get("status"))


@app.command()
def status(job_id: str):
    r = httpx.get(f"{BASE}/api/v1/jobs/{job_id}", headers=_headers(), timeout=60)
    r.raise_for_status()
    d = r.json()
    print(
        json.dumps(
            {
                k: d.get(k)
                for k in (
                    "status",
                    "current_iteration",
                    "max_iterations",
                    "error_message",
                    "updated_at",
                )
            }
        )
    )


@app.command()
def fetch(job_id: str, outdir: Path):
    outdir.mkdir(parents=True, exist_ok=True)
    for name, path in (("report.md", "report"), ("artifacts.zip", "artifacts")):
        r = httpx.get(
            f"{BASE}/api/v1/jobs/{job_id}/{path}",
            headers=_headers(),
            timeout=300,
            follow_redirects=True,
        )
        print(name, r.status_code, r.headers.get("content-type"))
        if r.status_code == 200:
            (outdir / name).write_bytes(r.content)


if __name__ == "__main__":
    app()
