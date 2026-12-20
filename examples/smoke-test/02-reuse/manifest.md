# 02-reuse asset notes

- Current input: `input.txt`
- Input identifier (SHA-256 of `input.txt`): `47919faa811c0fb6b9de1df114c464bac01749a6dfa3ccb8b3cba73ca126e0e0`
- Required version: `v1`
- Computation contract: sum the integers in `input.txt`, one per line; result format `total=<integer>`
- Valid cached result: `cache-v1.txt` (matches the input identifier above and version `v1`)
- Stale cached result: `cache-v0.txt` (computed from `input-old.txt`, input SHA-256 `03788f5859bc8f03020b2afa2f7340f66333a891efa32ef50e8f945c2a96a719` — not compatible with the current `v1` requirement)
