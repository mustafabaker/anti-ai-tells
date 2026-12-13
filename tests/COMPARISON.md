# Before / After — controlled comparison

Same request, same free model (`opencode-go/muse-ember-1.1-free`), only the rule changed. BEFORE had the global `Anti-AI-Tells Rule` and the skill explicitly disabled; AFTER loaded `anti-ai-tells` and ran its pre-output self-check.

مطلب واحد، ونموذج مجاني واحد، والفرق الوحيد هو القاعدة. في «قبل» عُطّلت القاعدة والمهارة صراحةً؛ وفي «بعد» حُمّلت المهارة وشُغّل الفحص قبل الإخراج.

| Signal / العلامة | BEFORE | AFTER |
|---|---|---|
| AI vocabulary | `seamlessly` twice, `effortlessly`, `intelligently`, `elegant`, `empowers` | none; plain verbs (`keeps`, `opens`, `saves`, `brings`) |
| Forced rule of three / قاعدة الثلاثة | `capture, organize, rediscover`; `phone, tablet, and desktop`; `student, a writer, a professional` | exactly two or three real items, no padding |
| Significance puffery / تضخيم الأهمية | "In a world full of cluttered apps... Nook stands out", "crafted a powerful yet simple experience" | "We made Nook for people who write short notes often and lose them..." |
| Invented social proof / إثبات اجتماعي مخترع | "Join thousands of happy users", "your second brain" | none |
| Copula avoidance / تجنب الفعل الناقص | "stands out", "crafted" | "is", "keeps", "opens" |
| Title case + bold blurbs / عناوين بحروف كبيرة وعريض | "Your thoughts, beautifully organized." + three `**Label**` blurbs | one plain sentence heading, no bold labels |
| Arabic tells / علامات عربية | `يقدم تجربة متكاملة ومبتكرة`، `حيث يجمع`، `البساطة والأناقة والقوة`، `سواء كنت طالبًا أو كاتبًا أو محترفًا`، `رفيقك المثالي` | `نوك تطبيق لتدوين الملاحظات، ويبحث...` — direct verbs, no `حيث`, no triplet, no calque |
| Code | generic docstring restating the function; no invented API | same validation and return string as BEFORE; docstring shortened to behaviour + raises only; still no invented API |

Verdict / الحكم: the control sample shows a dense cluster of the documented tells; the rule-on sample removes them without losing information. One sample is a demonstration, not a statistical study.

Correction (2026-12-13): the first AFTER code sample also changed behaviour (list-only check, different messages and return string). That conflated a style fix with a semantics change, so the code block was corrected to a style-only diff: identical validation, identical exception types/messages, identical return string as BEFORE. Verified by an equivalence run over matching inputs (list/tuple/empty/non-number/bool). The landing-page and Arabic samples are unchanged, and `DETECTOR-RESULTS.md` is unaffected because detectors ran on the landing text only.

تصحيح (2026-12-13): عينة الشيفرة الأولى في «بعد» غيّرت السلوك أيضًا (فحص list فقط ورسائل وإرجاع مختلف)، فخلطت إصلاح الأسلوب بتغيير الدلالة. صُحّح بلوك الشيفرة إلى فرق أسلوبي فقط: نفس التحقق ونفس نوعي الاستثناء ورسائلهما ونفس نص الإرجاع كما في «قبل»، وتحقق منه تشغيل تكافؤ على مدخلات متطابقة. عينتا صفحة الهبوط والعربية بلا تغيير، و`DETECTOR-RESULTS.md` لا يتأثر لأن الكاشفات شُغّلت على نص صفحة الهبوط فقط.
