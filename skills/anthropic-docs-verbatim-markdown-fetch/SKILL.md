---
name: anthropic-docs-verbatim-markdown-fetch
description: "Use when a Claude documentation page appears truncated or summarized and you need to verify a setting, flag or exact term."
---

# Read exact Claude documentation text

Locate the canonical page on the official documentation site. Check the locale and product. If the site provides a Markdown link, use it. Where supported, try the canonical page path with a `.md` suffix or request Markdown through content negotiation.

```sh
curl --fail --location --show-error --silent --max-time 30 \
  --header 'Accept: text/markdown' --output "$work/page.md" \
  --write-out '%{http_code} %{content_type} %{url_effective}\n' "$url"
```

Use a fresh local work directory and a verified public URL. Inspect the final host, content type, heading and ending. A successful response can contain HTML, navigation or an error. If Markdown is unavailable, use the original page directly.

Search for the term literally and read the surrounding section, including version notes and exceptions. Cross-check flags against the installed tool's help when relevant. Cite the canonical source and keep any quotation brief.
