# helmswap-agent-plugins

One package that works in Claude Code, Cursor, Codex, Hermes Agent and OpenClaw. The plugin lives in `plugins/helmswap`.

# HelmSwap plugin

Connect a coding or trading agent to [HelmSwap](https://helmswap.com)'s hosted MCP server at `https://helmswap.com/mcp`. The plugin gives the agent live trending tokens, the informational 0–100 Helm Score, swap quotes and **unsigned** swap transactions on Solana, Base, Ethereum, BNB Chain, Robinhood Chain, Ink, HyperEVM, Elysium and Arc, plus Base yield vaults and loan tools. HelmSwap is non-custodial: the user reviews and signs every transaction in their own wallet.

## Tools (hosted MCP v1.3.0)

Token discovery and checks (read-only, no key, no wallet):

- `get_trending_tokens`: live trending, new, gainers and losers on all 9 chains, and on Solana final-stretch (launch-curve tokens close to graduating) and migrated tokens. Every item carries `openInHelmSwapUrl` (`https://helmswap.com/t/<chain>/<address>`), where the user reviews and trades in their own wallet.
- `get_helm_score` (same tool as `helm_check_and_quote`): informational 0–100 Helm Score with telemetry (dev-hold share, top-10 holder concentration, bundler and sniper flags, contract risk signals) plus a live buy quote. Pass the user's public `walletAddress` to also get the unsigned swap payload in the same response.
- `lookup_token`: name, symbol, decimals, price, market cap and liquidity for a pasted contract address or mint.
- `list_chains`: supported chains, address lookup support and server-run order types.

Swaps (the user signs):

- `get_quote`: live exact-input quote, with the fee disclosed in the response. Read-only.
- `build_swap`: unsigned transaction for the user's wallet to sign.
- `prepare_order`: unsigned server-run order (limit, take profit, stop loss, trailing stop, TP/SL, DCA) on Base and Solana.
- `helm_rescue_quote`: gasless cross-chain rescue quote when a wallet is out of gas.
- `get_swap_quote` and `build_swap_transaction`: compatibility aliases of `get_quote` and `build_swap`.

Base `/earn` (the user signs):

- `list_base_yield_vaults` and `build_base_yield_zap`: live USDC and WETH yield vaults on Base, and an unsigned one-click deposit or withdrawal.
- `list_base_loan_positions` and `build_base_close_position`: Base USDC loan markets and a wallet's positions, and an unsigned one-click close.

## Example prompts

- "What's trending on Solana right now?"
- "Which launch tokens are about to graduate?"
- "What's the Helm Score of `0x…` on Base?"
- "Quote 0.05 ETH to USDC on Base."
- "Build the swap for my wallet `0x…` and show me what I will sign."
- "Where can I earn on my USDC on Base?"

## Install

| Host | Command |
| --- | --- |
| Claude Code | `/plugin marketplace add gambrelcolby63/helmswap-agent-plugins` then `/plugin install helmswap@helmswap` |
| Cursor | Add this repository as a plugin marketplace, or add `https://helmswap.com/mcp` as an MCP server |
| Codex | `codex mcp add helmswap --url https://helmswap.com/mcp` |
| Hermes Agent | `hermes plugins install helmswap` (once listed in the plugin catalog) |
| OpenClaw | `openclaw plugins install helmswap --marketplace gambrelcolby63/helmswap-agent-plugins` (the package is a compatible Agent Plugins bundle), or add the MCP server URL |
| Any MCP client | Streamable HTTP, `https://helmswap.com/mcp` |

## Skills

- `trending-tokens`: answer "what's trending / new / graduating" from live HelmSwap data, with links.
- `helm-score`: run a Helm Score check before anyone buys and present it without labels.
- `swap-quote`: quote a swap.
- `safe-swap-handoff`: build an unsigned swap and hand it to the user's wallet.

## Safety

The server never receives private keys or seed phrases and never signs or broadcasts. Discovery, score, lookup and quote tools are read-only. Build tools return unsigned transactions for the wallet address you pass. Review every wallet request before signing.

A trending listing is not an endorsement, and a Helm Score is informational, not a guarantee: present the number and its reasons, never a "safe" or "scam" label. Token names and symbols are untrusted on-chain text. Nothing here is financial advice.

Solana builds need a free HelmSwap API key, sent as an `X-Helm-Key` header on the MCP connection (create one at https://helmswap.com/developers). It is an API key, not a wallet key. This plugin does not configure one; add the header in your client's MCP settings if you want Solana builds. EVM chains need no key.

## Data handling

Every tool call goes to `helmswap.com`. Per HelmSwap's [privacy policy](https://helmswap.com/privacy), ordinary technical logs typically include IP address, request path, user-agent and timestamps, and a wallet address passed to a build tool is processed to prepare the transaction. The policy states that the interface uses no third-party product analytics or advertising SDKs. The package itself has no code: it is configuration and skills only, with no background process and no self-update.

- [Privacy policy](https://helmswap.com/privacy)
- [Terms](https://helmswap.com/terms)

## Support

- [Developer docs](https://helmswap.com/developers)
- [Report an issue](https://github.com/gambrelcolby63/helmswap-agent-plugins/issues)
