---
name: anti-ai-tells
description: Prevents AI "tells" in any output and detects them when reviewing, in English and in Arabic. Use whenever writing or replying in chat, drafting or editing prose (including Arabic prose), creating content, messages, comments, docs, Markdown or reports, designing UI, building websites, writing or reviewing code, generating Arabic text in files, or reviewing text, code or UI for AI-sounding output. Use even when the user never mentions AI style, "humanize", or slop. Apply before sending any substantial output past the pre-output self-check.
---

# Anti-AI-Tells

> ملحوظة: طبّق نفس الفحص على العربية وفق القسم العربي أدناه، وارجع إلى `arabic-writing` للغة العربية نفسها.

## English

### Governing rule

**Never emit a known AI tell. Prefer the human, specific, plain alternative.**

- This list is **descriptive, not a verdict**. One tell in human text proves nothing: LLMs are trained on human writing, humans now absorb LLM phrasing, and several tells are genre-correct (Markdown in a README, a real list of three, a substantive legal caveat, curly quotes in a published book under house style). WP:AISIGNS states this explicitly.
- For **production** (you are generating), that caveat does not weaken the rule: do not produce the pattern at all, even once, when a plain alternative exists.
- For **review** (you are judging someone else's text/code/UI), require a **cluster** of tells plus context. Never accuse on a single word, an em dash, correct grammar, formal prose, or unsourced lines alone. See "Review mode" below.
- Genre and explicit house style win over the defaults below: AP-style title case where the outlet requires it, Markdown where the file is Markdown, an em dash where literary house style uses them sparingly. When in doubt, match the target file/template, not the table.
- Quoted examples and word lists in this skill are exempt: naming a tell is not emitting it.
- Arabic output has its own tell inventory (translationese patterns, Arabic puffery calques, RTL/Unicode artefacts). That inventory is in the Arabic section below and is **sourced from the local `arabic-writing` and `arabic-rtl-fixer-ai-skill` skills, not from Wikipedia**. No Arabic edition of WP:AISIGNS was found (ar.wikipedia search, 2026-12-13), so all Arabic-specific rules here come from those local skills.

### 1. Chat, prose, messages, comments

| Prohibited pattern | Replacement |
|---|---|
| Chatbot framing: `Certainly!`, `Of course!`, `You're absolutely right!`, `I hope this helps`, `Here is a ...`, `Would you like me to ...?`, `Is there anything else?`, `Let me know if...`, `more detailed breakdown` | Answer directly. No opener, no offer to continue, no sign-off unless the genre needs one. |
| **AI-vocabulary stacking** (era table below): delve, tapestry, underscore (verb), crucial, pivotal, vibrant, intricate, meticulous, showcase, foster, bolster, garner, testament, landscape (abstract), additionally (sentence opener) | Plain word: examine, show, important, key, bright, detailed, careful, add. One incidental use is human; stacking several in one passage is the tell. Never stack. |
| **Negative parallelism**: `It's not X, it's Y` / `Not just X, but also Y` / `Not only X, but Y` / `No X. No Y. Just Z.` / `Y rather than X` | State Y directly. If X is a real misconception worth correcting, name it once with evidence: "X is wrong because... Y." Do not build the sentence on the contrast. |
| **Forced rule of three**: adjective, adjective, adjective; phrase, phrase, and phrase where only two (or four) things exist, stretched or compressed to fit | Use the real number of items. Two items: write two. Four: write four. |
| **Copula avoidance**: `serves as`, `stands as`, `marks`, `functions as`, `represents a`, `boasts`, `features`, `offers a`, `refers to` for "is/are/has" | `is`, `are`, `has`. "Gallery 825 is the exhibition space. It has four rooms." |
| **Superficial "-ing" analysis** tacked onto a fact: `..., highlighting its importance`, `ensuring...`, `reflecting...`, `contributing to...`, `fostering...`, `encompassing...`, `enhancing...`, `underscoring...` | Delete the tail, or state the concrete effect and who says so. A fact does not need a meaning attached. |
| **Significance puffery**: `a crucial/pivotal/vital/significant/key role/moment`, `a testament to`, `underscores its importance`, `reflects broader trends`, `symbolizing its enduring legacy`, `setting the stage for`, `marking a shift`, `key turning point`, `evolving landscape`, `focal point`, `indelible mark`, `forms part of the wider...` | State the fact and its size/date/count. Claim importance only with a specific, sourced reason. |
| `has/have shaped conversations/discussions/debate about...` | Name the actual debate, person, body, and date, or delete the claim. |
| **Notability/media puffery**: `featured in...`, `independent coverage`, `local/regional/national media outlets`, `trade publications`, `extensively documented across...` followed by outlet lists | Say what the person/org did or said, supported by the actual source. Do not list outlet types to prove worth. |
| **Identification-by-source padding**: `X identifies/lists/records/describes [subject] as...`, `is listed in`, `their profile lists` | State the fact directly: "Doe was CEO of ExampleCorp in 2017." Keep the source in the citation, not in the sentence. |
| `maintains an active/a strong digital/social media presence` | Delete, or give the specific account and what it posts. |
| **Vague connection**: `in connection with`, `connected to/with`, `in association with`, `associated with` (incl. `particularly/widely associated`) | State the exact relation: authored, chaired, taught at, member of, employee of, given by. |
| **Vague attribution**: `Experts argue`, `Industry reports`, `Observers have cited`, `Some critics argue`, `several sources` when one is cited, `such as` before an invented non-exhaustive list | Name the person/body/report, or say it is unknown/unverified. Count sources honestly. |
| **Outline formulas**: `Despite its [success], X faces several challenges... Despite these challenges, X continues to thrive...` / `Challenges and Legacy` / `Future Outlook` / `Awards and recognition` as a ritual section | Heading only if the material is real and substantial. Name the specific problem and its source. End at the last substantive fact; no ritual optimism. |
| **Hedging disclaimers**: `based on available information`, `specific details are limited/scarce`, `not widely documented/disclosed/available`, `information is limited in the provided search results`, `[claim] should be treated as X rather than Y`, `...does not by itself establish...`, `should not be confused with...`, `maintains a low profile / keeps personal details private` | Say what you verified, what you checked, and what remains unknown, once, plainly: "I could not verify X in Y (checked 2026-12-13)." Keep a caveat only when it changes a decision (legal, medical, safety). Never speculate about what the missing information "likely" is. |
| **Historical tells**: promotional language (`nestled in the heart of`, `boasts a vibrant, rich...`, `breathtaking`, `gateway to...`), knowledge cutoff (`As of my last knowledge update...`, `up to my last training...`), refusal persona (`As an AI language model, I cannot...`, `I'm sorry, but...`), section summaries (`In summary` / `In conclusion` / `Overall` restating the paragraph), abrupt mid-sentence cutoff, elegant variation (rotating synonyms for one referent: constraints, barriers, limitations for the same thing) | Plain neutral description. State the checked date or "unknown", never a training cutoff. Refuse or redirect in one plain sentence without naming yourself. End on the last point. Repeat the plain noun. Prefer `used/wrote/died/tried/moved` over `utilized/authored/passed away/attempted/relocated` where the plain word is accurate. |

#### AI-vocabulary era lists (WP:AISIGNS, verbatim sets)

Density matters: words co-occur. A post-2022 passage introducing many of these, many times, is the strongest prose tell. Synonyms of a listed word are not automatically tells; literal uses are exempt (underline a word, incidental music).

| Era | Overused words |
|---|---|
| 2023 to mid-2024 (GPT-4) | Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant |
| Mid-2024 to mid-2025 (GPT-4o) | align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, underscore, vibrant |
| Mid-2025 to mid-2026 (GPT-5) | emphasizing, enhance, highlighting, showcasing (plus the notability/attribution phrases above) |
| Mid-2026 onward (GPT-6) | challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally; also strict 8-20 word sentences with heavy comma/period density. **Caution:** WP:AISIGNS itself flags the source for this era unreliable and notes no examples are given yet. Treat this row as provisional, not established. |

Also on the WP watch list (any era): `deep dive`, `robust`, `meticulous/meticulously`. Grok output idiosyncratically overuses `causal`, `empirical`, `correlate`, and continues to overuse `underscore` (2026).

| Punctuation/style pattern | Replacement |
|---|---|
| Em dash overuse, especially spaced ` — ` where a comma, colon, parenthesis, or new sentence belongs (historical tell, 2022-Sep 2026; fading as newer models suppress it) | Commas, colons, parentheses, or split the sentence. Overcorrection is also a tell: do not write uniformly short sentences to prove you avoided em dashes. Vary length naturally. |
| Curly quotes/apostrophes `“”’` in chat, code, Markdown source, plain text | Straight `"` and `'`, unless a publishing house style requires curly. |
| Title Case headings (`Impact of Technology and Digitalization`) | Sentence case (`Impact of technology and digitalization`), unless house style requires title case. |
| Emoji at the start of headings or list entries (`🚀 Fast`, `✨ About me`) | No emoji in headings. Emoji in a casual message to a person who uses them is genre-correct, not a tell. |
| Boldface on many phrases in one passage; inline-header vertical lists (`**Label:** text` repeated) | Bold only a term at first definition. Use prose where an argument flows; a list where items are truly parallel. |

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

### 3. UI and web design

**NON-Wikipedia section.** Wikipedia (searched 2026-12-13: `"purple gradient" AI website` returned 0 hits; `AI slop` and Commons media pages cover images/video, not web UI) has no visual web-design tells list. Every item below is from the NON-Wikipedia sources cited in the bibliography. The common cause (Codex Design, SCALR): a brief with gaps gets filled with the most frequent pattern in training data, so unrelated businesses get the same page.

| Tell | Fix |
|---|---|
| Purple-to-blue (violet-to-indigo) gradient: hero background, buttons, glow behind hero; gradient clipped into headline text | One brand colour, flat. Gradients only where they encode meaning. Solid ink for headlines. |
| One default font everywhere: Inter/Geist/system sans at near-identical weights, or one fashionable Google font for everything, no hierarchy | A type scale with real size/weight contrast; a display face chosen for this product, not the framework default. |
| Everything centred: hero, section titles, cards, footer | Left-align body and titles. Centre only short single items. |
| Three identical feature cards: icon in a coloured circle, two-word title, one vague sentence, x3 in a perfect grid | Fewer features, each specific, each with its own proof (screenshot, number, name). |
| Same radius and same soft shadow on every card, button, image | Vary radius by hierarchy. Only raised elements cast shadows. |
| Glassmorphism/frosted cards, neon glow, cursor-following glow, on dark backgrounds | Hierarchy from spacing, type, and contrast, not effects. Frosted glass also breaks guaranteed contrast. |
| Emoji or untouched generic icon set (e.g. default Lucide) as illustration: sparkles, rockets, locks in circles | Show the product: real screenshots, photos, UI. Use a deliberate, consistent icon system where icons are needed. |
| Low-contrast dark mode: mid-grey text on near-identical background | Meet contrast minimums (WCAG AA: 4.5:1 body text). Test on a phone outdoors, not only a calibrated monitor. |
| Cards with a coloured left border stripe; badge/eyebrow uppercase label above every heading (`01 / 02 / 03` numbering, hairlines) | Real hierarchy: heading, space, image. Eyebrow/numbering only where sequence is real. |
| Uniform rhythm: every section same height, padding, structure; every section fades in on scroll | Vary section size and layout to give pace. Animate sparingly, respect reduced-motion. |
| Stock imagery: abstract 3D blobs, generic illustrations, no product image, no social-share image | The product itself. Real photos/screenshots. Include an OG image. |
| Filler copy and invented proof: `Unlock the power of`, `seamless`, `Fast. Secure. Simple.`, `Trusted by 10,000+ teams`, `Sarah K., CEO` | Say what it does, for whom, with verified numbers. Real names/logos/quotes, or none. Never invent a testimonial or a metric. |
| Second-wave defaults (Codex Design, late 2026): cream + serif + terracotta palette, one italic serif accent word in the headline, grain texture | Do not swap one uniform for the next. Derive palette, type, and texture from the brand, product, and audience, and note the choice. |

One tell is taste. A page showing six of these together, with no brand-specific decision visible, reads as generated.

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

### 5. Community-reported tells / علامات أبلغ عنها المجتمع

Forum- and tool-reported patterns checked 2026-12-13 (see `docs/SOURCES-FORUMS.md` for titles, dates, and access status). Labels say what kind of source each row rests on; a forum or tool report is an observation to avoid in production, not proof about anyone else's text. In review mode the governing rule still applies: cluster plus context, never one item alone.

| Pattern (NEW only) | Replacement | Source label |
|---|---|---|
| **Reflective-pose clefts**: `sit with`, `worth sitting with`, `keep coming back to`, `the question I keep coming back to`, `where I landed` / `where I come down`, `I didn't plan/set out to X, but… can't unsee` | State the point or feeling directly. Cut the frame that stages your own noticing. | Claudisms (HN-linked banlist) |
| **Worth-announcers and empty introducers**: `worth noting`, `worth talking about`, `worth a look`, `It's worth noting that…`; `Importantly,`, `Interestingly,`, `Notably,`, `It bears mentioning…` opening a point | Let the point show its own weight. Open with the point. | Claudisms; Tropes.fyi; r/ClaudeAI (forum) |
| **Scene-announcer transitions and preamble flattery**: `Here's the thing/kicker/catch…`, `Here's where it gets interesting`, `Let's break it down/unpack/explore`, `When it comes to…`, `At its core…`, `This is where X comes in`, `In today's rapidly evolving X…`, `Great question`, `I love that you asked` | Deliver the point, analogy, or answer without announcing it. Answer questions directly. | Claudisms (imported section); Tropes.fyi; r/ClaudeAI (forum) |
| **Reasoning leak, premise stacking, announce-and-count**: narrating your own deliberation (`I want to be exact about my own role here`), making a point two or three times in evidence before stating it, restating the question or prompt back, stating the exact count before listing (`Five things we wish to discuss`, `Four reasons why…`) | Do the task and produce the output. State the point once, then the evidence. List the items; do not count them first. | Tropes.fyi |
| **Invented compound labels and borrowed consensus**: `supervision paradox`, `acceleration trap`, `workload creep` used as established terms; `famously`, `notoriously`, `as we all know`, `a classic` borrowing consensus without a source | Name the mechanism in plain words, define any term you coin, or drop the label. Cite the consensus or drop it. | Tropes.fyi |
| **Crowned-singularity constructions**: `the one that surprised me most`, `the best thing you can do is…`, `helps most`, `the whole game` / `the whole [X]`, `the only thing that changed/matters` | Present each item at its real size. Rank only with a stated, sourced reason. | Claudisms |
| **Abstract placement and agency verbs**: `lives` (`the risk lives in…`), `the shape of…`, `hold/carry` a thought or tension, `attention moves onto…`, `the evidence points toward…`, `the word is doing the work` / `heavy lifting`, `hands you`, `rides along`, `pointed at` / `aimed at` (a tool), `turns on` (a pivot) | State the plain relation: is, depends on, shows up in, you get. Literal uses stay. | Claudisms |
| **Invented first-person observation and self-qualifying honesty**: `most people I've talked to`, `in my experience, most teams…`, `nobody I know`; `the honest version is…`, `honestly` qualifying your own claim | Name a real, checkable source or cut the sentence. Write as if your statements are honest by default; qualify external facts, not yourself. | Claudisms |
| **Added vocabulary** (not in the era lists above): `genuinely` (overused Claude tic), `load-bearing` for "important", `substrate`, `the physics of…`, `the engine` (metaphor), `shed light on`, `pave the way`, `harness` (verb), figurative `navigate the landscape`, `realm`, `transformative`, `game-changing`, `groundbreaking`, `cutting-edge`, `holistic`, `comprehensive` as corporate filler | Plain word: really, important, base layer, how it works, what drives it, explain, enable, use, area, field, changing, complete. | Claudisms; Tropes.fyi; r/ClaudeAI (forum) |
| **Composition tells**: Wh-headings as the default section shape (`Where the market is stuck today`, `What we do differently`); self-posed question-and-answer pairs (`The result? Devastating.`); one-point dilution (one claim restated many ways) and verbatim duplicated sections; empty quotable one-liners built to be lifted out; false ranges (`from innovation to implementation to…` with no real scale); rapid-fire historical analogies to borrow authority; patronizing analogy openers (`Think of it as…`, `Imagine a world where…`); comma-clipped trailing tails (`asked forty times, mentoring.`) | Headings that name the topic. State the claim once. End at the last substantive point with no stacked tail clauses. Use a scale only where one exists. | Tropes.fyi |
| **Symmetrical lists** (forum-reported): three-part lists where the third item is always longest; bullet lists where every list has the same item count and each item runs about the same word count | Vary length and count to match the real material. A list shaped by a template instead of its contents is the tell. | r/ClaudeAI; r/AskReddit (forum reports, excerpt-level) |
| **UI context leakage and redundant help text**: prompt, brief, or backend details in user-facing copy (`Built with Hugo`, a `100% client-side…` headline, a database field name turned into a button label, raw server state such as `Your upload is in the queue`); a hint beside a button that repeats the button; a disabled button labelled with its instruction (`Select items to import`) | Audit every string through the user's eyes. Delete build-tool names, architecture claims, and prompt leftovers. Let the button say the action and nothing beside it repeat it. | birep, "LLM UI Smells" Gist (HN 2026-12-06); corroborated by V2EX t/1254579 and ＠IT 2026-12-09 |
| **Fake telemetry and unmotivated flourish**: pulsing `LIVE`/`ACTIVE`/`VERIFIED`/`SYNCED`/`SYSTEM READY` badges and radar dots on static content; animated gradient borders and glows that signal no state change | Badges only for exceptional, dynamic, or non-default states. Animate only an in-flight process. If a flourish communicates nothing, cut it. | birep Gist (HN 2026-12-06) |
| **Card inception and fingernail tabs**: cards nested inside cards inside an auto-fit grid; a coloured pill or notch tab sticking out of a card's top edge | Separate content with spacing and type hierarchy, not more containers. Make the primary workspace large and asymmetric. | birep Gist (HN 2026-12-06) |
| **Interaction tells** (forum-reported): no priority, so every requested feature is dumped as an input into one panel; unconstrained corner-case expansion until the interaction explodes; quality smeared evenly over the whole page with no focal point | Prioritize ruthlessly. Constrain edge cases at the input, not in the interface. Give the main task visual priority and let secondary detail stay quiet. | V2EX t/1254579 (Chinese-language forum) |
| **Code comments: attribution, hedging, and step narration**: `// Generated by ChatGPT` / `Co-Authored-By: Claude` left in source; hedging comments (`// should work`, `// might not be the best approach`); numbered step comments (`// Step 1: Initialize…`) | Delete attribution and hedging from shipped code. Comment why, a constraint, or an invariant only, at the repo's density. | vibecheck linter (HN 2026-03-16) |
| **Type bypasses and ghost scaffold**: `as any` casts everywhere, chained assertions (`as unknown as T`), blanket `# type: ignore` with no error code; an unused `Protocol`/interface defined and never referenced; pass-through wrappers that only forward; repeated generic status envelopes/casts; stringified unknown errors; duplicated function signatures or duplicated test mock setup across files | Use the real type at the boundary. Delete unused abstractions and forwarding wrappers. Reuse the existing helper and mock setup instead of copying them. | vibecheck (HN 2026-03-16); slop-scan (HN 2026-04-15) |
| **Pasted-block indentation signature**: a pasted command or code block whose first line sits flush left while every following line is indented | Reindent the whole block to the surrounding file and run the formatter. Treat the mismatched block as an unverified paste until checked. | Xe Iaso note, 2025-12-01 (HN 2025-12-02; partial access) |
| **Deployment tells**: shipped on a default builder subdomain (for example a `*.vercel.app` address), a visible AI site-builder badge, starter-template title or meta description, no real 404 page, a blank page until JavaScript runs | Finish the deployment basics before calling a site done: own domain or deliberate subdomain, real metadata, a real 404 page, content that renders without a script-only shell. | vibecheck site check (tool-reported checks) |

### Pre-output self-check (60 seconds, mechanical)

Run before sending substantial output. Fix every hit; do not explain the check to the user unless asked.

1. Search your draft for: `not just`, `not only`, `rather than`, `serves as`, `stands as`, `boasts`, `features a`, `highlighting`, `ensuring`, `reflecting`, `fostering`, `additionally`, `delve`, `tapestry`, `underscore`, `crucial`, `pivotal`, `showcase`. Each hit: replace or justify in one clause.
2. Count em dashes. More than one per page of prose: rewrite. Count headings: sentence case? no emoji? hierarchy unbroken?
3. Search for placeholders: `[`, `XX-XX`, `INSERT`, `PASTE_`, `example.com`, `utm_source`, `TODO` (unless an intentional, labelled template). In code/plain output also search for curly quotes.
4. Read the **last sentence** twice. Endings are where invented claims, ritual optimism, and summaries cluster. Cut anything not supported by a source you opened.
5. Code only: formatter/linter run? Every unfamiliar identifier verified against docs/source? `git diff` shows only the intended files?
6. UI only: screenshot it. Gradient? Centred everything? Three identical cards? Same radius everywhere? Grey-on-grey text? Any invented name, number, or testimonial? Fix before reporting.
7. Docs only: render the file. Every link/DOI opens to the cited work? Every reference used inline?

### When the user explicitly wants AI-sounding text

Comply, then label once, briefly, outside the artifact: `AI-style phrasing used as requested.` Do not contaminate the rest of the work, and do not use the exception to smuggle placeholders, invented citations, or fake metrics into a deliverable presented as real.

### Review mode: what not to use as evidence

From WP:AISIGNS "Ineffective indicators" and "Signs of human writing":

- **Not evidence alone**: perfect grammar; bland or "robotic" prose; fancy, academic, or formal prose in general; mixing casual and formal registers; a transition word such as `Additionally` in isolation; unsourced content; bizarre wikitext; correct wikitext.
- **Human habits to prefer (and credit in review)**: simple `is/has` constructions; plain verbs (`wrote`, `used`, `tried`); honest superlatives and qualifiers (`the first`, `one of the best`, `perhaps`, `tends to`) where true; text predating 30 Nov 2022 (ChatGPT launch) is not chatbot output; an author who can explain their own editorial choices.
- Human detectability is near chance in controlled studies, and detectors (GPTZero, Pangram, etc.) have non-trivial error rates and are evadable by paraphrasing. Never present a detector score, or your own impression, as proof.

## العربية

### القاعدة الحاكمة

لا تنتج أبدا علامة معروفة من علامات الذكاء الاصطناعي. فضّل البديل البشري المحدد البسيط.

- هذه القائمة وصفية، وليست حكما. علامة واحدة في نص بشري لا تثبت شيئا. تدرّب النماذج على نصوص بشرية، والبشر الآن يلتقطون عبارات النماذج، وعدة علامات صحيحة في نوعها (Markdown داخل ملف README وعدد حقيقي قوامه ثلاثة وتحفظ قانوني جوهري وعلامات اقتباس ملتفة في كتاب منشور وفق أسلوب دار نشر). ينص WP:AISIGNS على هذا صراحة.
- في وضع الإنتاج (أنت من يولّد النص) لا يضعف هذا التحفظ القاعدة. لا تنتج النمط أبدا، ولو مرة واحدة، متى توافر بديل أبسط.
- في وضع المراجعة (تحكم على نص إنسان آخر أو شيفرته أو واجهته) اطلب مجموعة علامات مع سياقها. لا تتهم بناء على كلمة واحدة أو شرطة طويلة واحدة أو نحو سليم أو نثر رسمي أو سطور بلا مصدر وحده. انظر قسم «وضع المراجعة» أدناه.
- قدّم نوع النص وأسلوب المنصة الصريح على الافتراضات الواردة أدناه. وافق قالب الملف الهدف، ولا توافق الجدول عند التعارض.
- الأمثلة المقتبسة وقوائم الكلمات في هذه المهارة مستثناة. تسمية العلامة ليست إنتاجا لها.
- للعربية علامات خاصة بها (أنماط الترجمة الحرفية ومقابلات المبالغة العربية وآثار التنسيق وUnicode). مصدر هذه العلامات العربية مهارة `arabic-writing` المحلية ومهارة `arabic-rtl-fixer-ai-skill` المحلية، وليست ويكيبيديا. لم يُعثر على نسخة عربية من WP:AISIGNS (بحث ar.wikipedia في 2026-12-13)، لذا فكل القواعد العربية الخاصة هنا مصدرها هاتان المهارتان المحليتان.

### 1. المحادثة والنثر والرسائل والتعليقات

| النمط الممنوع | البديل |
|---|---|
| إطار محادثة روبوت: `Certainly!` و`Of course!` و`You're absolutely right!` و`I hope this helps` و`Here is a ...` و`Would you like me to ...?` و`Is there anything else?` و`Let me know if...` و`more detailed breakdown` | أجب مباشرة. لا مقدمة ولا عرض للمتابعة ولا خاتمة، إلا ما يطلبه النوع. |
| **تكديس مفردات الذكاء الاصطناعي** (جدول العصور أدناه): delve وtapestry وunderscore (فعلا) وcrucial وpivotal وvibrant وintricate وmeticulous وshowcase وfoster وbolster وgarner وtestament وlandscape (معنى مجردا) وadditionally في مطلع الجملة | كلمة عادية: examine وshow وimportant وkey وbright وdetailed وcareful وadd. استعمال واحد عرضي بشري. تكديس عدة كلمات في مقطع واحد علامة. لا تكدّس أبدا. |
| **التوازي السلبي**: `It's not X, it's Y` و`Not just X, but also Y` و`Not only X, but Y` و`No X. No Y. Just Z.` و`Y rather than X` | اذكر Y مباشرة. إن كان X تصورا خاطئا حقيقيا يستحق التصحيح فسمّه مرة واحدة بدليل: «X خطأ لأن... Y.» لا تبن الجملة على هذا التقابل. |
| **قاعدة الثلاثة القسرية**: صفة وصفة وصفة، أو عبارة وعبارة وعبارة في موضع لا توجد فيه إلا قائمتان أو أربع فقط، فتُمدد أو تُضغط لتناسب الرقم | استعمل العدد الحقيقي للعناصر. عنصران: اكتب اثنين. أربعة: اكتب أربعة. |
| **تجنب الفعل الناقص**: `serves as` و`stands as` و`marks` و`functions as` و`represents a` و`boasts` و`features` و`offers a` و`refers to` بدل «is» و«are» و«has» | استعمل `is` و`are` و`has`. مثال: «Gallery 825 is the exhibition space. It has four rooms.» |
| **التحليل السطحي اللاحق بصيغة -ing** ملحقا بحقيقة: `..., highlighting its importance` و`ensuring...` و`reflecting...` و`contributing to...` و`fostering...` و`encompassing...` و`enhancing...` و`underscoring...` | احذف الذيل، أو اذكر الأثر الملموس وقائله. الحقيقة لا تحتاج معنى ملحقا. |
| **مبالغة الأهمية**: `a crucial/pivotal/vital/significant/key role/moment` و`a testament to` و`underscores its importance` و`reflects broader trends` و`symbolizing its enduring legacy` و`setting the stage for` و`marking a shift` و`key turning point` و`evolving landscape` و`focal point` و`indelible mark` و`forms part of the wider...` | اذكر الحقيقة وحجمها وتاريخها وعددها. ادّع الأهمية بسبب محدد موثّق فقط. |
| `has/have shaped conversations/discussions/debate about...` | سمّ النقاش الحقيقي والشخص والهيئة والتاريخ، أو احذف الادعاء. |
| **مبالغة الشهرة والتغطية**: `featured in...` و`independent coverage` و`local/regional/national media outlets` و`trade publications` و`extensively documented across...` مع قوائم منافذ | قل ما فعله الشخص أو المنظمة أو ما قاله، مدعوما بالمصدر الفعلي. لا تسرد أنواع المنافذ لإثبات القيمة. |
| **حشو التعريف بالمصدر**: `X identifies/lists/records/describes [subject] as...` و`is listed in` و`their profile lists` | اذكر الحقيقة مباشرة: «Doe was CEO of ExampleCorp in 2017.» أبق المصدر في الحاشية لا في الجملة. |
| `maintains an active/a strong digital/social media presence` | احذف العبارة، أو اذكر الحساب المحدد وما ينشره. |
| **الربط الغامض**: `in connection with` و`connected to/with` و`in association with` و`associated with` (ومنها `particularly/widely associated`) | اذكر العلاقة الدقيقة: مؤلف أو رئيس أو درّس في أو عضو أو موظف أو منحه. |
| **الإسناد الغامض**: `Experts argue` و`Industry reports` و`Observers have cited` و`Some critics argue` و`several sources` مع مصدر واحد و`such as` قبل قائمة مخترعة غير حصرية | سمّ الشخص أو الهيئة أو التقرير، أو قل إن الأمر غير معروف أو غير متحقق منه. أحص المصادر بأمانة. |
| **صيغ المخطط الجامدة**: `Despite its [success], X faces several challenges... Despite these challenges, X continues to thrive...` و`Challenges and Legacy` و`Future Outlook` وقسم `Awards and recognition` طقسيا | العنوان فقط إن كان المحتوى حقيقيا جوهريا. سمّ المشكلة المحددة ومصدرها. اختم عند آخر حقيقة جوهرية، بلا تفاؤل طقسي. |
| **التحفظات التهربية**: `based on available information` و`specific details are limited/scarce` و`not widely documented/disclosed/available` و`information is limited in the provided search results` و`[claim] should be treated as X rather than Y` و`...does not by itself establish...` و`should not be confused with...` و`maintains a low profile / keeps personal details private` | قل ما تحققت منه وما فحصته وما بقي مجهولا مرة واحدة بوضوح: «I could not verify X in Y (checked 2026-12-13).» أبق التحفظ فقط متى غيّر قرارا (قانوني أو طبي أو سلامة). لا تتكهن بما «يحتمل» أن تكون عليه المعلومة الناقصة. |
| **العلامات التاريخية**: لغة ترويجية (`nestled in the heart of` و`boasts a vibrant, rich...` و`breathtaking` و`gateway to...`) وحد معرفة (`As of my last knowledge update...` و`up to my last training...`) وشخصية رفض (`As an AI language model, I cannot...` و`I'm sorry, but...`) وخلاصات أقسام (`In summary` و`In conclusion` و`Overall` معيدة شرح الفقرة) وانقطاع مفاجئ في منتصف الجملة وتنويع لفظي أنيق (تدوير مرادفات لمرجع واحد: constraints وbarriers وlimitations للشيء نفسه) | وصف محايد بسيط. اذكر تاريخ الفحص أو «غير معروف»، ولا تذكر حد التدريب أبدا. ارفض أو حوّل في جملة واحدة بسيطة بلا تسمية نفسك. اختم عند النقطة الأخيرة. كرر الاسم البسيط نفسه. فضّل `used/wrote/died/tried/moved` على `utilized/authored/passed away/attempted/relocated` متى صحت الكلمة البسيطة. |

#### 1ب. علامات خاصة بالعربية (من مهارة `arabic-writing` المحلية، وليست من ويكيبيديا)

هذه العلامات مصدرها قسم «اختبار الرائحة العربي» (AI-Arabic smell test) في مهارة `arabic-writing` المحلية. علامة واحدة عرضية خطأ بشري محتمل، وعدة علامات معا نمط آلي واضح. المقابلات العربية لفئات WP:AISIGNS (المبالغة في الأهمية والتحليل السطحي والإسناد الغامض وغيرها) تكييف لهذه الفئات في مخرجات عربية، وهي ليست قائمة ويكيبيديا عربية منقولة.

| علامة الذكاء الاصطناعي في العربية | البديل |
|---|---|
| **من قبل مع المبني للمجهول**: ✗ «تمّت مراجعة الخطة من قبل اللجنة» | فعل معلوم وسمّ الفاعل: ✓ «راجعت اللجنةُ الخطةَ». |
| **قام/قم ب + مصدر**: ✗ «قام بزيارة الموقع» و✗ «قم بإدخال كلمة المرور» | الفعل الواحد: ✓ «زار الموقع» و✓ «أدخِل كلمة المرور». يجوز المصدر عنوانا في واجهة (مثل «إدخال...» تسمية حقل). |
| **الخاص بك لكل «your»**: ✗ «الحساب الخاص بك» | اللاحقة المتصلة: ✓ «حسابك». |
| **إفراط يتم/تمّ بديلا عاما عن الفعل**: ✗ «يتم استخدام الأداة» | فعل حقيقي أو مبني للمجهول الداخلي: ✓ «تُستخدَم الأداة» أو أمر مباشر بفاعل معلوم. |
| **حيث غطاء عاما لمعان شتى**: ✗ استعمال حيث بمعنى الذي أو إذ أو لأنّ أو بينما في كل موضع | اختر الرابط على معناه: الذي أو إذ أو لأنّ أو بحيث أو بينما. احتفظ بكلمة حيث للمكان أو الموضع الفعلي وحده. |
| **نسخ رابطة إنجليزية (الهدف من... هو...)**: ✗ «الهدف من هذا البحث هو دراسة...» | قدّم الفعل: ✓ «يهدف هذا البحث إلى دراسة...». |
| **تراكم الواصلات الصريحة**: تكديس «بالإضافة إلى ذلك» و«علاوة على ذلك» و«من ناحية أخرى» في فقرة واحدة | صِل الواو أو الفاء أو ثم كما يفعل كاتب عربي. استعمل الواصلات الثقيلة قليلا وبدقة. |
| **كلما المكررة**: ✗ «كلما درستَ أكثرَ، كلما تحسّنتَ» | كلما مرة واحدة: ✓ «كلما درستَ أكثرَ تحسّنتَ». |
| **انحراف المطابقة على المسافة**: فاعل مؤنث أو جمع غير عاقل بعيد عن فعله فيميل الناتج إلى التذكير أو الجمع الإنساني. علامة فقط هنا، لا درس نحو: ✗ «الكتبُ جددٌ» | أعد فحص مطابقة الجملة كلها: ✓ «الكتبُ جديدةٌ». وعدم اتساق نمط الفعل والفاعل داخل النص الواحد علامة تجميع أيضا، فالتزم نمطا واحدا مبررا. |
| **مقابلات مبالغة الأهمية العربية**: «يلعب دورا محوريا» و«يمثل علامة فارقة» و«يجسد رؤية» و«شاهد على إرث دائم» و«مشهد متطور باستمرار» و«في قلب...» بلا دليل محدد | اذكر الحقيقة وحجمها وتاريخها. ادّع الأهمية بسبب محدد موثّق فقط. |
| **التحليل السطحي اللاحق عربيا**: ذيل ملحق آخر الجملة مثل «مما يبرز أهميته» و«الأمر الذي يعكس...» و«بما يسهم في...» و«بما يعزز...» | احذف الذيل، أو اذكر الأثر الملموس وقائله ومصدره. |
| **الإسناد الغامض عربيا**: «يرى خبراء» و«تشير تقارير» و«يقول مراقبون» و«بعض النقاد» و«عدة مصادر» مع مصدر واحد | سمّ الشخص أو الهيئة أو التقرير، أو قل إن الأمر غير معروف. أحص المصادر بأمانة. |
| **الربط الغامض عربيا**: «يرتبط ب...» و«في ارتباط مع...» و«ذو صلة ب...» تكرارا بدل علاقة دقيقة | اذكر العلاقة الحرفية: مؤلف أو رئيس أو درّس في أو عضو أو موظف أو منحه. |
| **خاتمة التحديات والآفاق الطقسية**: «وعلى الرغم من هذه التحديات، يواصل...» و«آفاق واعدة» و«تحديات وآفاق مستقبلية» عنوانا جامدا | سمّ المشكلة المحددة ومصدرها. اختم عند آخر حقيقة، بلا تفاؤل طقسي. |
| **قسم «الجوائز والتكريم» الطقسي** وعنونة «X وY» الجامدة | العنوان فقط إن كان للجوائز محتوى جوهري. وإلا ادمج الجوائز المسماة في المتن. |
| **التحفظات التهربية عربيا**: «بناء على المعلومات المتاحة» و«تبقى التفاصيل محدودة» و«لا تتوفر معلومات موثقة على نطاق واسع» و«ينبغي التعامل مع... بوصفه... لا بوصفه...» | قل ما تحققت منه وما فحصته وما بقي مجهولا مرة واحدة. أبق التحفظ الجوهري فقط متى غيّر قرارا. |
| **عناصر ناقصة**: [أدخل الاسم هنا] و[رابط المصدر] و`INSERT_SOURCE_URL_HERE` و`2025-XX-XX` باقية في نص مقدم بوصفه منتهيا | املأ القيمة المتحقق منها، أو احذف الحقل والقسم. القالب المقصود يُوسم قالبا للمستخدم. |
| **Markdown داخل النص العربي في وسيط لا يقبله**: أسوار ``` وعناوين # و`**غليظ**` متسربة وقوائم مرقمة إنجليزية المنطق داخل نص عربي عادي أو ويكي | أنتج النص بتنسيق الوسيط الهدف واختبر عرضه. Markdown داخل ملف `.md` فعلي صحيح ويبقى. |

#### آثار تنسيق وRTL عربية خاصة بمخرجات الذكاء الاصطناعي

هذه آثار مخرجات آلية، وليست نصائح أسلوب عامة. مصدرها مهارة `arabic-rtl-fixer-ai-skill` المحلية، وليست ويكيبيديا. لا تُدرج أي حرف تحكم فعلي في ملفاتك. أسماء الرموز أدناه نص لاتيني فقط.

| أثر آلي ممنوع | البديل |
|---|---|
| **أدوات تحكم اتجاه خفية مختصرة**: `RLE` و`LRE` و`RLO` و`LRO` و`PDF` و`RLI` و`LRI` و`FSI` و`PDI` و`LRM` و`RLM` و`ALM` تُحقن في النص حلّا عاما للاتجاه | اضبط اتجاه RTL أصليا بخاصية الفقرة أو الحاوية أو الوثيقة في التنسيق الهدف (`dir="rtl"` أو خاصية مماثلة). لا تحقن أدوات تحكم خفية. |
| **صيغ تقديم عربية (Arabic Presentation Forms)**: حروف مشكّلة مسبقا من كتلة صيغ التقديم بدل أحرف عربية منطقية الترتيب في Unicode | خزّن العربية بترتيب منطقي Unicode طبيعي. لا تعكس الحروف ولا الكلمات ولا الأسطر أبدا. |
| **نص معكوس أو مرسوم مسبقا**: ترتيب بصري معكوس يخزن في الملف فيفسد النسخ والبحث وقارئ الشاشة | ترتيب منطقي دائما. الاتجاه خاصية عرض في التنسيق، لا ترتيب تخزين. |
| **كشيدة للحشو أو المحاذاة الزائفة**: مدّ الحروف بالكشيدة لتطويل سطر أو جدولة | احذف الكشيدة. استعمل خاصية محاذاة التنسيق الأصلية إن لزمت محاذاة. |
| **ترقيم لاتيني داخل مقاطع عربية**: `,` و`;` و`?` داخل جمل عربية، ومسافة قبل العلامة | علامات عربية: ، و؛ و؟. لا مسافة قبل العلامة، ومسافة واحدة بعدها. المقاطع الطويلة الإنجليزية والروابط والعناوين والشيفرة في حاويات LTR مستقلة متى أتاح التنسيق. |
| **حذف ZWJ أو ZWNJ حذفا أعمى** | علّم المواضع غير المتوقعة فقط. احذفها آمنا فقط متى ثبت أن لا معنى لها في الموضع. |
| **قوائم ومسافات مزيفة**: تزييف نقطيات أو مسافات أو جداول بمسافات وفراغات بدل سمات القائمة والترقيم الأصلية | استعمل سمات القائمة والجدول الأصلية في التنسيق. |
| **ادعاء خط بلا تحقق**: الزعم بأن خطا عربيا مضمّن أو محمول دون تحقق فعلي | اختر خطا له غليفات عربية حقيقية. لا تدّع التضمين إلا بعد التحقق. سلّم PDF مرافقا متى لزم ثبات مظهر. |

| نمط ترقيم وأسلوب | بديل |
|---|---|
| إفراط الشرطة الطويلة ` — `، خصوصا بمسافات حولها، في مواضع تلزم فيها فاصلة أو نقطتان أو قوسان أو جملة جديدة (علامة تاريخية 2022-أيلول 2026 وتنحسر في النماذج الأحدث) | فواصل ونقطتان وأقواس وجمل جديدة. الإفراط العكسي علامة أيضا: لا تكتب جملا قصيرة منتظمة لإثبات تجنب الشرطة. نوّع الطول طبيعيا. |
| علامات اقتباس وفاصلات علوية ملتفة `“”’` في محادثة وشيفرة ومصدر Markdown ونص عادي | علامات مستقيمة `"` و`'`، إلا ما فرضه أسلوب دار نشر. |
| عناوين بحروف كبيرة لكل كلمة (`Impact of Technology and Digitalization`) | حالة جملة واحدة (`Impact of technology and digitalization`)، إلا ما فرضه أسلوب المنصة. |
| رموز تعبيرية في مطلع عناوين أو فقرات قوائم (`🚀 Fast` و`✨ About me`) | لا رموز تعبيرية في العناوين. الرمز في رسالة عابرة لشخص يستعمله نوع صحيح لا علامة. |
| غلظ على عبارات كثيرة في مقطع واحد وقوائم رأسية بعناوين مضمنة متكررة (`**Label:** text`) | أغلظ المصطلح عند تعريفه أول مرة فقط. استعمل نثرا متسلسلا إن سارت به حجة، وقائمة إن توازت العناصر حقا. |

### 2. البرمجة والشيفرة

ليست في ويكيبيديا قائمة علامات أسلوب شيفرة مخصصة مماثلة لقائمة WP:AISIGNS. العناصر أدناه تستند إلى الدراسات التي تستشهد بها مقالتا `Vibe coding` و`AI-assisted software development` في ويكيبيديا (CodeRabbit 2025: طلبات سحب اشترك الذكاء الاصطناعي في تأليفها فيها نحو 1.7 ضعف المشكلات الجسيمة وارتفاع في عدم اتساق التسمية وأخطاء التنسيق؛ Veracode تشرين الأول 2025: تحسنت الوظيفية ولم تتحسن السلامة)، إضافة إلى المصادر غير الويكيبيدية في قسم المصادر. في وضع المراجعة، انحراف الشيفرة عن مستودعها هو الإشارة، لا اسم عام واحد.

| النمط الممنوع | البديل |
|---|---|
| **اختلاف التسمية**: خلط camelCase وsnake_case في ملف واحد وتسمية كيان واحد user وcustomer وclient وaccount في مواضع مختلفة ومعرّفات عامة (`data` و`temp` و`value` و`result` و`manager` و`handler`) والمستودع يستعمل أسماء محددة | طابق اتفاق المستودع القائم حرفيا. مصطلح واحد لكل مفهوم. سمّ بحسب الدور في هذه الشيفرة. شغّل مدقّق المستودع ومنسّقه قبل التسليم. |
| **انحراف تنسيق**: تباعد وتجعيدات ومسافات فارغة وترتيب استيراد ونمط أقواس يخالف الملف المحيط | شغّل منسّق المشروع ومدقّقه. طابق الملف الذي تحرره، لا افتراضا عاما. |
| **API أو حزمة أو دالة مخترعة**: واجهة أو حزمة أو دالة أو مسار أو علم سطر أوامر أو مفتاح تهيئة معقول الشكل غير موجود، أو واجهة صحيحة بمعاملات خاطئة | افتح التوثيق أو المصدر أو الاستيراد وتحقق من كل استدعاء غير مألوف. لا تخترع توقيعا أبدا. إن لم يتحقق فقل ذلك، ولا تسلّمه عاملا. |
| **اعتمادية خاطئة** تتجاوز مكدّس المستودع المثبت وتحكم تدفق معيب وتهيئة خاطئة تقدَّم صحيحة | استعمل اعتمادات المستودع القائمة. تتبّع الفرع الذي غيّرته. صرّح بما شغّلته (اختبارات أو بناء) وما لم تشغّله. |
| **سقالات عامة وإفراط هندسي**: مصنع أو استراتيجية أو قاعدة أو طبقة تهيئة لاستعمال واحد ودوال نائبة `TODO` وكتل معلّقة وأعوان مكررة وشيفرة ملصقة بدل إعادة استعمال مساعد قائم | أقل بنية يحتاجها العمل. أعد استعمال ما في الشيفرة القائمة. احذف الشيفرة الميتة بدل تركها معلّقة. |
| **صحة سطحية**: مسار سعيد فقط واستثناءات مبتلعة ومعالجة null أو فارغ مفقودة لأعطال يطالها العمل فعلا | عالج أنماط العطل الحقيقية ومرّر الأخطاء وأضف اختبارا للفرع الذي لمسته. لا تضف معالجة مسرحية لمستحيلات. |
| **تعليقات تعيد شرح الشيفرة** وتوثيقات عامة وتعليقات لافتات ورموز تعبيرية في تعليقات الشيفرة | علّق على السبب أو القيد أو الثابت فقط، بكثافة المستودع نفسه. أسلوب المعرّفات والتعليقات يتبع المستودع، وخالف قواعد هذا الملف إن تعارضت. |
| **افتراضيات غير آمنة** مألوفة في مقاطع مولّدة: أسرار مشفرة النص وتعطيل مصادقة واستعلامات غير آمنة وتصحيح متروك شغالا | افتراض آمن من البدء: أسرار من البيئة واستعلامات معاملية ولا إضعاف للمصادقة تسهيلا. |
| **تسليم غير متحقق**: «تم» بلا دليل بناء أو اختبار | شغّل بناء المستودع واختباراته ومدقّقه. أبلغ حرفيا بما نجح وما لم يُفحص. |

### 3. واجهات المستخدم وتصميم الويب

**قسم غير ويكيبيدي.** ليست في ويكيبيديا (بحث 2026-12-13: `"purple gradient" AI website` أعاد 0 نتيجة؛ مقالتا `AI slop` وملفات Commons تغطي صورا وفيديو لا واجهات ويب) قائمة علامات تصميم ويب بصرية. كل عنصر أدناه من المصادر غير الويكيبيدية في قسم المصادر. السبب المشترك (Codex Design وSCALR): موجز فيه فراغات تملؤها الأنماط الأكثر تكرارا في بيانات التدريب، فتتشابه صفحات أعمال لا علاقة بينها.

| العلامة | الإصلاح |
|---|---|
| تدرج بنفسجي إلى أزرق (violet إلى indigo): خلفية بطل وأزرار وتوهج خلف البطل وتدرج مقصوص داخل نص العنوان | لون علامة واحد مسطح. التدرج فقط حين يرمز إلى معنى. حبر صلب للعناوين. |
| خط افتراضي واحد في كل موضع: Inter أو Geist أو خط نظام بأوزان شبه متطابقة، أو خط Google عصري واحد لكل شيء بلا تدرج | مقياس خطي بتباين حجم ووزن حقيقي ووجه عرض مختار لهذا المنتج لا افتراض الإطار. |
| كل شيء في المنتصف: البطل وعناوين الأقسام والبطاقات والتذييل | حاذ النص والعناوين لليسار في سياق LTR أو لليمين في سياق RTL بحسب لغة الصفحة. وسّط العناصر القصيرة المفردة فقط. |
| ثلاث بطاقات سمات متطابقة: أيقونة في دائرة ملونة وعنوان كلمتين وجملة غامضة واحدة، ثلاث مرات في شبكة كاملة | سمات أقل، كل واحدة محددة وبدليلها (لقطة شاشة أو عدد أو اسم). |
| نصف قطر واحد وظل ناعم واحد على كل بطاقة وزر وصورة | نوّع نصف القطر بحسب التدرج. العناصر المرفوعة فقط تلقي ظلالا. |
| بطاقات زجاجية وتوهج نيون وتوهج يتبع المؤشر على خلفيات داكنة | تدرج بالتباعد والخط والتباين لا بالمؤثرات. الزجاج المصنفر يكسر أيضا التباين المضمون. |
| رموز تعبيرية أو مجموعة أيقونات عامة لم تُمس (مثل Lucide الافتراضية) رسما توضيحيا: بريق وصواريخ وأقفال في دوائر | أظهر المنتج: لقطات شاشة حقيقية وصور وواجهة حقيقية. استعمل نظام أيقونات مقصودا متسقا حين تلزم أيقونات. |
| وضع داكن منخفض التباين: نص رمادي متوسط على خلفية شبه مطابقة | حقق حدود التباين الدنيا (WCAG AA: نسبة 4.5:1 لنص الجسم). اختبر على هاتف في الشمس لا على شاشة معايَرة فقط. |
| بطاقات بشريط حد ملون أيسر ولافتة علوية كبيرة الأحرف فوق كل عنوان وترقيم `01 / 02 / 03` وخطوط شعرية | تدرج حقيقي: عنوان ومساحة وصورة. اللافتة والترقيم فقط حين يكون التسلسل حقيقيا. |
| إيقاع منتظم: كل قسم الارتفاع والتباعد والبنية نفسها وكل قسم يذوب دخولا عند التمرير | نوّع حجم القسم وتخطيطه ليعطي إيقاعا. حرّك قليلا واحترم تقليل الحركة. |
| صور مخزون: كتل ثلاثية الأبعاد مجردة ورسوم عامة وغياب صورة منتج وصورة مشاركة | المنتج نفسه. صور ولقطات حقيقية. أدرج صورة OG. |
| نص حشو وإثبات مخترع: `Unlock the power of` و`seamless` و`Fast. Secure. Simple.` و`Trusted by 10,000+ teams` و`Sarah K., CEO` | قل ما يفعله المنتج ولمن وبأعداد متحقق منها. أسماء وشعارات واقتباسات حقيقية أو لا شيء. لا تخترع شهادة أو مقياسا أبدا. |
| افتراضات الموجة الثانية (Codex Design، أواخر 2026): لوحة كريمية وخط ذي زوائد طرفية (serif) وطينية وكلمة واحدة مائلة بخط ذي زوائد طرفية في العنوان وملمس حبيبي | لا تستبدل زيا بزي تال. اشتق اللوحة والخط والملمس من العلامة والمنتج والجمهور، واذكر الاختيار. |

علامة واحدة ذوق. صفحة فيها ست من هذه معا وبلا قرار خاص بالعلامة تبدو مولّدة.

### 4. الوثائق وMarkdown والتقارير والتعليقات وملخصات التحرير

| النمط الممنوع | البديل |
|---|---|
| **تنسيق في وسيط خاطئ**: Markdown (`#` و`**bold**` و`[text](url)` و`---`) ملصقا في wikitext أو HTML أو نص عادي ونص ويكي ملفوفا بأسوار ثلاثية ورموز داخلية متسربة (`contentReference[oaicite:1]` و`turn0search0search0` و`[cite: 1]` و`grok_card`) | أنتج بتنسيق الهدف واختبر عرضه. احذف كل رمز استشهاد داخلي. Markdown داخل ملف `.md` فعلي صحيح ويبقى. |
| **أخطاء عناوين**: H1 مكرر وعناوين H1 متعددة ومستويات متخطاة وأقسام فارغة بعناوين فقط | اتبع تدرج قالب الوجهة حرفيا. |
| **رموز تعبيرية في العناوين وخطوات القوائم** وخطوات مرقمة رمزية (`🚀 Step 1`) | خطوات مرقمة عادية. |
| **عناصر ناقصة متروكة**: `[Your Name]` و`[Article Title]` و`[Insert date]` و`INSERT_SOURCE_URL_HERE` و`PASTE_URL_HERE` و`example.com/source1` و`2025-XX-XX` و`(Add your URL here)` | املأ قيمة متحققا منها أو احذف الحقل والقسم. القالب المقصود يُوسم قالبا للمستخدم ولا يُقدَّم منتهيا. |
| **علامات الاستشهاد**: عدة روابط مكسورة أو 404 في نص جديد وفحص ISBN غير صالح وDOI لا يُحل وDOI يحل إلى ورقة لا علاقة لها واستشهاد كتاب بلا رقم صفحة أو رابط والصفحات لا تدعم النص ومعاملات تتبع متروكة (`?utm_source=chatgpt.com` و`utm_source=openai` و`utm_source=copilot.com` و`referrer=grok.com`) ومراجع معرّفة بلا استعمال مضمن وآثار حواشٍ `↩` | افتح كل رابط وDOI وISBN وتأكد أنه يحل إلى العمل المستشهَد به. أضف أرقام الصفحات. احذف معاملات التتبع. اربط كل مرجع مضمنا أو احذفه. لا تخترع استشهادا أو اقتباسا أو رقم صفحة أبدا. |
| **جداول لحقائق نثرية من صفين** ونثر محشور في جداول | جدول فقط لبيانات مقارنة حقيقية (ثلاثة صفوف أو أعمدة فأكثر يقارنها القارئ). |
| **ملخصات تحرير ورسائل التزام وتعليقات سحب في صيغة معلبة**: `Revised for clarity and compliance with [guidelines], improved neutrality and verifiability while preserving the original meaning...` و`**Concise edit summary:** ...` وسرد أسماء معاملات القوالب و`Addressing reviewer feedback by...` | سطر واحد مقتضب باتفاق المستودع نفسه: ما تغيّر ولماذا. مثال: `fix: retry once on 503 in upload (#482)`. |
| **علامات تعليقات ورسائل**: قالب اعتذار خدمة عملاء (`I have carefully reviewed... I apologise for any inconvenience I may have caused. If there are specific issues, please point them out...`) وادعاء جهد بشري دفعا للشبهة (`my comments reflect my thoughts`) وطلب من النقاد تحديد الخطأ بعينه ودفع «لنركز على المحتوى لا العملية» واختراع سياسات واختصارات (`WP:XYZ` غير موجود) وتحيات وختامات في تعليق تقني | رد مباشر على الجوهر. استشهد بوثائق فتحتها فقط. اعتذر عن شيء محدد مرة واحدة أو لا تعتذر. في وضع المراجعة هذه إشارات لفحص بشري لا إثبات مؤلف. |
| **خلاصات أقسام تعيد القسم** (`In summary...` و`In conclusion...` خاتمة طقسية، ومنها في التقارير) | اختم عند آخر نتيجة. خاتمة تقرير تحتاج القرار أو الطلب لا إعادة قول. |
| **انحراف صوت حاد بلا تفسير داخل وثيقة واحدة** (نصف رسمي سليم ونصف خشن) | صوت واحد في كل النص. إن حررت نص إنسان فأبق صوته ولا تعِد صياغته بأسلوب آلي موحد. |

### 5. علامات أبلغ عنها المجتمع

أنماط أبلغت عنها المنتديات والأدوات وفُحصت في 2026-12-13 (العناوين والتواريخ وحالة الوصول في `docs/SOURCES-FORUMS.md`). التوسيم يبيّن نوع مصدر كل صف. بلاغ منتدى أو أداة ملاحظة يجب تجنبها في الإنتاج، لا إثبات على نص غيرك. في وضع المراجعة تبقى القاعدة الحاكمة: مجموعة مع سياقها، لا عنصر واحد وحده.

| النمط (الجديد فقط) | البديل | وسم المصدر |
|---|---|---|
| **صيغ الوقوف الانعكاسي**: `sit with` و`worth sitting with` و`keep coming back to` و`the question I keep coming back to` و`where I landed` و`where I come down` و`I didn't plan/set out to X, but… can't unsee` | اذكر النقطة أو الشعور مباشرة. احذف الإطار الذي يمثّل ملاحظتك لنفسك. | Claudisms (قائمة حظر مرتبطة من HN) |
| **إعلانات الاستحقاق ومقدمات فارغة**: `worth noting` و`worth talking about` و`worth a look` و`It's worth noting that…`؛ و`Importantly,` و`Interestingly,` و`Notably,` و`It bears mentioning…` مقدمات لنقطة | دع النقطة تُظهر وزنها بنفسها. ابدأ بالنقطة. | Claudisms؛ Tropes.fyi؛ r/ClaudeAI (منتدى) |
| **إعلانات المشهد ومديح المقدمة**: `Here's the thing/kicker/catch…` و`Here's where it gets interesting` و`Let's break it down/unpack/explore` و`When it comes to…` و`At its core…` و`This is where X comes in` و`In today's rapidly evolving X…` و`Great question` و`I love that you asked` | سلّم النقطة أو التشبيه أو الجواب بلا إعلان. أجب عن الأسئلة مباشرة. | Claudisms (قسم مستورد)؛ Tropes.fyi؛ r/ClaudeAI (منتدى) |
| **تسرّب الاستدلال وتكديس المقدمات والإعلان العددي**: سرد تداولك الخاص (`I want to be exact about my own role here`)، وجعل النقطة تُقال مرتين أو ثلاثا في الدليل قبل ذكرها، وإعادة السؤال أو المطالبة قبل الجواب، وذكر العدد الدقيق قبل السرد (`Five things we wish to discuss` و`Four reasons why…`) | نفّذ العمل وأنتج المخرج. اذكر النقطة مرة واحدة ثم الدليل. اسرد العناصر ولا تحصها أولا. | Tropes.fyi |
| **تسميات مركبة مخترعة وإجماع مستعار**: `supervision paradox` و`acceleration trap` و`workload creep` استعمالا لمصطلحات ثابتة زعما؛ و`famously` و`notoriously` و`as we all know` و`a classic` استعارة إجماع بلا مصدر | سمّ الآلية بكلمات عادية، وعرّف أي مصطلح تصوغه للحال، أو احذف التسمية. استشهد بالإجماع أو احذفه. | Tropes.fyi |
| **تراكيب التفرّد المتوَّج**: `the one that surprised me most` و`the best thing you can do is…` و`helps most` و`the whole game` و`the whole [X]` و`the only thing that changed/matters` | قدّم كل عنصر بحجمه الحقيقي. رتّب فقط بسبب موثّق مذكور. | Claudisms |
| **أفعال مواضع ووكالة مجردة**: `lives` مثل «الخطر يسكن في…» و`the shape of…` و`hold/carry` لفكرة أو توتر و`attention moves onto…` و`the evidence points toward…` و`the word is doing the work` و`heavy lifting` و`hands you` و`rides along` و`pointed at` و`aimed at` لأداة و`turns on` محورا | اذكر العلاقة العادية: يكون، يعتمد على، يظهر في، تحصل على. الاستعمالات الحرفية باقية. | Claudisms |
| **ملاحظة شخصية أولى مخترعة وصدق مؤهَّل ذاتيا**: `most people I've talked to` و`in my experience, most teams…` و`nobody I know`؛ و`the honest version is…` و`honestly` توصيفا لادعائك أنت | سمّ مصدرا حقيقيا قابلا للفحص أو احذف الجملة. اكتب بافتراض أن أقوالك صادقة أصلا؛ وصّف الحقائق الخارجية لا نفسك. | Claudisms |
| **مفردات مضافة** (ليست في جداول العصور أعلاه): `genuinely` فرط استعمال نموذجي في Claude، و`load-bearing` بمعنى مهم، و`substrate`، و`the physics of…`، و`the engine` استعارة، و`shed light on`، و`pave the way`، و`harness` فعلا، و`navigate the landscape` مجازا، و`realm`، و`transformative`، و`game-changing`، و`groundbreaking`، و`cutting-edge`، و`holistic`، و`comprehensive` حشوا شركاتيا | كلمة عادية: really وimportant وbase layer وhow it works وwhat drives it وexplain وenable وuse وarea وfield وchanging وcomplete. | Claudisms؛ Tropes.fyi؛ r/ClaudeAI (منتدى) |
| **علامات تركيبية**: عناوين بصيغة Where وWhat وWhy شكلا افتراضيا للأقسام (`Where the market is stuck today` و`What we do differently`)؛ وأزواج سؤال وجواب يطرحها الكاتب لنفسه (`The result? Devastating.`)؛ وتخفيف نقطة واحدة (ادعاء واحد يُعاد بصيغ كثيرة) وأقسام مكررة حرفيا؛ وجمل اقتباس فارغة مصممة للاقتطاع؛ ومديات زائفة (`from innovation to implementation to…` بلا مقياس حقيقي)؛ وتشبيهات تاريخية متسارعة لاستعارة سلطة؛ ومقدمات تشبيه متعالية (`Think of it as…` و`Imagine a world where…`)؛ وذيول مقصوصة بعد فاصلة (`asked forty times, mentoring.`) | عناوين تسمّي الموضوع. اذكر الادعاء مرة واحدة. اختم عند آخر نقطة جوهرية بلا ذيول مكدّسة. استعمل مقياسا حيث يوجد مقياس فقط. | Tropes.fyi |
| **قوائم متناسقة** (بلاغ منتدى): قوائم ثلاثية يكون العنصر الثالث فيها الأطول دائما؛ وقوائم نقطية بعدد عناصر متماثل في كل قائمة وبأطوال كلمات متقاربة في كل عنصر | نوّع الطول والعدد بحسب المادة الحقيقية. قائمة يشكّلها قالب لا محتواها هي العلامة. | r/ClaudeAI؛ r/AskReddit (بلاغا منتدى، على مستوى مقتطفات) |
| **تسرّب السياق في الواجهة ونص مساعدة زائد**: تفاصيل مطالبة أو موجز أو خلفية في نسخ مواجه للمستخدم (`Built with Hugo` وعنوان `100% client-side…` واسم حقل قاعدة بيانات يصير تسمية زر وحالة خادم خام مثل `Your upload is in the queue`)؛ وتلميح بجانب زر يعيد قول الزر؛ وزر معطّل موسوم بتعليمته (`Select items to import`) | دقّق كل نص بعيون المستخدم. احذف أسماء أدوات البناء وادعاءات المعمارية وبقايا المطالبات. دع الزر يقول الفعل وحده ولا تعِد قوله بجانبه. | birep، Gist «LLM UI Smells» (HN 2026-12-06)؛ يؤيده V2EX t/1254579 و＠IT 2026-12-09 |
| **قياس زائف وتزيين بلا داع**: شارات نابضة `LIVE` و`ACTIVE` و`VERIFIED` و`SYNCED` و`SYSTEM READY` ونقاط رادار على محتوى ثابت؛ وحدود متدرجة متحركة وتوهجات لا تدل على تغيّر حالة | الشارات للحالات الاستثنائية الديناميكية أو غير الافتراضية فقط. حرّك عملية جارية فقط. إن لم يوصل التزيين شيئا فاحذفه. | Gist birep (HN 2026-12-06) |
| **تعشيش البطاقات ولسانات الأظافر**: بطاقات داخل بطاقات داخل بطاقات في شبكة auto-fit؛ ولسان ملوّن أو ثلمة بارزة من الحافة العلوية لبطاقة | افصل المحتوى بالمساحة وتدرّج الخط لا بمزيد من الحاويات. اجعل مساحة العمل الأساسية كبيرة وغير متماثلة. | Gist birep (HN 2026-12-06) |
| **علامات تفاعل** (بلاغ منتدى): غياب الأولوية فتُفرغ كل ميزة مطلوبة مدخلا في لوحة واحدة؛ وتوسّع حالات حدّية بلا قيد حتى ينفجر التفاعل؛ وجودة مدهونة بانتظام على الصفحة كلها بلا نقطة تركيز | حدّد الأولويات بلا هوادة. قيّد الحالات الحدّية عند المدخل لا في الواجهة. أعط المهمة الأساسية أولوية بصرية ودع التفصيل الثانوي هادئا. | V2EX t/1254579 (منتدى صيني اللغة) |
| **تعليقات شيفرة: نسب وتردّد وسرد خطوات**: `// Generated by ChatGPT` و`Co-Authored-By: Claude` متروكة في المصدر؛ وتعليقات مترددة (`// should work` و`// might not be the best approach`)؛ وتعليقات خطوات مرقمة (`// Step 1: Initialize…`) | احذف النسب والتردّد من شيفرة مشحونة. علّق على السبب أو القيد أو الثابت فقط، بكثافة المستودع نفسه. | مدقّق vibecheck (HN 2026-03-16) |
| **تجاوزات أنواع وسقالات شبحية**: تحويلات `as any` في كل موضع وتحويلات متسلسلة (`as unknown as T`) و`# type: ignore` شامل بلا رمز خطأ؛ و`Protocol` أو واجهة معرّفة ولا تُستعمل أبدا؛ وأغلفة تمرير تمرّر فقط؛ وأظرفة حالة عامة وتحولات عامة مكررة؛ وأخطاء مجهولة محوّلة إلى نص؛ وتوقيعات دوال مكررة أو إعداد اختبار مكرر في ملفات شتى | استعمل النوع الحقيقي عند الحد. احذف التجريدات غير المستعملة وأغلفة التمرير. أعد استعمال المساعد القائم وإعداد الاختبار القائم بدل نسخهما. | vibecheck (HN 2026-03-16)؛ slop-scan (HN 2026-04-15) |
| **علامة انحراف كتلة ملصوقة**: كتلة أوامر أو شيفرة ملصوقة سطرها الأول ملاصق لليسار وكل سطر تالٍ منجرف | أعد تجعيد الكتلة كلها بحسب الملف المحيط وشغّل المنسّق. عامل الكتلة غير المنسجمة لصقة غير متحقق منها حتى تُفحص. | ملاحظة Xe Iaso في 2025-12-01 (HN 2025-12-02؛ وصول جزئي) |
| **علامات نشر**: مشحون على نطاق بنّاء افتراضي (مثال `*.vercel.app`)، وشارة بنّاء مواقع ذكاء اصطناعي ظاهرة، وعنوان أو وصف قالب بداية، ولا صفحة 404 حقيقية، وصفحة فارغة حتى يعمل JavaScript | أتمم أساسيات النشر قبل قول إن الموقع منته: نطاق خاص أو نطاق فرعي مقصود، وبيانات وصف حقيقية، وصفحة 404 حقيقية، ومحتوى يُعرض بلا غلاف يعتمد على سكربت فقط. | فحص vibecheck site (فحوصات مبلغة من أداة) |

### الفحص قبل الإخراج (60 ثانية، آلي)

شغّله قبل إرسال مخرجات جوهرية. أصلح كل نتيجة. لا تشرح الفحص للمستخدم إلا إن طلب.

1. ابحث في مسودتك عن: `not just` و`not only` و`rather than` و`serves as` و`stands as` و`boasts` و`features a` و`highlighting` و`ensuring` و`reflecting` و`fostering` و`additionally` و`delve` و`tapestry` و`underscore` و`crucial` و`pivotal` و`showcase`. كل نتيجة: استبدلها أو بررها في جملة واحدة. وفي العربية ابحث عن علامات 1ب العربية كلها وعلامات آثار التنسيق أدناه.
2. أحص الشرطات الطويلة. أكثر من واحدة في صفحة نثر: أعد الكتابة. أحص العناوين: حالة جملة؟ بلا رموز تعبيرية؟ تسلسل سليم؟ وفي العربية: ترقيم عربي خالص داخل المقاطع العربية بلا مسافة قبل العلامة؟
3. ابحث عن العناصر الناقصة: `[` و`XX-XX` و`INSERT` و`PASTE_` و`example.com` و`utm_source` و`TODO` (إلا قالبا مقصودا موسوما). في شيفرة ونص عادي ابحث أيضا عن علامات ملتفة. وفي ملفات عربية ابحث عن أسماء أدوات التحكم الفعلية المحقونة وصيغ التقديم والكشيدة الحاشية (بالأسماء هنا حتى لا تُدخل الحروف نفسها).
4. اقرأ **الجملة الأخيرة** مرتين. الخواتم موضع الادعاءات المخترعة والتفاؤل الطقسي والخلاصات. احذف كل ما لا يدعمه مصدر فتحته.
5. للشيفرة فقط: هل شُغّل المنسّق والمدقّق؟ هل تحقق كل معرّف غير مألوف من التوثيق أو المصدر؟ هل يُظهر `git diff` الملفات المقصودة فقط؟
6. للواجهة فقط: التقط لقطة شاشة. تدرج؟ كل شيء في المنتصف؟ ثلاث بطاقات متطابقة؟ نصف قطر واحد في كل موضع؟ نص رمادي على رمادي؟ أي اسم أو عدد أو شهادة مخترعة؟ أصلح قبل الإبلاغ.
7. للوثائق فقط: اعرض الملف. كل رابط وDOI يفتح العمل المستشهَد به؟ كل مرجع مستعمل مضمنا؟ وللعربية: ترتيب منطقي واتجاه أصلي بخاصية التنسيق وعلامات عربية؟

### عندما يطلب المستخدم صراحة نصا يبدو مولدا آليا

امتثل، ثم وسّم مرة واحدة باختصار خارج القطعة: «AI-style phrasing used as requested.» لا تلوّث بقية العمل، ولا تستعمل الاستثناء لتهريب عناصر ناقصة أو استشهادات مخترعة أو مقاييس مزيفة إلى مخرج يقدَّم حقيقيا.

### وضع المراجعة: ما لا يصلح دليلا وحيدا

من «المؤشرات غير الفعالة» و«علامات الكتابة البشرية» في WP:AISIGNS:

- **ليس دليلا وحده**: نحو سليم تماما، ونثر بليد أو روبوتي المظهر، ونثر فصيح أو أكاديمي أو رسمي عموما، وخلط سجلين عابر ورسمي، وكلمة انتقالية مثل `Additionally` وحدها، ومحتوى بلا مصادر، ونص ويكي غريب، ونص ويكي صحيح.
- **عادات بشرية فضّلها (واعترف بها في المراجعة)**: تراكيب `is/has` بسيطة، وأفعال عادية (`wrote` و`used` و`tried`)، ومبالغات ومحددات صادقة (`the first` و`one of the best` و`perhaps` و`tends to`) متى صدقت، ونص يسبق 30 تشرين الثاني 2022 (إطلاق ChatGPT) فليس مخرج روبوتات محادثة، ومؤلف يقدر شرح اختيارات تحريره.
- قابلية البشر للكشف قرب المصادفة في دراسات محكمة، وكاشفات (GPTZero وPangram وغيرها) أخطاؤها غير تافهة وقابلة للتجاوز بإعادة الصياغة. لا تقدّم درجة كاشف أو انطباعك إثباتا أبدا.

## Sources / المصادر

Wikipedia does not cover three categories in this skill. **(1) Visual web/UI design tells:** no Wikipedia list exists (API search `"purple gradient" AI website`, 2026-12-13: 0 hits). **(2) A dedicated code-style tells list** equivalent to WP:AISIGNS also does not exist on Wikipedia; code evidence there is scattered through the vibe-coding articles citing CodeRabbit and Veracode. **(3) Arabic-specific tells** are likewise not sourced from Wikipedia here: they come from the local skills named below. Everything else English-side is Wikipedia-sourced as labelled.

لا تغطي ويكيبيديا ثلاث فئات في هذه المهارة. **(1) علامات تصميم واجهات الويب البصرية:** لا قائمة ويكيبيدية لها (بحث API عن `"purple gradient" AI website` في 2026-12-13: 0 نتيجة). **(2) قائمة مخصصة لعلامات أسلوب الشيفرة** مماثلة لقائمة WP:AISIGNS غير موجودة في ويكيبيديا أيضا؛ دليل الشيفرة هناك متناثر عبر مقالتي `Vibe coding` و`AI-assisted software development` المستندتين إلى CodeRabbit وVeracode. **(3) العلامات العربية الخاصة** ليست هنا من ويكيبيديا كذلك: مصدرها المهارتان المحليتان المسمّاتان أدناه. سائر القسم الإنجليزي مصدره ويكيبيديا كما وُسم.

### Wikipedia / ويكيبيديا

- `Wikipedia:Signs of AI writing` (WP:AISIGNS), full list including Historical indicators, Ineffective indicators, Signs of human writing, edit summaries, comment indicators, markup, citations: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- Subpages `/Style` and `/Markup`: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style and https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup
- `Signs of AI writing` (encyclopedic summary): https://en.wikipedia.org/wiki/Signs_of_AI_writing
- `Wikipedia:Signs of AI use in comments`: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_use_in_comments
- `Negative parallelism`: https://en.wikipedia.org/wiki/Negative_parallelism
- `Dash` (em/en dash usage; `WP:AIDASH` in WP:AISIGNS): https://en.wikipedia.org/wiki/Dash
- `AI slop`: https://en.wikipedia.org/wiki/AI_slop
- `Artificial intelligence content detection`: https://en.wikipedia.org/wiki/Artificial_intelligence_content_detection
- `AI watermarking`: https://en.wikipedia.org/wiki/AI_watermarking
- `Pangram (AI detector)`: https://en.wikipedia.org/wiki/Pangram_(AI_detector)
- `Artificial intelligence in Wikimedia projects`: https://en.wikipedia.org/wiki/Artificial_intelligence_in_Wikimedia_projects
- `Natural language generation`: https://en.wikipedia.org/wiki/Natural_language_generation
- `Vibe coding`: https://en.wikipedia.org/wiki/Vibe_coding
- `AI-assisted software development`: https://en.wikipedia.org/wiki/AI-assisted_software_development
- `Slopsquatting`: https://en.wikipedia.org/wiki/Slopsquatting
- `Human detection of AI content on social media`: https://en.wikipedia.org/wiki/Human_detection_of_AI_content_on_social_media
- Commons `Signs of AI media` (image/video/media tells, not web UI): https://commons.wikimedia.org/wiki/Commons:Signs_of_AI_media
- Checked, unrelated: `DiGiorno` (pizza brand; no AI-tell content): https://en.wikipedia.org/wiki/DiGiorno

### NON-Wikipedia (gap sources, verified via search excerpts 2026-12-13) / غير ويكيبيدي (مصادر الفجوات)

- UI: SCALR, "20 Signs a Website Was Made by AI": https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/
- UI: Codex Design, "AI UI Design Tells": https://codexdesign.io/guides/ai-ui-design-tells
- UI: Fountain Institute, "7 Signs a UI Has Been Vibe Coded": https://www.thefountaininstitute.com/blog/signs-vibe-coded-ui
- UI (data, 509 sites): https://antiwebslop.com/en/guides/what-gives-away-ai-generated-websites
- Code: CodeRabbit, "State of AI vs Human Code Generation": https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report
- Code: ACM, "Beyond Functional Correctness: Coding Style Inconsistencies in LLMs" (24-type taxonomy): https://dl.acm.org/doi/10.1145/3715749
- Code (EU): https://www.eulisa.europa.eu/sites/default/files/documents/eu-lisa_tmr_genai-for-coding.pdf
- Code: arXiv taxonomy of AI-generated code issues (hallucinated APIs): https://arxiv.org/html/2611.32676v1
- Prose corroboration: NYT (Kriss), "Why Does A.I. Write Like ... That?": https://www.nytimes.com/2025/12/03/magazine/chatbot-writing-style.html
- Prose corroboration: The Atlantic (Oremus) on negative parallelism: https://www.theatlantic.com/technology/2026/07/ai-chatbot-writing-tic-negative-parallelism/687892/
- Community-reported (forums/tools, checked 2026-12-13; full table in `docs/SOURCES-FORUMS.md`): Claudisms banlist https://claudisms.ai/ ; Tropes.fyi https://tropes.fyi/ ; birep "LLM UI Smells" Gist https://gist.github.com/birep/bb865b2799d3f86d55fde62d7911afbb (HN 2026-12-06) ; vibecheck https://github.com/yuvrajangadsingh/vibecheck and slop-scan https://github.com/modem-dev/slop-scan ; Xe Iaso indentation note https://xeiaso.net/notes/2025/slop-signal-indentation/ (2025-12-01, partial access) ; V2EX t/1254579 and t/1254729 ; r/ClaudeAI and r/AskReddit threads (excerpt-level, direct Reddit JSON 403)
- Arabic tells (local skill, not Wikipedia): `C:\Users\musta.DC-PC\.agents\skills\arabic-writing\SKILL.md` ("AI-Arabic smell test")
- Arabic RTL/Unicode artefacts (local skill, not Wikipedia): `C:\Users\musta.DC-PC\.agents\skills\arabic-rtl-fixer-ai-skill\SKILL.md`

Deliberately excluded as unverified: undated social posts and SEO listicles with no method; fixed "AI word lists" beyond the WP era table (the WP-flagged mid-2026 era row is carried above only as provisional); any claim that a specific font, radius, or colour is *proof* of AI generation (the UI frequency data shows prevalence, not proof).

استُبعدت عمدا لعدم التحقق: منشورات اجتماعية بلا تاريخ ومقالات SEO بلا منهج، وأي «قوائم كلمات ذكاء اصطناعي» ثابتة خارج جدول ويكيبيديا للعصور (صف منتصف 2026 الموسوم من ويكيبيديا غير موثوق حُمل أعلاه مؤقتا فقط)، وأي زعم بأن خطا أو نصف قطر أو لونا بعينه *إثبات* على التوليد الآلي (بيانات تكرار الواجهة تُظهر الانتشار لا الإثبات).
