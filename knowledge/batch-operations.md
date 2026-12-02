# Batch operations

## Investigating a failed intake

Retain the input batch, process exit code, exception stack and application commit
SHA. Compare the failing record with the data contract and inspect the relevant
normalization code. Check recent changes without assuming that the most recent
commit caused the failure.

Run a bounded reproduction locally before proposing changes. Add regression
coverage to the existing test suite and verify that it fails on the original
revision for the observed reason. The repaired implementation must pass that test
and the existing suite. Do not change input data to hide a processing defect.

## Release and replay

A green CI run means the checks passed for its recorded commit. It does not mean
the fix is deployed or that failed orders have been processed. A reviewer decides
whether the change can be merged and released. Replay authorization is separate:
check whether any downstream fulfilment accepted work before submitting a batch
again. Order Intake does not maintain a delivery ledger or deduplicate replays.

For incomplete shipping information, send rejected order IDs and reasons to the
order owner for correction. Do not drop rejected records or substitute a country.
