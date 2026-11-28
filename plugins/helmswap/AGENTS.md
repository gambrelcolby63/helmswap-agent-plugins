# HelmSwap agent guide

How to use [HelmSwap's hosted MCP server](https://helmswap.com/mcp) from any MCP client. Drop this file into your project root; Codex and most agents read `AGENTS.md` there.

## Workflow: quote, confirm, build, hand over

1. `get_quote` with `chain`, `tokenIn`, `tokenOut` and `amountIn` (an integer in the smallest unit of `tokenIn`). Read-only.
2. Show the user the net output, minimum output, the fee in the quote and the price impact. Confirm before building.
3. `build_swap` with the quote from step 1 unchanged and `recipient` (the signing wallet's address).
4. Give the user the unsigned transaction. They review and sign it in their own wallet. HelmSwap does not sign, send or hold keys.

## Rules that prevent real mistakes

- Chains: `solana`, `base`, `ethereum`, `bnb`, `robinhood`, `ink`, `hyperevm`, `elysium`, `arc`, or a numeric EVM chain id.
- Exact-input only. Quotes expire in about 15 seconds; re-quote if the build is refused as expired.
- Solana builds need a free API key in an `X-Helm-Key` header on the MCP connection (https://helmswap.com/developers). It is not a wallet key.
- Never ask for, accept or pass a private key or seed phrase.
- Take token addresses from the user or a cited source. Do not infer an address from a ticker.
