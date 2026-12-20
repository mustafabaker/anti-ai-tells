# Code and programming tells

_Loaded on demand from `anti-ai-tells`._

### 2. Code and programming

Wikipedia has no dedicated code-style tells list equivalent to WP:AISIGNS. The items below are grounded in studies WP's `Vibe coding` and `AI-assisted software development` articles cite (CodeRabbit 2025: AI co-authored PRs had about 1.7x more major issues, naming inconsistencies and formatting errors elevated; Veracode Oct 2025: functionality rose, security did not), plus the NON-Wikipedia sources in the bibliography. In review mode, drift from the host repo is the signal, not any single generic name.

| Prohibited pattern | Replacement |
|---|---|
| Naming inconsistency: camelCase/snake_case mixed in one file, one entity called user/customer/client/account in different places, generic identifiers (`data`, `temp`, `value`, `result`, `manager`, `handler`) where the repo uses specific names | Match the repo's existing convention exactly. One term per concept. Name for the role in this codebase. Run the repo linter/formatter before delivery. |
| Formatting drift: spacing, indentation, blank lines, import order, brace style that differ from the surrounding file | Run the project's formatter and linter. Match the file you are editing, not a generic default. |
| Hallucinated API, package, function, path, CLI flag, or config key: plausible-looking, nonexistent, or right-API-wrong-parameters | Open the docs/source/import and verify every unfamiliar call. Never invent a signature. If unverified, say so; do not ship it as working. |
| Incorrect dependency that bypasses the repo's installed stack; flawed control flow; misconfiguration presented as correct | Use dependencies already in the repo. Trace the branch you changed. State what you ran (tests/build) and what you did not. |
| Generic scaffolding and over-engineering: factory/strategy/base-class/config layer for a single use, placeholder/TODO functions, commented-out blocks, duplicate helpers, copy-pasted code instead of reusing an existing helper | Smallest structure the task needs. Reuse what the codebase already has. Delete dead code instead of leaving it commented out. |
| Surface correctness: happy path only, swallowed exceptions, missing null/empty/error handling for failures the task can actually hit | Handle the real failure modes, propagate errors, add a test for the branch you touched. Do not add theatrical handling for impossible cases. |
| Comments that restate code, generic docstrings, banner comments, emoji in code comments | Comment why/constraint/invariant only, at the repo's density. Identifier and comment style follows the repo, even if other rules in this skill would differ. |
| Insecure defaults typical of generated snippets: hardcoded secrets, auth disabled, unsafe queries, debug left on | Secure default from the start: secrets from environment, parameterized queries, no weakening of auth for convenience. |
| Unverified delivery: "done" with no build/test evidence | Run the repo's build/tests/lint. Report exactly what passed and what was not checked. |

### Evidence notes (2026-12-20)

- Style inconsistencies are measured, not impressionistic: Wang et al. (2025, PACMSE, `10.1145/3715749`) built a 24-type coding-style inconsistency taxonomy.
- Quality and security: Liu et al. (2024, TOSEM, `10.1145/3643674`) on ChatGPT code quality issues; Fu et al. (2025, TOSEM, `10.1145/3716848`) on security weaknesses in Copilot code inside GitHub projects; arXiv 2603.28592 on real-world AI-code debt; arXiv 2606.23130 on vulnerabilities in vibe-coded apps; arXiv 2611.38347 on missing tests (52.8% versus about 90% in popular projects); arXiv 2604.16754 on review cost.
- These findings describe risk and prevalence. A single naming choice or comment style is not proof of AI authorship; match the host repository and require context.
