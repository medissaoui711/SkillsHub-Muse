# ACCEPTANCE-TESTS — اختبارات القبول والتحقق النهائي (`0.1.0` — Muse Code)

توثّق هذه الوثيقة نتائج التحقق الفعلي الذي نُفّذ على مستودع **SkillsHub-Muse** في الإصدار **`0.1.0`** (**29 ملفًا بالضبط**)، وحالة النشر والتحقق بتاريخ **`2026-12-25`**.

## 1. حالة النشر والتحقق الحالية (`2026-12-25`)

- **الإصدار المعتمد حاليًا:** **`0.1.0`** (جميع المهارات الثماني بحالة **`قيد الاختبار`**، ولم تُرقَّ أي مهارة إلى **`معتمدة`**).
- **بنية المستودع:** **29 ملفًا مغلقًا** تشمل المهارات الثماني المكتفية ذاتيًا، وترخيص **`LICENSE`** القياسي الصرف (Apache License 2.0)، وملف الإسناد **`NOTICE`**، والمدقق الآلي **`scripts/validate.py`**، وسير عمل CI **`.github/workflows/validate.yml`**.
- **الانتقال إلى `1.0.0`:** مشروط بنجاح الاختبار الحي للجولات الثلاث داخل **Muse Code** وفق [INVOCATION-TESTS.md](INVOCATION-TESTS.md) واعتماد المهارات رسميًا.
- **دليل داعم خارجي — اختبار حي في بيئة وكيل خارجية (غير Muse Code) (2026-12-25):** ثُبّتت المهارات الثماني من هذا المستودع في بيئة وكيل خارجية (غير Muse Code)، وأُجريت جولة تلقائية لكل مهارة في جلسة جديدة مستقلة بطلب لا يسمي المهارة. نجحت الجولات الثماني: اختارت كل جلسة المهارة الصحيحة المثبتة وقرأت ملفها واحترمت حدودها، ومنها حد «دون تعديل أي ملف» في `design-system`، وبوابة غياب `DESIGN.md` في `frontend-design`، وقيم `transform-origin` القياسية بحسب الاتجاه في `modern-web`. هذا دليل داعم لسلامة الأوصاف وكلمات التفعيل والحدود، ولا يثبت وحده آلية اكتشاف Muse Code أو أوامر `muse skills list` و`validate` و`inspect`، لذلك تبقى المهارات `قيد الاختبار` حتى تنجح الجولات الثلاث داخل Muse Code.
- **حالة الدفع إلى `main`:** مدفوع، وآخر التزام مُتحقق منه قبل هذا التحديث `323851f` بتاريخ 2026-12-25؛ يبقى تحديث وصف المستودع على GitHub بيد صاحب المشروع.

## 2. نتائج بنود التحقق الآلي والفعلي (`2026-12-25`)

| # | بند التحقق | طريقة التحقق الفعلية | النتيجة | ملاحظات وأدلة |
| --- | --- | --- | --- | --- |
| 1 | القائمة المغلقة 29 ملفًا بالضبط | `python3 scripts/validate.py` — فحص `(a)` | **ناجح** | **29/29** ملفًا مطابقًا بالاسم والمسار، `0` ناقص، `0` زائد |
| 2 | صحة Frontmatter ومطابقة `name` لاسم المجلد | `python3 scripts/validate.py` — فحص `(b)` | **ناجح (8/8)** | جميع المهارات تحت `.agents/skills/` مطابقة وتضم `name` و`description` |
| 3 | سلامة الروابط الداخلية النسبية في جميع ملفات Markdown | `python3 scripts/validate.py` — فحص `(c)` | **ناجح** | **0** روابط داخلية مكسورة عبر جميع الملفات الـ 29 |
| 4 | الاكتفاء الذاتي لكل مهارة (صفر إحالات تخرج من مجلدها) | `python3 scripts/validate.py` — فحص `(d)` | **ناجح (8/8)** | صفر روابط أو مسارات `../` خارج مجلد أي مهارة؛ المرجع الداخلي الوحيد `design-system/references/design-md-spec.md` |
| 5 | صفر أثر لمجلد `.claude` أو ملف `CLAUDE.md` | `python3 scripts/validate.py` — فحص `(e)` | **ناجح** | `0` مجلدات `.claude` و`0` ملفات `CLAUDE.md` |
| 6 | صفر إحالة مستهدفة بصيغة `Muse` غير متبوعة بـ `Code` | `python3 scripts/validate.py` — فحص `(f)` | **ناجح** | `0` مخالفات خارج اسم المستودع `SkillsHub-Muse` وملفات الإسناد المستثناة (`CATALOG.md`، `NOTICE`) |
| 7 | تطابق حالات المهارات عبر الوثائق الثلاث | `python3 scripts/validate.py` — فحص `(g)` | **ناجح (8/8)** | تطابق كامل بين `CATALOG.md` و`README.md` و`tests/ACCEPTANCE-TESTS.md` (`قيد الاختبار`) |
| 8 | لا ملفات فارغة ولا مجلدات فارغة | `python3 scripts/validate.py` — فحص `(h)` | **ناجح** | `0` ملفات فارغة، `0` مجلدات فارغة |
| 9 | اختبار النسخ المنفرد للمهارات خارج المستودع | نسخ جميع المهارات الثماني من `.agents/skills/*` إلى مجلد مؤقت في `/tmp` وفحص جميع الروابط والمسارات لكل مجلد ثم حذفه | **ناجح (8/8)** | `ALL_8_STANDALONE_ERRORS: []`؛ صفر روابط مكسورة أو إحالات خارجة عن مجلد أي مهارة (المرجع الداخلي الوحيد `design-system/references/design-md-spec.md`) |
| 10 | فصل `LICENSE` الصرف عن `NOTICE` وتحديث `CHANGELOG`/`README`/`GOVERNANCE`/`CATALOG` إلى `0.1.0` و`29` ملفًا | مراجعة مباشرة لمحتوى الملفات وفحص نصي آلي | **ناجح** | `LICENSE` يحفظ قالب Apache 2.0 القياسي دون تعديل؛ `NOTICE` يحمل `Copyright 2026 Mohamed Issaoui` وإسناد المصادر الـ 11 |
| 11 | تشغيل `muse skills list` و`muse skills validate` و`muse skills inspect` حيًا داخل Muse Code | التحقق من توفر أداة `muse` في البيئة (`which muse`) | **معلق (الأداة غير متوفرة)** | برنامج `muse` غير مثبّت في هذه البيئة؛ موسومة كخطوة تحقق مطلوبة لم تثبت حيًا بعد في `README.md` و`INSTALL.md` و`AGENTS.md` |

