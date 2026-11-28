---
name: safe-swap-handoff
description: Build an unsigned HelmSwap swap transaction for the user's own wallet to review and sign. Use when the user asks to swap, buy or sell a token through HelmSwap and wants a transaction to sign.
---

# HelmSwap: build an unsigned swap and hand it over

Every tool named here comes from HelmSwap's hosted MCP server, `https://helmswap.com/mcp`. HelmSwap never holds keys, never signs and never broadcasts: the user's wallet signs and sends.

## Steps

1. **Quote** with `get_quote` (see the `swap-quote` skill). Show the user the net output, minimum output, fee and price impact.
2. **Confirm** the swap with the user: tokens, amount, chain, slippage. Do not build a transaction the user has not asked for.
3. **Build** with `build_swap`: pass the `quote` object from `get_quote` unchanged (it carries the signed quote ticket) and `recipient`, the user's own wallet address. An address only, never a key or seed phrase.
4. **Hand over** the unsigned transaction (`to`, `data`, `value`, `chainId` on EVM; a base64 transaction on Solana) and any approval step that must be signed first. Say plainly that nothing has been sent and that the user signs in their own wallet.
5. **Stop.** Signing and sending are the user's move. Do not claim the swap happened.

## Solana

Solana builds need a free HelmSwap API key sent as an `X-Helm-Key` header on the MCP connection. Get one at https://helmswap.com/developers. It is an API key, not a wallet key. EVM builds do not need one.

## Rules

- If `build_swap` refuses (for example a price-impact limit, or a quote that expired), report the reason. Re-quote once if the ticket expired; do not retry in a loop.
- Check that the recipient address matches the chain: `0x…` for EVM, base58 for Solana.
- Present warnings and refusals to the user as returned.
