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
| Code | generic docstring restating the function; no invented API | explicit type checks, concrete return example; still no invented API |

Verdict / الحكم: the control sample shows a dense cluster of the documented tells; the rule-on sample removes them without losing information. One sample is a demonstration, not a statistical study.
