## Anti-AI-Tells Rule (always apply)

Before any substantial output (chat reply, prose, Arabic text, code, UI, docs,
report, comment, summary), load the `anti-ai-tells` skill and run its
pre-output self-check.

- **Production:** never emit a known AI tell when a plain alternative exists —
  one instance is already too many.
- **Review:** require a cluster of tells plus context. One word, one em dash,
  correct grammar, or a detector score is not proof.
- Genre and explicit house style win over the defaults (Markdown in a `.md`
  file is not a tell).
- Details live in the skill's `references/` — load the file for the medium you
  are producing (English prose, Arabic/RTL, code, UI, docs, community tells).

قبل أي مخرج جوهري (رد محادثة، نثر، نص عربي، شيفرة، واجهة، وثيقة، تقرير،
تعليق، ملخص): حمّل مهارة `anti-ai-tells` وشغّل فحصها قبل الإخراج.
في الإنتاج لا تنتج علامة معروفة متى وُجد بديل بسيط — علامة واحدة تكفي.
في المراجعة اطلب مجموعة علامات مع سياقها؛ لا كلمة واحدة ولا درجة كاشف
تصلح إثباتًا. نوع النص وأسلوب المنصة الصريح يتقدمان على الافتراضات.
