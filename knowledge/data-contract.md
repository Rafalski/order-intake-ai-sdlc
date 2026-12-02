# Order intake data contract

## Input

A batch is an object with an `orders` array. Each order contains:

| Field | Rule |
| --- | --- |
| `order_id` | Non-empty text; preserve the source identifier after trimming |
| `sku` | Non-empty text identifying the product |
| `quantity` | Positive integer; booleans are not quantities |
| `shipping_country` | Two-letter ASCII country code; trim and uppercase before handoff |

Partner intake may contain incomplete shipping information. An absent, null or
blank shipping country makes that order ineligible for fulfilment. Reject that
record with `shipping_country_required`; do not infer a country from currency,
customer name, another order or a workspace default. Non-text values and malformed
codes use `shipping_country_invalid`. This validates format, not membership in a
current geographical registry.

## Output and reconciliation

Return `accepted`, `rejected` and `summary`. Each rejected record retains its
`order_id` when available and one machine-readable reason. Received count must
equal accepted plus rejected count. Preserve the relative order of accepted
records. Unrelated source metadata must not enter the fulfilment handoff.

A record-level validation failure must not prevent other valid orders from being
processed. A malformed top-level batch is a batch-level error. Unexpected software
exceptions must remain visible rather than being converted to silent success.
