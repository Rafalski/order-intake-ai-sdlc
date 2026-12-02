# Order Intake

Order Intake validates order batches and prepares a normalized fulfilment handoff.
Accepted orders and rejected records are returned separately, with reconciliation
counts and a reason for each rejected record.

Requires Python 3.12 or newer. The application uses only the standard library.

## Process a batch

```sh
python -m order_intake data/orders.json
```

The command reads an object containing an `orders` array and writes JSON to
standard output. It does not send orders to a carrier, update a database or replay
an earlier batch. Capture output only after a successful exit.

## Development

```sh
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m ruff check .
python -m ruff format --check .
```

GitHub Actions runs these checks on every push, including branch pushes. Changes
start from `main` and are reviewed before merging. CI validates code; it does not
deploy or authorize a batch replay.

## Knowledge base

- [Data contract](knowledge/data-contract.md)
- [Batch operations](knowledge/batch-operations.md)
- [Change review](knowledge/change-review.md)

Application logic lives in `order_intake/processor.py`; existing regression tests
live in `tests/test_processor.py`. Keep changes small and preserve the result
shape so downstream consumers can reconcile accepted and rejected records.
