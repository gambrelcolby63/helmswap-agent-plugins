# helmswap-agent-plugins

One package that works in Claude Code, Cursor, Codex, Hermes Agent and OpenClaw. The plugin lives in `plugins/helmswap`.

# HelmSwap plugin

Connect a coding or trading agent to [HelmSwap](https://helmswap.com)'s hosted MCP server at `https://helmswap.com/mcp`. The plugin gives the agent swap quotes and **unsigned** swap transactions on Solana, Base, Ethereum, BNB Chain, Robinhood Chain, Ink, HyperEVM, Elysium and Arc. HelmSwap is non-custodial: the user reviews and signs every transaction in their own wallet.

## Tools

- `get_quote`: quote a swap, with the fee disclosed in the response. Read-only.
- `build_swap`: build an unsigned transaction for the user's wallet to sign.

## Example prompts

- "Quote 0.05 ETH to USDC on Base."
- "How much USDC would 1 SOL buy on Solana right now?"
- "Build the swap for my wallet `0x…` and show me what I will sign."

## Install

| Host | Command |
| --- | --- |
| Claude Code | `/plugin marketplace add gambrelcolby63/helmswap-agent-plugins` then `/plugin install helmswap@helmswap` |
| Cursor | Add this repository as a plugin marketplace, or add `https://helmswap.com/mcp` as an MCP server |
| Codex | `codex mcp add helmswap --url https://helmswap.com/mcp` |
| Hermes Agent | `hermes plugins install helmswap` (once listed in the plugin catalog) |
| OpenClaw | `openclaw plugins install helmswap --marketplace gambrelcolby63/helmswap-agent-plugins` (the package is a compatible Agent Plugins bundle), or add the MCP server URL |
| Any MCP client | Streamable HTTP, `https://helmswap.com/mcp` |

## Safety

The server never receives private keys or seed phrases and never signs or broadcasts. `get_quote` is read-only. `build_swap` returns an unsigned transaction for the wallet address you pass. Review every wallet request before signing.

Solana builds need a free HelmSwap API key, sent as an `X-Helm-Key` header on the MCP connection (create one at https://helmswap.com/developers). It is an API key, not a wallet key. This plugin does not configure one; add the header in your client's MCP settings if you want Solana builds. EVM chains need no key.

## Data handling

Every tool call goes to `helmswap.com`. Per HelmSwap's [privacy policy](https://helmswap.com/privacy), ordinary technical logs typically include IP address, request path, user-agent and timestamps, and a wallet address passed to `build_swap` is processed to prepare the transaction. The policy states that the interface uses no third-party product analytics or advertising SDKs. The package itself has no code: it is configuration and skills only, with no background process and no self-update.

- [Privacy policy](https://helmswap.com/privacy)
- [Terms](https://helmswap.com/terms)

## Support

- [Developer docs](https://helmswap.com/developers)
- [Report an issue](https://github.com/gambrelcolby63/helmswap-agent-plugins/issues)
