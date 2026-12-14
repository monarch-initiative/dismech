# Explainers

Explainers are standalone HTML pages for topics that read better as a designed
page than as prose: a flow diagram, a colour-coded board, a side-by-side
comparison. Each one opens as its own page, outside the site theme. The
Markdown docs remain the reference; an explainer is an illustrated companion.

- <a href="model-routing.html" target="_self">How curation tasks are routed to models</a>:
  how difficulty labels send curation issues to Haiku, Sonnet, Opus or Fable
  through `.github/agent-config.yaml`, what an open-weight model would need to
  take a tier, and how the Jev decision model is used to prioritize evidence
  review. Companion to [Agent Model Config](../agent-config.md).

## Adding an explainer

Use an explainer only when the layout carries meaning that Markdown cannot.
Anything that is mainly text, tables or code belongs in an ordinary Markdown
page, which is themed, searchable and easier to edit.

1. Put the page at `docs/explainers/<slug>.html`, as a single self-contained
   file. A claude.ai artifact has no `<!doctype>`, `<html>`, `<head>` or
   `<body>` (the artifact host adds them), so wrap it into a full document
   with a `<meta charset="utf-8">`, a viewport meta and its `<title>`.
2. Keep it under 300 KB. Inline styles and scripts; embed no large `data:`
   URIs and no external images. External scripts must be a pinned version
   from cdnjs, jsDelivr or unpkg; the only external stylesheet allowed is
   Google Fonts, and it needs a fallback font.
3. Check its facts against `main` before committing. An explainer is a
   snapshot, so date any counts it quotes.
4. Add an entry above: a link with `target="_self"` and one or two sentences
   saying what the page explains. The `target` makes the browser do a full
   page load instead of Material's instant (XHR) navigation.
5. Run `just check-explainers`, which enforces all of this and runs on every
   PR, and `just gen-schema-docs` to see the built site.
