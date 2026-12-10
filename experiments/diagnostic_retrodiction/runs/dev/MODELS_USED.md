# Models used (dev)

Written 2026-12-10T02:55:29+00:00 from `runs/dev/provenance.jsonl` (71 call records counted; 4 superseded records excluded, listed below). One model family and one agent (Claude Code) by design (README, Decisions, *Single model family*).

| Stage | Path | Model requested | Model returned | claude CLI | Calls | OK | Input tokens | Output tokens | First | Last |
|---|---|---|---|---|---|---|---|---|---|---|
| a4_gate | claude -p (json) | claude-opus-5-5 | None | 2.1.340 (Claude Code) | 32 | 0 | 0 | 0 | 2026-12-09T17:40:26+00:00 | 2026-12-09T17:41:02+00:00 |
| a4_gate | claude -p (json) | claude-opus-5-5 | claude-opus-5-5 | 2.1.340 (Claude Code) | 19 | 19 | 2664079 | 68462 | 2026-12-09T17:38:06+00:00 | 2026-12-09T17:40:57+00:00 |
| a4_gate | claude -p (stream-json, minimal context) | claude-opus-5-5 | claude-opus-5-5 | 2.1.341 (Claude Code) | 16 | 16 | 35235 | 51222 | 2026-12-09T21:01:19+00:00 | 2026-12-09T21:05:11+00:00 |
| curation | claude -p (stream-json) | claude-opus-5-5 | claude-opus-5-5 | 2.1.341 (Claude Code) | 4 | 4 | 23116991 | 127907 | 2026-12-10T01:43:09+00:00 | 2026-12-10T02:28:07+00:00 |

- **Models returned:** claude-opus-5-5.
- **Git SHAs:** 305d2e7e151ee75aaa1933836c41fca722550e6f, 427fa9129a72b3a60e42b86860268c6320417eac, 8e6283e202d581447afd4908d7566e34a4fff2e0.
- **RUN_CONFIG.yaml SHA-256:** 0dd0cd161312caf42f430a633c7029ea12830bfca5571871442500b5dbb53d68, 4ac032fd101a42cad73c03a55bc0574e4dffda316f370b57720e6658a5a03708.
- **Outputs without a provenance record:** 0.
- **Warning:** calls span more than one commit or run configuration.

Superseded records (kept in provenance.jsonl, excluded from every count above):

- curation, run-20261209T220827Z: 4 records (error (exit 1), ok). usage cap reached; rerun at 2026-12-10T01:43:09+00:00
