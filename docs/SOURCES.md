# Sources / المصادر

Canonical bibliography for `anti-ai-tells`. Compiled 2026-12-13, expanded and re-verified 2026-12-20. The Arabic duplicate that lived in `references/sources.md` was removed; that file is now a pointer only.

مرجع الببليوغرافيا الوحيد للمهارة. جُمع في 2026-12-13، ووُسّع وأُعيد التحقق منه في 2026-12-20. أُزيلت النسخة العربية المكررة التي كانت في `references/sources.md`، وصار ذلك الملف إحالة فقط.

## Evidence tiers / طبقات الدليل

| Tier | Meaning | Use in the skill |
|---|---|---|
| A | Peer-reviewed journal or conference paper | Backs a factual claim about measured patterns, quality, security, or detection limits |
| P | Preprint or archival paper, not yet peer-reviewed | Provisional support; label it as preprint |
| B | Official report, industry data, or trusted UX research | Observational or vendor data; supports prevalence, never proof about one text |
| C | Reputable journalism | Corroboration and context, not primary evidence |
| W | Wikipedia (secondary inventory) | Master checklists of reported tells; check against primary sources where one exists |
| D | Community reports (`docs/SOURCES-FORUMS.md`) | Production caution only; never proof about someone else's text |
| E | Local skill files | Arabic language and RTL rules maintained in this estate |

