"""Show what one arm/probe/adjudication `claude -p` call would send, without a model call.

Runs run_all.call_cli once with a stub user prompt and the real arm system prompt, with ANTHROPIC_BASE_URL
pointed at a local server that saves each request body (never headers) and answers 400, so nothing reaches the
API. Prints the body's size and parts: system prompt, tool definitions, and each message block, with the
account e-mail address redacted. Token counts are not available offline; tokens = bytes / BYTES_PER_TOKEN is
a rough estimate calibrated on the one measured call below.

    uv run python cli_context_check.py [--port 18099] [--save DIR]

Measured 2026-12-09 (claude 2.1.341). Before the minimal-context change, run from this directory: 377,753 bytes,
of which 311,427 characters were the repository's CLAUDE.md and 36,026 an environment/MCP/skills section, plus
8 tool definitions; the same call on 2026-12-09 17:38 UTC reported 140,207 input tokens (2.69 bytes per token).
After: about 5,700 bytes and the StructuredOutput tool only, so roughly 2,100 tokens.
"""
from __future__ import annotations

import argparse
import http.server
import itertools
import json
import os
import re
import sys
import tempfile
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
BYTES_PER_TOKEN = 377_753 / 140_207
_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def serve(port: int, out: Path) -> http.server.ThreadingHTTPServer:
    n = itertools.count()

    class H(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            body = self.rfile.read(int(self.headers.get("content-length", 0)))
            (out / f"req{next(n)}.json").write_bytes(body)
            msg = json.dumps({"type": "error", "error": {"type": "invalid_request_error",
                                                         "message": "cli_context_check capture"}}).encode()
            self.send_response(400)
            self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(msg)))
            self.end_headers()
            self.wfile.write(msg)

        def do_GET(self):
            self.send_response(404)
            self.end_headers()

        def log_message(self, *a):
            pass
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def summarise(path: Path) -> dict:
    b = json.loads(path.read_bytes())
    sysp = b.get("system")
    syst = sysp if isinstance(sysp, str) else "".join(x.get("text", "") for x in sysp or [])
    blocks = []
    for m in b.get("messages", []):
        for c in m["content"] if isinstance(m["content"], list) else [{"type": "text", "text": m["content"]}]:
            t = _EMAIL.sub("<email>", c.get("text", ""))
            blocks.append({"role": m["role"], "chars": len(t), "starts": t[:90].replace("\n", " ")})
    size = path.stat().st_size
    return {"body_bytes": size, "est_tokens": round(size / BYTES_PER_TOKEN), "system_chars": len(syst),
            "tools": [t.get("name") for t in b.get("tools") or []], "tool_def_chars": len(json.dumps(b.get("tools") or [])),
            "effort": (b.get("output_config") or {}).get("effort"), "messages": blocks}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--port", type=int, default=18099)
    ap.add_argument("--save", type=Path, help="keep the captured bodies here (they contain the account e-mail)")
    a = ap.parse_args()
    out = a.save or Path(tempfile.mkdtemp(prefix="dr_capture_"))
    out.mkdir(parents=True, exist_ok=True)
    srv = serve(a.port, out)
    os.environ.update(ANTHROPIC_BASE_URL=f"http://127.0.0.1:{a.port}", CLAUDE_CODE_MAX_RETRIES="0")
    sys.path.insert(0, str(HERE))
    import run_all
    system = (HERE / "prompts" / "arm_system.md").read_text().split("-->", 1)[1].strip()
    _out, meta = run_all.call_cli("Stub user prompt: propose candidates for disease X before 1990.", system)
    srv.shutdown()
    bodies = sorted(out.glob("req*.json"))
    if not bodies:
        sys.exit("no request captured")
    print(json.dumps({"call": {k: meta.get(k) for k in ("exit_code", "error_class", "error_first_line")},
                      "context_loaded": meta.get("context_loaded"), "request": summarise(bodies[0])}, indent=1))
    if not a.save:
        for f in bodies:
            f.unlink()
        out.rmdir()


if __name__ == "__main__":
    main()
