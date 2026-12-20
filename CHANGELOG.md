# Changelog

All notable changes to this skill. Versions follow semantic versioning.

## [1.1.0] - 2026-12-20

Evidence and reproducibility release. No governing rule or tell table was changed; existing installs get stronger sources, fixes, and checks.

### Added

- Tiered canonical bibliography in `docs/SOURCES.md` (tiers W, A, P, B, C, D, E) with 22 new entries: 11 peer-reviewed papers, 6 preprints, 2 official reports or surveys, and 3 Nielsen Norman Group UX articles. Metadata verified via OpenAlex, Crossref, arXiv, and DOI probes on 2026-12-20.
- Evidence notes in `references/english-prose.md`, `references/arabic.md`, `references/code.md`, and `references/ui.md`, so each medium states what its sources can and cannot prove.
- `tests/tell_counter.py`: deterministic term-list counter; `--check` reproduces the published BEFORE/AFTER and folio numbers (control totals 9, 8, 3; mean 6.67; skill totals 0, 0, 0).
- `scripts/check_sources.py`: offline bibliography validator; `--links` probes URLs and reports status.
- `.github/workflows/checks.yml` running the counter and bibliography validator on push and pull request.
- `CONTRIBUTING.md`, this changelog, `VERSION`, and `.gitignore`.
- `tests/raw/2026-12-20/`: saved SSE evidence for the human control and quota errors from the detector recheck.

### Changed

- `references/sources.md` is now a short pointer to `docs/SOURCES.md`; the duplicated bibliography was removed.
- `README.md` structure, validation status, and sources sections reflect the tiered bibliography and the 2026-12-20 recheck. Weak Arabic wording on one rule was simplified.
- `tests/DETECTOR-RESULTS.md` marks `search_`/`extract_` tokens as session-local provenance that readers cannot resolve, and records the 2026-12-20 recheck without replacing the 2026-12-13 log.
- `tests/folio/SUMMARY.md` points to the reproducible counter.
- `templates/AGENTS-block.md` and `README.md` replaced excess em dashes with commas, colons, or semicolons.

### Fixed

- `docs/SOURCES.md` credited the EU-LISA report to ENISA; corrected to EU-LISA after checking the PDF cover.
- `references/arabic.md` translated indentation as "تجعيدات"; corrected to "إزاحة". A triple-backtick fence inside a Markdown table cell was replaced with prose.
- Local skill paths now use `/` instead of a backslash before `SKILL.md`.
- Encoded the Wikipedia `Pangram (AI detector)` URL so Markdown parsers and link checkers do not truncate it at the parenthesis.

## [1.0.0] - 2026-12-13

Initial public skill: governing rule, on-demand references, Wikipedia and non-Wikipedia sources, BEFORE/AFTER and folio tests, detector log.
