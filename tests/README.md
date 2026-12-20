# Tests and evidence

- `BEFORE.md`, `AFTER.md`, `COMPARISON.md`: single-sample rule-off versus rule-on demonstration.
- `folio/`: 3x3 paired run across three control and three skill reps, with `SUMMARY.md`.
- `DETECTOR-RESULTS.md`: detector access log from 2026-12-13, plus a dated 2026-12-20 recheck.
- `tell_counter.py`: deterministic term list and counter. `python3 tests/tell_counter.py --check` must reproduce control totals 9/8/3 (mean 6.67) and skill totals 0/0/0.
- `raw/2026-12-20/`: SSE responses saved from the recheck. The human control carries `class="human"`; the quota files carry the ZeroGPU error text. The earlier BEFORE/AFTER event IDs expired, so their full HTML is not stored here.

These tests are worked examples, not a statistical study. A detector score is never treated as authorship evidence.