## 3. المخرج الحرفي لتشغيل `python3 scripts/validate.py`

```text
SkillsHub-Muse Validation Report
========================================
[PASS] a) Closed list (29 exact files)
[PASS] b) Skill frontmatter & folder match
[PASS] c) Internal relative markdown links
[PASS] d) Skill self-containment (no escaping refs)
[PASS] e) No .claude directory or CLAUDE.md files
[PASS] f) No bare 'Muse' target outside source notices
[PASS] g) Skill status consistency across docs
[PASS] h) No empty files or empty directories
========================================
RESULT: PASSED (29 files verified)
```

## 4. جدول حالات المهارات الثماني

| المهارة | المسار | Frontmatter | الاكتفاء الذاتي | قاعدة العربية/`RTL` | فحص المصدر الأساسي | الحالة |
| --- | --- | --- | --- | --- | --- | --- |
| `design-system` | `.agents/skills/design-system/SKILL.md` | ناجح | ناجح (داخلي: `references/design-md-spec.md`) | ناجح + حد التباين ووضع الاقتراح | مفحوص (#2 Apache 2.0) | `قيد الاختبار` |
| `frontend-design` | `.agents/skills/frontend-design/SKILL.md` | ناجح | ناجح | ناجح | مفحوص (#1 Apache 2.0) | `قيد الاختبار` |
| `modern-web` | `.agents/skills/modern-web/SKILL.md` | ناجح | ناجح | ناجح | مفحوص (#6 Apache 2.0، #11) | `قيد الاختبار` |
| `design-extraction` | `.agents/skills/design-extraction/SKILL.md` | ناجح | ناجح | ناجح | مفحوص (#4 Apache 2.0) | `قيد الاختبار` |
| `accessibility-audit` | `.agents/skills/accessibility-audit/SKILL.md` | ناجح | ناجح | ناجح | مفحوص (#7 Apache 2.0) | `قيد الاختبار` |
| `prompt-enhancement` | `.agents/skills/prompt-enhancement/SKILL.md` | ناجح | ناجح | ناجح | مفحوص (#5 Apache 2.0) | `قيد الاختبار` |
| `image-prompting` | `.agents/skills/image-prompting/SKILL.md` | ناجح | ناجح | ناجح | مفحوص (#8 شروط Google العامة) | `قيد الاختبار` |
| `video-prompting` | `.agents/skills/video-prompting/SKILL.md` | ناجح | ناجح | ناجح | مفحوص (#9 شروط Google العامة) | `قيد الاختبار` |

## 5. بنود معلقة صراحةً

1. **الاختبار الحي داخل Muse Code (معلق):** تنفيذ أوامر `muse skills list` و`muse skills validate` و`muse skills inspect` (غير المثبتة في هذه البيئة)، ثم تشغيل الجولات الثلاث كاملةً لكل مهارة في [INVOCATION-TESTS.md](INVOCATION-TESTS.md) — بما فيها اختبار «دون تعديل أي ملف» واختبارات عدم الاستدعاء الخاطئ الموسَّعة — قبل الترقية إلى `معتمدة` و`1.0.0`. الدليل الخارجي في القسم 1 لا يغني عن هذا البند.
2. **تحديث وصف مستودع GitHub (معلق على صاحب المشروع):** الدفع إلى `main` تم، ويبقى تحديث وصف المستودع من واجهة GitHub.
