# Contributing

Thanks for considering a source or a fix. The skill prefers verified evidence and plain writing. Before opening a pull request:

## Add or change a source

1. Pick the right tier in `docs/SOURCES.md`:
   - `A`: peer-reviewed journal or conference paper
   - `P`: preprint or archival paper, not yet peer-reviewed
   - `B`: official report, industry data, or trusted UX research
   - `C`: reputable journalism
   - `W`: Wikipedia (secondary inventory)
   - `D`: community report (edit `docs/SOURCES-FORUMS.md` only)
   - `E`: local skill file
2. Add one row with: author and year, title, venue, a working DOI or URL, and a one-line statement of what the source supports and what it does not prove. For a preprint, say "preprint".
3. Verify the metadata through OpenAlex, Crossref, or arXiv, and open the abstract or paper. A DOI that resolves is not enough if the claim is not in the paper. Note any HTTP 403 that blocks automated checks.
4. If the source supports a rule table, add it to the evidence note at the bottom of the matching reference file. Do not present an observational or industry source as proof that one text was generated.
5. If a source replaces an existing claim, update both the row and the evidence note in the same pull request.

## Fix a claim or a typo

Keep the change minimal and update `CHANGELOG.md` under the unreleased or current version. Correct attribution errors explicitly when the old wording was wrong.

## Checks before a pull request

```bash
python3 tests/tell_counter.py --check
python3 scripts/check_sources.py --check
python3 scripts/check_sources.py --links   # optional, needs network
```

The first two must pass. `--links` reports blocked or rate-limited sites; dead 404 links in the canonical bibliography must be fixed or annotated with an archive link.

## Cutting a release

1. Update `CHANGELOG.md` and `VERSION` following semantic versioning: patch for typos, minor for new sources or checks, major for a rule change that alters outputs.
2. Run all checks above on a clean branch.
3. Commit with a descriptive message, tag `vX.Y.Z`, then push the branch and tag.
4. If detector evidence is included, save raw responses under `tests/raw/<date>/` and link them from `tests/DETECTOR-RESULTS.md`. Do not overwrite an older run; add a dated recheck section instead.
