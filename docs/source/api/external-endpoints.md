# Public-read API inventory

This inventory describes public-read interfaces, not a declaration of what any current Syndicate deployment exposes. It separates upstream Stellar interfaces documented by their operator from Syndicate paths recorded in the prior public documentation. No production Syndicate calls were made.

## Verified upstream interfaces

| Public interface | Use |
| --- | --- |
| [SEP-2 Federation](https://github.com/stellar/stellar-protocol/blob/master/ecosystem/sep-0002.md) | Resolve a Stellar address (a name and domain) through the federation server advertised for that domain. Only submit addresses you are authorized to use. |
| [Horizon asset list](https://developers.stellar.org/docs/data/apis/horizon/api-reference/list-all-assets) | Query on-ledger asset records. Use both the asset code and the Stellar issuer account to identify a classic asset unambiguously. |
| [Horizon account list](https://developers.stellar.org/docs/data/apis/horizon/api-reference/list-all-accounts) | Read public Stellar account information with appropriate filters and pagination. |
| [Horizon claimable balance list](https://developers.stellar.org/docs/data/apis/horizon/api-reference/list-all-claimable-balances) | Read public claimable balance records as a separate ledger collection. |

Horizon results reflect what its API indexes. They are not a transfer agent register or a statement of legal ownership. An application that computes totals should document exactly which on-ledger balances it includes and whether it covers off-ledger or contract-held positions.

## Previously documented Syndicate paths

The previous TAD3 docs described [stellar-address lookup](https://github.com/blocktransfer/TAD3-docs/blob/d7938a83a154c9bd76ed89a7c3f36bf962557b51/docs/source/api/external-endpoints.md#L9) and [on-ledger asset reads](https://github.com/blocktransfer/TAD3-docs/blob/d7938a83a154c9bd76ed89a7c3f36bf962557b51/docs/source/api/external-endpoints.md#L14-L28). It does not establish a current public deployment, response contract, or rate limit. Use the upstream references above until the service owner pins an explicitly published gateway contract and base URL.

| Method and path | Operation described in that revision |
| --- | --- |
| `GET /federation` with `type=NAME` | Resolve a BlockTransfer Stellar address to a public account identifier. |
| `GET /assets/{code}` | Look up a public on-ledger asset summary; the historical document also describes an issuer CIK lookup. |
| `GET /assets/{code}/outstanding` | Read an on-ledger supply aggregate; do not assume it includes all registered shares. |
| `GET /assets/{code}/balances` | Read an asset's on-ledger balance aggregate. |

Include a route in the published contract only once its public visibility, upstream or owned schema, supported inputs, rate limits, and versioned base URL are verified. Exclude private, operator-only, or identity-enriching modes from public examples and inventories.
