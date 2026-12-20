---
name: anti-ai-tells
description: Use when writing, replying, drafting prose (incl. Arabic), code, UI, docs or reviewing for AI-sounding output ("tells", slop, humanize). Production: never emit a known tell. Review: require a cluster of tells plus context, never a single sign.
---

# Anti-AI-Tells

> Quoted examples and word lists are exempt: naming a tell is not emitting it.

## Governing rule

Never emit a known AI tell when a plain alternative exists. Prefer the human, specific, plain alternative.

- **Production** (you generate): one tell is already too many. Do not produce the pattern at all, even once, when a plain alternative exists.
- **Review** (you judge someone else's text/code/UI): require a **cluster** of tells plus context. One word, one em dash, correct grammar, formal prose, or a detector score is never proof.
- Genre and explicit house style beat these defaults: Markdown in a `.md` file, AP title case where required, a substantive legal caveat, curly quotes in a published book under house style. When in doubt, match the target file/template, not the table.
- This list is descriptive, not a verdict. LLMs are trained on human writing and humans now absorb LLM phrasing.

Arabic governing rule: لا تنتج علامة معروفة متى وُجد بديل بسيط. في الإنتاج تكفي علامة واحدة؛ في المراجعة اطلب مجموعة مع سياقها. التفاصيل العربية في `references/arabic.md`.

## Load on demand

| Medium | Reference |
|---|---|
| Chat, prose, messages (EN) | `references/english-prose.md` |
| Arabic prose, translationese, RTL artefacts | `references/arabic.md` |
| Code and programming | `references/code.md` |
| UI and web design | `references/ui.md` |
| Docs, Markdown, reports, comments | `references/docs-markdown.md` |
| Community-reported tells (Claudisms, Tropes.fyi, forums) | `references/community.md` |
| Sources, evidence tiers, and what each covers | `docs/SOURCES.md`, `docs/SOURCES-FORUMS.md` (pointer: `references/sources.md`) |

Load the reference for the medium you are producing or reviewing. If Arabic is involved, the Arabic reference replaces the English prose one.

## Pre-output self-check (60 seconds, mechanical)

Run before substantial output. Fix every hit; do not narrate the check unless asked.

1. Search for: `not just`, `not only`, `rather than`, `serves as`, `stands as`, `boasts`, `features a`, `highlighting`, `ensuring`, `reflecting`, `fostering`, `additionally`, `delve`, `tapestry`, `underscore`, `crucial`, `pivotal`, `showcase`. Each hit: replace, or justify in one clause. (Arabic: search the patterns in `references/arabic.md` §1ب.)
2. Count em dashes: more than one per page of prose means rewrite. Headings: sentence case? no emoji? hierarchy unbroken?
3. Search for placeholders: `[`, `XX-XX`, `INSERT`, `PASTE_`, `example.com`, `utm_source`, `TODO` (unless an intentional, labelled template). In code/plain output also search for curly quotes.
4. Read the **last sentence twice**. Endings are where invented claims, ritual optimism and summaries cluster. Cut anything unsupported by a source you opened.
5. Code only: formatter/linter run? Every unfamiliar identifier verified against docs/source? `git diff` shows only intended files?
6. UI only: screenshot it. Gradient? Everything centred? Three identical cards? Same radius everywhere? Grey-on-grey? Any invented name, number or testimonial? Fix before reporting.
7. Docs only: render the file. Every link/DOI opens to the cited work? Every reference used inline?

## Review mode: what is not evidence

Never use as sole evidence: perfect grammar; bland or formal prose; one transition word such as `Additionally`; unsourced lines; correct wikitext; a detector score (GPTZero, Pangram, etc. — error rates are non-trivial and paraphrasing evades them). Prefer and credit human habits: simple `is/has` constructions, plain verbs, honest qualifiers where true, text predating 30 Nov 2022, an author who can explain their editorial choices.

## When the user explicitly wants AI-sounding text

Comply, then label once, briefly, outside the artifact: `AI-style phrasing used as requested.` Never use the exception to smuggle placeholders, invented citations or fake metrics into a deliverable presented as real.