## W. Wikipedia / ويكيبيديا (19)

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
| [Pangram (AI detector)](https://en.wikipedia.org/wiki/Pangram_%28AI_detector%29) | Detector error-rate caveat |
| [Artificial intelligence in Wikimedia projects](https://en.wikipedia.org/wiki/Artificial_intelligence_in_Wikimedia_projects) | Policy context (G15, 2026 rules) |
| [Natural language generation](https://en.wikipedia.org/wiki/Natural_language_generation) | Checked: general survey, no tells list |
| [Vibe coding](https://en.wikipedia.org/wiki/Vibe_coding) | Code-quality and security risks; CodeRabbit and Veracode findings cited there |
| [AI-assisted software development](https://en.wikipedia.org/wiki/AI-assisted_software_development) | Quality/security limits; need for human review |
| [Slopsquatting](https://en.wikipedia.org/wiki/Slopsquatting) | Hallucinated package names |
| [Human detection of AI content on social media](https://en.wikipedia.org/wiki/Human_detection_of_AI_content_on_social_media) | Human detection near chance |
| [Commons:Signs of AI media](https://commons.wikimedia.org/wiki/Commons:Signs_of_AI_media) | Image/video tells, not web UI |
| [DiGiorno](https://en.wikipedia.org/wiki/DiGiorno) | Checked and excluded: pizza brand, unrelated |

All Wikipedia titles above were confirmed to exist via the MediaWiki API on 2026-12-13; the key pages were fetched again on 2026-12-20. An Arabic edition of WP:AISIGNS was searched for on ar.wikipedia and not found; Arabic rules therefore come from the local skills below.

## A. Peer-reviewed research / أبحاث محكمة (12)

| Source | DOI | Supports / ما يدعمه |
|---|---|---|
| Kobak, González-Márquez, Horvát (2025), *Delving into LLM-assisted writing in biomedical publications through excess vocabulary*, Science Advances | [10.1126/sciadv.adt3813](https://doi.org/10.1126/sciadv.adt3813) | Measured abrupt rise of style words in 15 million PubMed abstracts, 2010-2024; at least 13.5% of 2024 abstracts processed with LLMs. Domain-bound, not a universal word law. |
| Liang et al. (2024), *Monitoring AI-Modified Content at Scale*, ICML | [10.48550/arxiv.2403.07183](https://doi.org/10.48550/arxiv.2403.07183) | Corpus-level estimate of LLM-modified text; peer-review case study |
| Liang et al. (2023), *GPT detectors are biased against non-native English writers*, Patterns | [10.1016/j.patter.2023.100779](https://doi.org/10.1016/j.patter.2023.100779) | Detector false positives against non-native English writers |
| Weber-Wulff et al. (2023), *Testing of detection tools for AI-generated text*, International Journal for Educational Integrity | [10.1007/s40979-023-00146-z](https://doi.org/10.1007/s40979-023-00146-z) | Detector accuracy and error types vary; tools are not proof |
| Sadasivan et al. (2025), *Can AI-Generated Text be Reliably Detected?*, TMLR (arXiv 2023) | [10.48550/arxiv.2303.11156](https://doi.org/10.48550/arxiv.2303.11156) | Robustness limits of AI-text detection under paraphrasing and perturbation |
| Tang, Chuang, Hu (2024), *The Science of Detecting LLM-Generated Text*, Communications of the ACM | [10.1145/3624725](https://doi.org/10.1145/3624725) | Survey of detection methods and challenges |
| CHI (2025), *AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances* | [10.1145/3706598.3713564](https://doi.org/10.1145/3706598.3713564) | AI suggestions narrow style and cultural variation |
| Wang et al. (2025), *Beyond Functional Correctness: Investigating Coding Style Inconsistencies in Large Language Models*, PACMSE | [10.1145/3715749](https://doi.org/10.1145/3715749) | 24-type coding-style inconsistency taxonomy verified in the paper |
| Liu et al. (2024), *Refining ChatGPT-Generated Code: Characterizing and Mitigating Code Quality Issues*, TOSEM | [10.1145/3643674](https://doi.org/10.1145/3643674) | Taxonomy of quality issues in ChatGPT-generated code |
| Fu et al. (2025), *Security Weaknesses of Copilot-Generated Code in GitHub Projects*, TOSEM | [10.1145/3716848](https://doi.org/10.1145/3716848) | Measured security weaknesses in Copilot code from real projects |
| Al-shaibani and Ahmed (2025), *Arabic machine-generated text detection: Stylometric analysis and cross-model evaluation*, Expert Systems with Applications | [10.1016/j.eswa.2025.130644](https://doi.org/10.1016/j.eswa.2025.130644) | Stylometric differences in Arabic outputs across models and domains (arXiv 2505.23276) |
| Alshammari and Elleithy (2024), *Toward Robust Arabic AI-Generated Text Detection: Tackling Diacritics Challenges*, Information 15(7):419 | [10.3390/info15070419](https://doi.org/10.3390/info15070419) | Arabic detection is affected by diacritics; detection is not authorship proof |

## P. Preprints and archival papers / مسودات ومقالات أرشيفية (7)

| Source | Link | Supports / ما يدعمه |
|---|---|---|
| *AI-Generated Code Issues: A Taxonomy from Repository Histories, AI Conversations, and Developer Interviews* (2026) | [arXiv 2611.32676](https://arxiv.org/html/2611.32676v1) | Taxonomy of quality issues in AI-generated code |
| *Debt Behind the AI Boom: A Large-Scale Empirical Study of AI-Generated Code in the Wild* (2026) | [arXiv 2603.28592](https://arxiv.org/abs/2603.28592) | Real-world quality and maintenance impact of AI-generated code |
| *Understanding the (In)Security of Vibe-Coded Applications* (2026) | [arXiv 2606.23130](https://arxiv.org/abs/2606.23130) | 9,041 open-source vibe-coded apps; 1,186 vulnerabilities in 200 audited deployments |
| *Do Vibe-Coded Projects Contain Tests? An Empirical Study* (2026) | [arXiv 2611.38347](https://arxiv.org/abs/2611.38347) | 52.8% of 335 vibe-coded repositories include tests, versus about 90% of popular projects |
| *AI Slop and the Software Commons* (2026) | [arXiv 2604.16754](https://arxiv.org/abs/2604.16754) | Slop is cheap to generate and expensive to review; rules and review capacity |
| *Interrogating Design Homogenization in Web Vibe Coding* (2026) | [arXiv 2603.13036](https://arxiv.org/abs/2603.13036) | Homogenization risk in web vibe coding and a productive-friction mitigation framework |
| *Can Vibe Coding Produce Accessible Websites: An Empirical Study on LLM Coding Agents and Skills* (2026) | [arXiv 2611.29822](https://arxiv.org/abs/2611.29822) | None of 90 baseline sites was fully accessible; average 80.43 violated elements; color contrast most prevalent |

## B. Official reports, industry data, trusted UX research / تقارير رسمية وبيانات صناعة وبحث UX (11)

Industry and observational sources never prove that a single text was generated. They describe prevalence, reported practice, or measured outcomes at scale.

| Source | Link | Type and what it supports |
|---|---|---|
| [Codex Design: AI UI design tells](https://codexdesign.io/guides/ai-ui-design-tells) | industry guide | Twelve visual tells, second-wave defaults, brief-with-fewer-gaps fix |
| [SCALR: 20 signs a website was made by AI](https://scalr.sg/blog/20-signs-a-website-was-made-by-ai/) | industry guide | Visual and structural web tells |
| [Fountain Institute: signs a UI has been vibe coded](https://www.thefountaininstitute.com/blog/signs-vibe-coded-ui) | industry guide | UI tells reported from practice |
| [Anti Web Slop: data from 509 sites](https://antiwebslop.com/en/guides/what-gives-away-ai-generated-websites) | observational data | Prevalence: usual typeface 57%, dark template 35%, same radius 27%, identical card grids 20%, fade-in 20%, purple 9% |
| [CodeRabbit: State of AI vs Human Code Generation](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report) | industry report | 1.7× major issues, 2.74× security vulnerabilities, 75% more misconfiguration; numbers re-checked on the page 2026-12-20 |
| [EU-LISA: Generative AI in Software Development](https://www.eulisa.europa.eu/sites/default/files/documents/eu-lisa_tmr_genai-for-coding.pdf) | official EU agency report | Repetitive code, naming inconsistency, vulnerability rates. Attribution corrected 2026-12-20 |
| [Veracode: 2025 GenAI Code Security Report](https://www.veracode.com/resources/analyst-reports/2025-genai-code-security-report/) | official security report | Security testing outcomes of AI-generated code |
| [Stack Overflow Developer Survey 2025: AI](https://survey.stackoverflow.co/2025/ai) | official survey | 84% use or plan to use AI tools; 46% distrust accuracy versus 33% who trust it; 3% highly trust |
| [NN/g: AI Design Tools Are Marginally Better: Status Update](https://www.nngroup.com/articles/ai-design-tools-update-2/) | UX research organization | State of AI design tools; limits for production design work |
| [NN/g: Status Update: AI UX-Design Tools Are Not Ready for Primetime](https://www.nngroup.com/articles/ai-design-tools-not-ready/) | UX research organization | Observed quality limits of AI UX-design tools |
| [NN/g: Prompt to Design Interfaces](https://www.nngroup.com/articles/vague-prototyping/) | UX research organization | Vague prompts produce weak interfaces; precise input and references matter |

## C. Journalism / صحافة (2)

Other editorial entries live in `docs/SOURCES-FORUMS.md` rows 18-22 (Ars Technica, MIT Technology Review, martinfowler.com, IEEE Spectrum, ITmedia).

| Source | Link | Note |
|---|---|---|
| NYT Magazine (Kriss, 2025-12-03), *Why Does A.I. Write Like ... That?* | [article](https://www.nytimes.com/2025/12/03/magazine/chatbot-writing-style.html) | Paywalled; Wayback snapshot 2026-05-04: https://web.archive.org/web/20260504131114/https://www.nytimes.com/2025/12/03/magazine/chatbot-writing-style.html |
| The Atlantic (Oremus, 2026-07), negative-parallelism tic | [article](https://www.theatlantic.com/technology/2026/07/ai-chatbot-writing-tic-negative-parallelism/687892/) | Paywalled; Wayback snapshot 2026-08-15: https://web.archive.org/web/20260815002022/https://www.theatlantic.com/technology/2026/07/ai-chatbot-writing-tic-negative-parallelism/687892/ |

## D. Community and editorial table / منتديات وتحريريون (22 rows)

See `docs/SOURCES-FORUMS.md`: 17 forum/tool-reported rows plus 5 editorial/official rows, with access status and dates. Community reports are production cautions, never proof about a person's text.

## E. Local skills / مهارات محلية (2)

- `/home/mustafabaker/.agents/skills/arabic-writing/SKILL.md`, "AI-Arabic smell test": من قبل + passive، قام بـ + verbal noun، الخاص بك، يتم/تمّ، حيث، copular calque، connector over-explicitation، doubled كلما.
- `/home/mustafabaker/.agents/skills/arabic-rtl-fixer-ai-skill/SKILL.md`: logical Unicode, no invisible bidi controls, no Arabic Presentation Forms, no blind ZWJ/ZWNJ deletion, native lists and direction.

## Verification note / ملاحظة التحقق

- Added rows were verified on 2026-12-20 through OpenAlex and Crossref metadata, arXiv API abstracts and PDF/HTML where available, and DOI resolution tests. Several publishers return HTTP 403 to automated clients while their DOI records resolve normally.
- Earlier probe counts: 90 unique URLs in the repository before this revision, 19 Wikipedia and 71 non-Wikipedia. Link status varies by site; see `scripts/check_sources.py` for the offline bibliographic validator and the session log for HTTP probes.
- The 2026-12-20 data in `tests/DETECTOR-RESULTS.md` is a recheck, not a silent replacement of the 2026-12-13 run.

## Deliberately excluded / مستبعد عمداً

- Undated social posts and method-free SEO listicles.
- The WP-flagged mid-2026 vocabulary row: carried as provisional only, because WP:AISIGNS marks its source unreliable and gives no examples.
- Any claim that one font, colour, or corner radius proves AI generation. The UI data shows prevalence, not proof.
- Detector scores or personal impression as evidence of authorship.
- GitClear's AI code-quality report was checked on 2026-12-20 and returned HTTP 403 to this client; it is not cited until its content is verified.
