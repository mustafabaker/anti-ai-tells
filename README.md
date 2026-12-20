# anti-ai-tells / منع علامات الذكاء الاصطناعي

**EN:** A bilingual (English + Arabic) agent skill that stops models from emitting the tells of AI-generated output, and gives reviewers a cluster-based way to detect them. It covers chat replies, prose, Arabic text, code, code review, UI, web design, Markdown, reports, comments, and edit summaries. The core is a short always-on rule; the detailed inventories load on demand per medium, so the token cost stays proportional to the task.

**AR:** مهارة ثنائية اللغة (إنجليزية + عربية) تمنع النماذج من إنتاج علامات المخرجات المولّدة آليًا، وتمنح المراجعين طريقة تعتمد على مجموعة علامات لا على علامة واحدة. تغطي الردود والنثر والعربية والشيفرة ومراجعة الشيفرة والواجهات وتصميم الويب وMarkdown والتقارير والتعليقات وملخصات التحرير. النواة قاعدة قصيرة دائمة التطبيق؛ والقوائم التفصيلية تُحمَّل عند الحاجة حسب الوسيط، فتبقى كلفتها الرمزية متناسبة مع المهمة.

## Structure / البنية

```
SKILL.md                    slim core: governing rule, routing, self-check
references/
  english-prose.md          chat, prose, messages (incl. AI-vocabulary era tables)
  arabic.md                 Arabic tells, translationese, RTL/Unicode artefacts
  code.md                   code and programming tells
  ui.md                     UI and web design tells
  docs-markdown.md          docs, Markdown, reports, comments, summaries
  community.md              forum/tool-reported tells (Claudisms, Tropes.fyi, ...)
  sources.md                pointer to docs/SOURCES.md
docs/
  SOURCES.md                canonical bibliography with evidence tiers A/P/B/C/W/D/E
  SOURCES-FORUMS.md         forum and tool sources, with access status and dates
templates/
  AGENTS-block.md           the always-apply block to paste into your AGENTS.md
tests/
  BEFORE.md  AFTER.md       same prompt, rule off vs on (single-sample demonstration)
  COMPARISON.md             signal-by-signal comparison
  DETECTOR-RESULTS.md       public detector runs on the samples (incl. failures)
  folio/                    3x3 paired run and its summary
  tell_counter.py           deterministic counter for the repo's own claims
scripts/
  check_sources.py          offline bibliography validator and tier summary
CHANGELOG.md                release history
CONTRIBUTING.md             how to add a source or cut a release
VERSION                     current version
LICENSE                     MIT
```

## Core rule / القاعدة الأساسية

**EN:** Never emit a known tell when a plain alternative exists. For production, one instance is already too many. For review, require a cluster plus context: one word, correct grammar, or a detector score is not proof. Genre and an explicit house style beat the defaults (Markdown inside a `.md` file is not a tell).

**AR:** لا تنتج علامة معروفة متى وُجد بديل بسيط. في الإنتاج، تكفي علامة واحدة على وجود النمط. في المراجعة، اطلب مجموعة علامات مع سياقها؛ لا تكفي كلمة واحدة ولا نحو سليم ولا درجة كاشف. نوع النص وأسلوب المنصة الصريح يتقدمان على الافتراضات (Markdown داخل ملف `.md` ليس علامة).

## Install / التثبيت

1. Copy the whole folder to your skills directory:

   ```bash
   cp -r anti-ai-tells ~/.agents/skills/anti-ai-tells
   ```

2. Add the block from `templates/AGENTS-block.md` to your global `AGENTS.md` so the rule loads before any substantial output.

انسخ المجلد كاملًا إلى مجلد المهارات، ثم أضف قسم `Anti-AI-Tells Rule (always apply)` من `templates/AGENTS-block.md` إلى ملف `AGENTS.md` العام كي يُحمَّل قبل أي مخرج جوهري.

## Validation status / حالة التحقق

Honest limits, recorded in `tests/`:

- The BEFORE/AFTER pair is a **single-sample demonstration** (one prompt, one free model), not a statistical study.
- The only completed public-detector pair tied (both 100% AI); see `tests/DETECTOR-RESULTS.md`. No detector score is used as evidence anywhere in this skill.
- The 2026-12-20 recheck reproduced the tie for the English pair, got `human` on a human control passage, and hit the service quota before recalculating the exact percentage. Raw evidence is kept where the service returned it.
- Pass^k reliability runs are pending; treat the samples as a worked example, not proof of effect size.
- `tests/tell_counter.py --check` reproduces the published BEFORE/AFTER and folio counts from an explicit term list.

## Sources / المصادر

See `docs/SOURCES.md` for the canonical tiered bibliography (peer-reviewed, preprints, official and industry reports, journalism, Wikipedia, local skills) and `docs/SOURCES-FORUMS.md` for community and editorial rows. Wikipedia does not provide visual web-design tells, a dedicated code-style tells list, or Arabic-specific tells; those gaps are filled by labelled sources and the local `arabic-writing` / `arabic-rtl-fixer-ai-skill` skills.

انظر `docs/SOURCES.md` للببليوغرافيا المرجعية بطبقاتها (محكم، مسودات، تقارير رسمية وصناعية، صحافة، ويكيبيديا، مهارات محلية) و`docs/SOURCES-FORUMS.md` لصفوف المجتمع والتحريريين. لا توفر ويكيبيديا علامات تصميم الويب البصرية ولا قائمة مخصصة لعلامات الشيفرة ولا علامات عربية خاصة؛ تُملأ هذه الفجوات بمصادر موسومة والمهارتين المحليتين `arabic-writing` و`arabic-rtl-fixer-ai-skill`.

## License / الترخيص

MIT; see `LICENSE`.
