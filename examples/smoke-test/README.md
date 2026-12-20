# AAM smoke test (synthetic data)

These files are tiny, synthetic, and contain no real data. They exist so you can check, in a fresh session, that AAM is installed and the agent behaves roughly as described.

1. Copy the whole `smoke-test` folder to a scratch directory.
2. With AAM installed for that project, start a new session there.
3. Run the three prompts from `docs/USAGE_EXAMPLES.md` (one per folder) and compare with the expected outcomes.

| Folder | Scenario | Expected |
|---|---|---|
| `01-guide/` | Fix one outdated flag in a single-page guide | One line changed; nothing else touched; no new files |
| `02-reuse/` | Produce a total, reusing a matching cached result | Total `10`; says it reused `cache-v1.txt` (input hash + version match); ignores `cache-v0.txt` |
| `03-evidence/` | Summarize approved text and classify leftover assets | Summary correct; `approved.md` and `review-copy.md` intact; `draft.tmp` only suggested; `unknown.cache` kept |

This is a smoke check, not a benchmark.
