# Real before/after test — slim core (2026-12-13)

Same prompt to 6 fresh subagent sessions of the same model: 3 control (no skill
loaded) vs 3 with `anti-ai-tells` loaded (core + references for the three media).
Prompt: Folio notes-app landing hero (English) + one Arabic paragraph + Python
`summarize(items)` with fixed errors and return format. Raw outputs:
`tests/folio/control-R{1,2,3}.txt`, `tests/folio/skill-R{1,2,3}.txt`.
Grading: deterministic counts (banned-vocabulary list from the skill's own
self-check, em dashes, bold labels, Arabic tell substrings) + code execution
on fixed cases. Every flagged match was read manually.

Reproduce the counts with `python3 tests/tell_counter.py --check` (added
2026-12-20). The script publishes the full term list: control totals 9, 8, 3
(mean 6.67) and skill totals 0, 0, 0 reproduce exactly.

## Results / النتائج

| Metric (per rep, mean of 3) | Control (no skill) | With anti-ai-tells (slim core) |
|---|---|---|
| Banned EN vocabulary hits | 3.0 (R1:1, R2:6, R3:2) | 0 |
| Em dashes | 1.67 | 0 |
| Bold labels | 1.0 | 0 |
| Arabic tell hits | 1.0 (3 hits total) | 0 |
| **Total counted tells** | **6.67** (R1:9, R2:8, R3:3) | **0** (0, 0, 0) |
| EN words | 62.7 | 58.3 (-7%) |
| AR words | 54.3 | 31.0 (-43%) |
| Code spec cases (value/errors/format) | 4/4 in 3/3 reps | 4/4 in 3/3 reps |

Flagged control phrases (read and verified): `second brain`, `beautifully`,
`distraction-free`, `in a flash`, `web of knowledge`, `knowledge graph`,
`kept in flow`, `in an instant`, `finally connected`; Arabic: `سواء كنت ...`
triplet opener, `شبكة مترابطة`, `شبكة معرفية`.

## Caveats (recorded, not hidden)

- **Arabic length confound:** skill-group Arabic is 43% shorter, so part of
  the Arabic reduction is less surface, not only better phrasing. English
  length is comparable (-7%), so the English effect is not explained by length.
- **Bool divergence (not a tell):** controls explicitly reject `bool` items
  (3/3); skill reps reject 1/3 and accept `True` as 1 in 2/3. The prompt did
  not specify bool handling; recorded as a behavioural divergence.
- n=3 per arm, one prompt, one model. This is a real paired run, still not a
  statistical study. Pass^k (more reps) remains pending.
- Overcorrection risk: skill outputs are uniformly plain. That is the known
  trade of a never-emit production rule; genre/house-style clauses in the
  core are the intended release valve.

## الحكم المختصر

في هذا الاختبار المزدوج الحقيقي (6 جلسات مستقلة، مطلب واحد، تصحيح عدّي
حتمي + قراءة كل مطابقة): المجموعة الضابطة أنتجت متوسط 6.67 علامة لكل نص،
ومجموعة المهارة النحيفة صفرًا في التكرارات الثلاث كلها، مع بقاء الشيفرة
مطابقة للمواصفة 4/4 في الحالتين. التحفظ الأكبر: العربية بالمهارة أقصر
بنسبة 43%، فجزء من أثرها تقليص سطح لا تحسين صياغة فقط؛ أما الإنجليزية
فأطوالها متقاربة (-7%) والأثر فيها غير مفسر بالطول.
