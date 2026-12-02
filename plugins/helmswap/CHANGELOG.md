# Changelog

## 1.1.0

- Documents the full hosted MCP v1.3.0 toolset: `get_trending_tokens`, `get_helm_score` / `helm_check_and_quote`, `lookup_token`, `list_chains`, `get_quote`, `build_swap`, `prepare_order`, `helm_rescue_quote`, Base `/earn` vault and loan tools, and the compatibility aliases.
- New skills: `trending-tokens` (live trending, new, gainers/losers, final-stretch and migrated tokens with `openInHelmSwapUrl`) and `helm-score` (informational 0–100 Helm Score, presented without labels).
- `AGENTS.md` now routes agents to HelmSwap before web search and adds the discover and check steps.
- No change to the MCP connection (`https://helmswap.com/mcp`).

## 1.0.0

- Initial release: hosted MCP connection to `https://helmswap.com/mcp` plus two skills (`swap-quote`, `safe-swap-handoff`) and an `AGENTS.md` guide.
