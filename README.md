# anti-ai-tells / منع علامات الذكاء الاصطناعي

**EN:** A bilingual (English + Arabic) agent skill that stops models from emitting the tells of AI-generated output, and gives reviewers a cluster-based way to detect them. It covers chat replies, prose, Arabic text, code, code review, UI, web design, Markdown, reports, comments, and edit summaries. It is an always-on rule in the global `AGENTS.md` of the host, not an opt-in style preference.

**AR:** مهارة ثنائية اللغة (إنجليزية + عربية) تمنع النماذج من إنتاج علامات المخرجات المولّدة آلياً، وتمنح المراجعين طريقة تعتمد على مجموعة علامات لا على علامة واحدة. تغطي الردود والنثر والعربية والشيفرة ومراجعة الشيفرة والواجهات وتصميم الويب وMarkdown والتقارير والتعليقات وملخصات التحرير. هي قاعدة دائمة في `AGENTS.md` العام، ليست تفضيلاً اختيارياً.

## What is inside / المحتويات

- `SKILL.md` — the complete bilingual checklist, AI-vocabulary era tables, per-medium prohibitions and replacements, pre-output self-check, review-mode limits, and the full source list.
- `docs/SOURCES.md` — every source used, with Wikipedia / non-Wikipedia / local-skill labels and what each one covers.
- `tests/BEFORE.md` — same prompt answered with the rule deliberately disabled.
- `tests/AFTER.md` — same prompt answered with `anti-ai-tells` loaded and its pre-output self-check applied.

The two test files are a controlled demonstration: the prompt is identical; only the rule changes. Public repo created at the user's explicit request.

## Core rule / القاعدة الأساسية

**EN:** Never emit a known tell when a plain alternative exists. For production, one instance is already too many. For review, require a cluster plus context — one word, correct grammar, or a detector score is not proof. Genre and an explicit house style beat the defaults (Markdown inside a `.md` file is not a tell).

**AR:** لا تنتج علامة معروفة متى وُجد بديل بسيط. في الإنتاج، تكفي علامة واحدة بأن النمط موجود. في المراجعة، اطلب مجموعة علامات مع سياقها؛ لا تكفي كلمة واحدة ولا نحو سليم ولا درجة كاشف. نوع النص وأسلوب المنصة الصريح يتقدمان على الافتراضات (Markdown داخل ملف `.md` ليس علامة).

## Install / التثبيت

Copy `SKILL.md` to `~/.agents/skills/anti-ai-tells/SKILL.md`, then add the `Anti-AI-Tells Rule (always apply)` block from the host `AGENTS.md` so it loads before any substantial output.

انسخ `SKILL.md` إلى `~/.agents/skills/anti-ai-tells/SKILL.md`، ثم أضف قسم `Anti-AI-Tells Rule (always apply)` من ملف `AGENTS.md` العام كي يُحمّل قبل أي مخرج جوهري.

## Sources / المصادر

See `docs/SOURCES.md` and the `Sources / المصادر` section of `SKILL.md`. Wikipedia does not provide visual web-design tells, a dedicated code-style tells list, or Arabic-specific tells; those gaps are filled by explicitly labelled non-Wikipedia sources and the local `arabic-writing` / `arabic-rtl-fixer-ai-skill` skills.

انظر `docs/SOURCES.md` وقسم `Sources / المصادر` في `SKILL.md`. لا توفر ويكيبيديا علامات تصميم الويب البصرية ولا قائمة مخصصة لعلامات الشيفرة ولا علامات عربية خاصة؛ تُملأ هذه الفجوات بمصادر غير ويكيبيدية موسومة والمهارتين المحليتين `arabic-writing` و`arabic-rtl-fixer-ai-skill`.
