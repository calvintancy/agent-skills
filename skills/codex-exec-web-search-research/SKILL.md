---
name: codex-exec-web-search-research
description: "Use for authorized web research through Codex exec or when checking whether search is available in a particular CLI environment."
---

# Verify web research with the Codex CLI

Check that the requested tool, provider and network access are permitted. Use only public search terms. Keep private context, identifiers and files out of prompts and use a clean working directory with minimal access.

1. Inspect `codex --help` and `codex exec --help` for supported options, their position and the active search mode. A global option may be rejected after the subcommand. Distinguish cached and live search where currency matters.
2. Follow the active profile. When using the Astra defaults, pass `--model gpt-6.3-astra --effort xhigh` for routine lookups or `--model gpt-6.3-astra --effort max` for consequential research judgments. Keep both values on retry. Report unsupported settings without silently changing the request.
3. Define the question, evidence standard and time window. Request a direct source URL for each material claim, a brief explanation of the relevant evidence and explicit gaps. Ask for a compact answer.
4. Confirm search actually ran. A shell connectivity error and integrated tool availability are separate observations. Respect both sets of restrictions. If required search is unavailable, identify the unsupported claims.
5. Open the cited sources, verify publication dates, units and context, and resolve disagreements against the strongest evidence. Distinguish original sources from aggregators.

Return the checked claims with citations and identify any remaining uncertainty. Save files only to an authorized location.
