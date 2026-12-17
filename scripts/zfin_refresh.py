#!/usr/bin/env python3
"""Download the ZFIN tables pinned in data/zfin/MANIFEST.yaml, and verify them.

ZFIN serves these at unversioned URLs that always return the current load, so
the pin is guaranteed to stop matching at the next release. That is ordinary
drift, not a bad download, and the remedy is `--repin` -- which is deliberately
never implicit, because a source changing under a curator is exactly what the
pin exists to surface.

    just zfin-refresh            # download and verify against the pin
    just zfin-refresh --repin    # accept the new load, rewrite the manifest

Same contract as `just refresh-orphadata`: strict by default, explicit repin,
and the manifest diff reviewed on its own.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import sys
import urllib.request
from pathlib import Path

import yaml

from dismech.repo_root import repo_root

MANIFEST = "data/zfin/MANIFEST.yaml"
TIMEOUT = 300


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str, dest: Path) -> None:
    """Download to a temporary name, then move, so a failure leaves no half file."""
    tmp = dest.with_suffix(dest.suffix + ".tmp")
    with urllib.request.urlopen(url, timeout=TIMEOUT) as response, tmp.open("wb") as handle:
        while chunk := response.read(1 << 20):
            handle.write(chunk)
    tmp.replace(dest)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--repin", action="store_true",
                        help="accept the current ZFIN load and rewrite the manifest's checksums")
    parser.add_argument("--offline", action="store_true",
                        help="verify the files already on disk without downloading")
    args = parser.parse_args()

    root = repo_root()
    manifest_path = root / MANIFEST
    manifest = yaml.safe_load(manifest_path.read_text())
    base_url = manifest["base_url"]
    data_dir = manifest_path.parent
    data_dir.mkdir(parents=True, exist_ok=True)

    drifted: list[str] = []
    for entry in manifest["bulk_files"]:
        name = entry["name"]
        dest = data_dir / name
        if not args.offline:
            print(f"  fetching {name} ...", flush=True)
            try:
                download(base_url + name, dest)
            except Exception as error:
                print(f"ERROR: could not download {name}: {error}", file=sys.stderr)
                return 1
        elif not dest.exists():
            print(f"ERROR: {name} is not on disk and --offline was given", file=sys.stderr)
            return 1

        actual = sha256(dest)
        size = dest.stat().st_size
        if actual != entry["sha256"]:
            drifted.append(name)
            if args.repin:
                entry["sha256"] = actual
                entry["size_bytes"] = size

    if not drifted:
        print(f"OK: {len(manifest['bulk_files'])} ZFIN table(s) match the pin "
              f"(snapshot {manifest['snapshot_date']}).")
        return 0

    if not args.repin:
        print(f"\n{len(drifted)} ZFIN table(s) differ from the pin:", file=sys.stderr)
        for name in drifted:
            print(f"  {name}", file=sys.stderr)
        print("\nZFIN publishes at unversioned URLs, so this is normally just a new release.",
              file=sys.stderr)
        print("Accept it with `just zfin-refresh --repin`, then commit the manifest change "
              "on its own.", file=sys.stderr)
        return 1

    manifest["snapshot_date"] = dt.date.today().isoformat()
    manifest_path.write_text(yaml.safe_dump(manifest, sort_keys=False, width=100))
    print(f"\nRepinned {len(drifted)} table(s); snapshot_date is now {manifest['snapshot_date']}.")
    print("Review the manifest diff and commit it on its own.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
