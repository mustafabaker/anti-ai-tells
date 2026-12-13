# Docs, Markdown, reports, comments and summaries

_Loaded on demand from `anti-ai-tells`._

### 4. Docs, Markdown, reports, comments, summaries

| Prohibited pattern | Replacement |
|---|---|
| Markup in the wrong medium: Markdown (`#`, `**bold**`, `[text](url)`, `---` dividers) pasted into wikitext/HTML/plain text; wikitext wrapped in triple-backtick fences; internal tokens leaked (`contentReference[oaicite:1]`, `turn0search0search0`, `[cite: 1]`, `grok_card`) | Render in the target format and test it. Strip every internal citation token. Markdown in an actual `.md` file is correct and stays. |
| Heading errors: repeated H1 title, multiple H1s, skipped levels, empty heading-only sections | Follow the destination template's hierarchy exactly. |
| Emoji in headings/list steps; emoji-numbered steps (`🚀 Step 1`) | Plain numbered steps. |
| **Placeholders left in**: `[Your Name]`, `[Article Title]`, `[Insert date]`, `INSERT_SOURCE_URL_HERE`, `PASTE_URL_HERE`, `example.com/source1`, `2025-XX-XX`, `(Add your URL here)` | Fill with a verified value, or delete the field/section. An intentional template must be labelled as a template for the user to fill, never passed off as finished. |
| **Citation tells**: several broken/404 links in new text; invalid ISBN checksum; unresolvable DOI; DOI resolving to an unrelated paper; book citation with no page number/URL where the pages do not support the claim; tracking parameters kept (`?utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`); references defined but never used inline; `↩` footnote artefacts | Open every link/DOI/ISBN and confirm it resolves to the cited work. Add page numbers. Strip tracking parameters. Wire each reference inline or prune it. Never invent a citation, quote, or page number. |
| Tables for two-row prose facts; prose forced into tables | Table only for genuine comparison data (3+ rows/columns the reader will compare). |
| **Edit summaries / commit messages / PR descriptions** in canned form: `Revised for clarity and compliance with [guidelines], improved neutrality and verifiability while preserving the original meaning...`, `**Concise edit summary:** ...`, itemising template parameter names, `Addressing reviewer feedback by...` | One terse line in the repo's own convention: what changed and why. Example: `fix: retry once on 503 in upload (#482)`. |
| **Comment/message tells**: customer-service apology template (`I have carefully reviewed... I apologise for any inconvenience I may have caused. If there are specific issues, please point them out...`), claiming human effort to deflect (`my comments reflect my thoughts`), asking critics to specify exactly what is wrong, `let's focus on content, not process` deflection, invented policy/shortcut citations (a `WP:XYZ` shortcut that does not exist), salutations/valedictions in a technical comment | Direct reply on the substance. Cite only documents you opened. Apologise specifically for a specific thing, once, or not at all. In review mode these are flags for a human to check, not proof of authorship. |
| Section summaries repeating the section (`In summary...`, `In conclusion...` as a ritual closer, including in reports) | End at the last finding. A report's closing needs the decision/ask, not a restatement. |
| Pronounced unexplained style shift inside one document (flawless formal half, rough half) | One voice throughout. If you edited human text, keep its voice; do not re-render it in house AI style. |
