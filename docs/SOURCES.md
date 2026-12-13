# Sources / المصادر

Compiled and checked 2026-12-13. Labels are explicit: a source is either Wikipedia, a non-Wikipedia source, or a local skill. Wikipedia has no list for visual web/UI tells, no dedicated code-style tells list, and no Arabic-specific tells; those three gaps are marked below.

جُمعت وفُحصت في 2026-12-13. كل مصدر موسوم: ويكيبيدي، أو غير ويكيبيدي، أو مهارة محلية. لا توجد في ويكيبيديا قائمة بعلامات تصميم الويب البصرية، ولا قائمة مخصصة بعلامات الشيفرة، ولا علامات عربية خاصة؛ الفجوات الثلاث موسومة أدناه.

## Wikipedia / ويكيبيديا

| Article | Used for |
|---|---|
| [Wikipedia:Signs of AI writing (WP:AISIGNS)](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) | Master inventory: content, language, style, user-directed text, markup, citations, comments, edit summaries, Signs of human writing, Ineffective indicators, Historical indicators |
| [WP:AISIGNS/Style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style) | Title case, boldface, inline-header lists, heading errors, emoji, curly quotes |
| [WP:AISIGNS/Markup](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup) | Markdown leakage, internal citation tokens, broken wikitext |
| [Signs of AI writing](https://en.wikipedia.org/wiki/Signs_of_AI_writing) | Encyclopedic summary: significance puffery, rule of three, negative parallelism, em dash as a fading tell |
| [Wikipedia:Signs of AI use in comments](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_use_in_comments) | Comment and talk-page tells |
| [Negative parallelism](https://en.wikipedia.org/wiki/Negative_parallelism) | "It's not X, it's Y" used about three times more often by LLMs than humans |
| [Dash](https://en.wikipedia.org/wiki/Dash) | Em dash history and its § Usage in AI-generated text ("ChatGPT hyphen") |
| [AI slop](https://en.wikipedia.org/wiki/AI_slop) | Mass low-effort AI content; media examples; three prototypical properties |
| [Artificial intelligence content detection](https://en.wikipedia.org/wiki/Artificial_intelligence_content_detection) | Stylistic/structural signals, predictability-based detectors, unreliability and false positives |
| [AI watermarking](https://en.wikipedia.org/wiki/AI_watermarking) | Why watermarking needs the provider's secret; no visible tell list |
| [Pangram (AI detector)](https://en.wikipedia.org/wiki/Pangram_(AI_detector)) | Detector error-rate caveat |
| [Artificial intelligence in Wikimedia projects](https://en.wikipedia.org/wiki/Artificial_intelligence_in_Wikimedia_projects) | Policy context (G15, 2026 rules) |
| [Natural language generation](https://en.wikipedia.org/wiki/Natural_language_generation) | Checked: general survey, no tells list |
| [Vibe coding](https://en.wikipedia.org/wiki/Vibe_coding) | Code-quality and security risks; CodeRabbit and Veracode findings cited there |
| [AI-assisted software development](https://en.wikipedia.org/wiki/AI-assisted_software_development) | Quality/security limits; need for human review |
| [Slopsquatting](https://en.wikipedia.org/wiki/Slopsquatting) | Hallucinated package names |
| [Human detection of AI content on social media](https://en.wikipedia.org/wiki/Human_detection_of_AI_content_on_social_media) | Human detection near chance |
| [Commons:Signs of AI media](https://commons.wikimedia.org/wiki/Commons:Signs_of_AI_media) | Image/video tells, not web UI |
| [DiGiorno](https://en.wikipedia.org/wiki/DiGiorno) | Checked and excluded: pizza brand, unrelated |

All Wikipedia titles above were confirmed to exist via the MediaWiki API (`action=query&titles=...`) on 2026-12-13. An Arabic edition of WP:AISIGNS was searched for on ar.wikipedia and not found; Arabic rules therefore come from the local skills below.

## NON-Wikipedia: visual web/UI tells / غير ويكيبيدي: علامات واجهات الويب

- [Codex Design — AI UI design tells](https://codexdesign.io/guides/ai-ui-design-tells) — the twelve tells, second-wave defaults, and the "brief that leaves fewer gaps" fix.
- [SCALR — 20 signs a website was made by AI](https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/).
- [Fountain Institute — signs a UI has been vibe coded](https://www.thefountaininstitute.com/blog/signs-vibe-coded-ui).
- [Anti Web Slop — data from 509 sites](https://antiwebslop.com/en/guides/what-gives-away-ai-generated-websites) — measured prevalence: usual typeface 57%, template dark mode 35%, same radius 27%, identical card grids 20%, fade-in 20%, purple only 9%. Prevalence is not proof.

## NON-Wikipedia: code / غير ويكيبيدي: الشيفرة

- [CodeRabbit — State of AI vs Human Code Generation](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report) — 1.7× major issues, 2.74× security vulnerabilities, 75% more misconfiguration, elevated formatting/naming problems.
- [ACM — Coding style inconsistencies taxonomy](https://dl.acm.org/doi/10.1145/3715749) — 24-type taxonomy.
- [ENISA — GenAI for coding](https://www.eulisa.europa.eu/sites/default/files/documents/eu-lisa_tmr_genai-for-coding.pdf) — repetitive code, naming inconsistency, vulnerability rates.
- [arXiv — hallucinated API taxonomy](https://arxiv.org/html/2611.32676v1).

## NON-Wikipedia: prose corroboration / غير ويكيبيدي: توكيد النثر

- [NYT — Why Does A.I. Write Like ... That?](https://www.nytimes.com/2025/12/03/magazine/chatbot-writing-style.html)
- [The Atlantic — the negative-parallelism tic](https://www.theatlantic.com/technology/2026/07/ai-chatbot-writing-tic-negative-parallelism/687892/)

## Local skills: Arabic tells / مهارات محلية: علامات عربية

- `C:\Users\musta.DC-PC\.agents\skills\arabic-writing\SKILL.md` — "AI-Arabic smell test": من قبل + passive، قام بـ + verbal noun، الخاص بك، يتم/تمّ، حيث، copular calque، connector over-explicitation، doubled كلما.
- `C:\Users\musta.DC-PC\.agents\skills\arabic-rtl-fixer-ai-skill\SKILL.md` — logical Unicode, no invisible bidi controls, no Arabic Presentation Forms, no blind ZWJ/ZWNJ deletion, native lists and direction.

## Deliberately excluded / مستبعد عمداً

- Undated social posts and method-free SEO listicles.
- The WP-flagged mid-2026 vocabulary row: carried as provisional only, because WP:AISIGNS marks its source unreliable and gives no examples.
- Any claim that one font, colour, or corner radius proves AI generation. The UI data shows prevalence, not proof.
- Detector scores or personal impression as evidence of authorship.
