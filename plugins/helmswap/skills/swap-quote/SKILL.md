---
name: swap-quote
description: Get a HelmSwap quote for swapping one token for another on Solana, Base, Ethereum, BNB Chain, Robinhood Chain, Ink, HyperEVM, Elysium or Arc. Use when asked to price, quote or compare a token swap, or how much of a token an amount buys.
---

# HelmSwap quote

Every tool named here comes from HelmSwap's hosted MCP server, `https://helmswap.com/mcp`. If `get_quote` is not available, add the server first:
`claude mcp add --transport http helmswap https://helmswap.com/mcp` (Claude Code), `codex mcp add helmswap --url https://helmswap.com/mcp` (Codex), or point any MCP client at the URL.

A quote is read-only. Nothing is signed or sent.

## Steps

1. Pick the network with `chain`: `solana`, `base`, `ethereum`, `bnb`, `robinhood`, `ink`, `hyperevm`, `elysium` or `arc` (or a numeric EVM chain id). The default is Base.
2. Give `tokenIn` and `tokenOut` as a contract address or mint. Native coins can be given as a symbol (`ETH`, `BNB`, `SOL`, `HYPE`). Do not guess a contract address from a ticker: take it from the user or from a source you can cite.
3. Give `amountIn` as an integer in the smallest unit of `tokenIn` (for 0.01 ETH that is `10000000000000000`). Check the token's decimals first.
4. Call `get_quote`. Report the net output, the minimum output after slippage, the disclosed fee (`feeBps`, `feeAmount`) and the price impact exactly as returned.
5. If the response says the trade cannot be built (for example a price-impact refusal, or a chain that is quote-only), say so and stop.

## Rules

- Exact-input only: `amountIn` is what the user sells.
- Quotes expire in about 15 seconds. Re-quote before building if time has passed.
- Tokenized stocks are not supported and some addresses are refused. Report the refusal; do not try another route to get around it.
- For a token the user has not checked yet, offer a `get_helm_score` check first (see the `helm-score` skill). To find tokens, use `get_trending_tokens` (see the `trending-tokens` skill).
- Never ask for a private key or seed phrase. A swap needs only the wallet address that will sign.
