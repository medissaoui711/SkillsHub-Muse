# SkillsHub-Muse — مكتبة المهارات المركزية لـ Muse Code (الإصدار `0.1.0`)

SkillsHub-Muse هي مكتبة مهارات مركزية موثقة ومخصصة لوكيل **Muse Code** فقط، تجمع مهارات التصميم والواجهات الأمامية والويب الحديث واستخراج الهويات البصرية وإمكانية الوصول وصياغة البرومبتات داخل مستودع واحد منظم.

> **حالة الإصدار:** الإصدار الحالي هو **`0.1.0`** لأن جميع المهارات الثماني ما تزال **`قيد الاختبار`**. الوصول إلى الإصدار **`1.0.0`** مشروط بنجاح الاختبار الحي داخل Muse Code واعتماد المهارات رسميًا.
>
> **دليل داعم:** نجحت جولة تلقائية حية لكل مهارة بعد تثبيتها في بيئة وكيل خارجية (غير Muse Code) بتاريخ 2026-12-25؛ التفاصيل وحدود الدليل في [tests/ACCEPTANCE-TESTS.md](tests/ACCEPTANCE-TESTS.md)، ولا يغير ذلك حالة `قيد الاختبار` حتى ينجح الاختبار داخل Muse Code.
>
> **تنبيه نطاق:** هذا المشروع مكتبة مهارات وتوثيق واختبارات ومدقق Python قياسي فقط. لا يتضمن موقعًا أو تطبيقًا ولا حزمًا برمجية خارجية، ولا يدعم أي وكيل غير **Muse Code**.

## 1. قائمة الملفات المغلقة (29 ملفًا)

يحتوي المستودع في جذره على 29 ملفًا بالضبط، مرتبة كما يلي:

1. `.github/workflows/validate.yml` — سير عمل GitHub Actions لتشغيل `python3 scripts/validate.py` دون خطوات إضافية.
2. `.gitignore` — قواعد تجاهل `.DS_Store` وملفات المحررات المؤقتة فقط.
3. `AGENTS.md` — تعليمات التوجيه الإلزامية وحسم التعارض لـ Muse Code.
4. `CATALOG.md` — فهرس المهارات والمراجع وتراخيص المصادر وحالات الاختبار.
5. `CHANGELOG.md` — سجل الإصدارات والتغييرات.
6. `GOVERNANCE.md` — سياسة الإضافة والتعديل والترخيص والاعتماد.
7. `INSTALL.md` — خطوات الاستعمال والتثبيت والتحقق المطلوبة داخل Muse Code.
8. `LICENSE` — نص Apache License 2.0 القياسي الصرف.
9. `NOTICE` — حقوق نشر المشروع (`Copyright 2026 Mohamed Issaoui`) وإسناد المصادر الأحد عشر.
10. `README.md` — التعريف العام وآليات الاستدعاء والهيكل والتثبيت والترخيص.
11. `scripts/validate.py` — مدقق آلي بلا تبعيات خارجية (مكتبة Python القياسية فقط).
12. `.agents/skills/accessibility-audit/SKILL.md` — مهارة تدقيق إمكانية الوصول والتباين والكيبورد وقارئ الشاشة.
13. `.agents/skills/design-extraction/SKILL.md` — مهارة استخراج الهوية البصرية من مشاريع قائمة.
14. `.agents/skills/design-system/SKILL.md` — مهارة بناء وتعديل أنظمة التصميم و`DESIGN.md` (ذاتية الاكتفاء).
15. `.agents/skills/design-system/references/design-md-spec.md` — المرجع الداخلي التفصيلي لمواصفة `DESIGN.md`.
16. `.agents/skills/frontend-design/SKILL.md` — مهارة تصميم وتنفيذ الواجهات والصفحات.
17. `.agents/skills/image-prompting/SKILL.md` — مهارة صياغة برومبتات الصور الثابتة.
18. `.agents/skills/modern-web/SKILL.md` — مهارة CSS والأنيميشن والتوافق الحديث.
19. `.agents/skills/prompt-enhancement/SKILL.md` — مهارة تحويل الأفكار الغامضة إلى برومبتات تصميم واضحة.
20. `.agents/skills/video-prompting/SKILL.md` — مهارة صياغة برومبتات الفيديو والمشاهد المتحركة.
21. `references/atmospheric-glass.md` — ملخص عملي لمرجع الأسطح الزجاجية المتدرجة.
22. `references/google-ai-visual-identity.md` — ملخص عملي لمرجع الهوية البصرية في عصر الذكاء الاصطناعي.
23. `references/responsive-design.md` — ملخص عملي لمرجع التصميم المتجاوب.
24. `templates/DESIGN.template.md` — قالب قياسي لإنشاء ملف `DESIGN.md` جديد.
25. `templates/SKILL.template.md` — قالب قياسي لإنشاء مهارة Muse Code جديدة.
26. `examples/demo-project/AGENTS.md` — مثال دمج خريطة الاستدعاء داخل مشروع مستفيد.
27. `examples/demo-project/DESIGN.md` — مثال هوية بصرية مكتملة العناصر (مدار المعرفة — منصة تجريبية عربية RTL).
28. `tests/ACCEPTANCE-TESTS.md` — اختبارات القبول ومخرجات المدقق الآلي المسجلة حرفيًا.
29. `tests/INVOCATION-TESTS.md` — اختبارات الاستدعاء وعدم التفعيل الخاطئ المطلوبة داخل Muse Code.

## 2. آلية الاكتشاف والاستدعاء المطلوب التحقق منها في Muse Code

> **وسم الفرضيات غير المختبرة حيًا:** آليات Muse Code المذكورة أدناه (المساران `.agents/skills/` و`~/.agents/skills/`، مراقب **Skill recall**، شرط **الثقة بمجلد المشروع**، وأوامر `muse skills list` / `validate` / `inspect`) مُقدَّمة هنا بوصفها **خطوات تحقق مطلوبة لم تُثبت حيًا بعد في هذا المشروع**، لا بوصفها نتائج منجزة.

### أ. الاستدعاء التلقائي (عبر `description` ومراقب Skill recall — غير مختبر حيًا بعد)

يُفترض أن يطابق مراقب **Skill recall** في Muse Code نية طلب المستخدم مع حقل `description` وكلمات التفعيل وحدود عدم الاستدعاء في ترويسة كل مهارة، وفق خريطة التوجيه في [AGENTS.md](AGENTS.md).

**مثال استدعاء تلقائي متوقع (بانتظار الإثبات الحي):**
- طلب المستخدم: *«أنشئ صفحة هبوط عربية لعرض باقات اشتراك سحابية مع الالتزام بهوية المشروع»*
- النتيجة المطلوب التحقق منها: إبراز وتفعيل مهارة [frontend-design](.agents/skills/frontend-design/SKILL.md) تلقائيًا، وقراءة `DESIGN.md` للمشروع المستفيد أولًا، مع فرض اتجاه `RTL` والخصائص المنطقية.

### ب. الاستدعاء اليدوي (بصيغة `/اسم-المهارة`)

| المهارة | أمر الاستدعاء اليدوي | مثال استعمال مباشر | الحالة الحالية |
| --- | --- | --- | --- |
| `design-system` | `/design-system` | `/design-system اقترح نظام ألوان وخطوط عربية لمتجر كتب، دون تعديل أي ملف` | `قيد الاختبار` |
| `frontend-design` | `/frontend-design` | `/frontend-design صمم لوحة متابعة طلبات متوافقة مع RTL وبناءً على DESIGN.md` | `قيد الاختبار` |
| `modern-web` | `/modern-web` | `/modern-web استبدل حوار JavaScript المخصص بعنصر dialog مع انتقال ناعم` | `قيد الاختبار` |
| `design-extraction` | `/design-extraction` | `/design-extraction استخرج الألوان والخطوط والمسافات من ملفات CSS الحالية إلى مسودة DESIGN.md` | `قيد الاختبار` |
| `accessibility-audit` | `/accessibility-audit` | `/accessibility-audit افحص تباين الألوان والتنقل بالكيبورد في نموذج تسجيل الدخول` | `قيد الاختبار` |
| `prompt-enhancement` | `/prompt-enhancement` | `/prompt-enhancement حوّل فكرة "تطبيق حجوزات أنيق وسريع" إلى برومبت تصميم تفصيلي` | `قيد الاختبار` |
| `image-prompting` | `/image-prompting` | `/image-prompting اكتب برومبت صورة افتتاحية لمجلة تقنية بضوء طبيعي وألوان متزنة` | `قيد الاختبار` |
| `video-prompting` | `/video-prompting` | `/video-prompting اكتب برومبت فيديو تعريفي مدته 6 ثوانٍ لإطلاق منتج رقمي` | `قيد الاختبار` |

> **الحالات المسموحة فقط:** `مرشحة`، `قيد الدراسة`، `قيد الاختبار`، `معتمدة`. لا توجد أي مهارة بحالة `معتمدة` حاليًا لأن الاختبار الحي داخل Muse Code لم يُنفذ بعد.

## 3. التثبيت والبدء السريع على Muse Code

1. افتح **Muse Code** في جذر المستودع، واستوفِ خطوة الثقة بالمجلد، ثم نفّذ خطوة التحقق المطلوبة: `muse skills list` *(لم تُنفَّذ حيًا في هذا المشروع بعد)*.
2. للتثبيت داخل مشروع مستفيد، انسخ `.agents/skills/` (كل مهارة مكتفية ذاتيًا) إلى جذر المشروع المستفيد وأضف خريطة التوجيه إلى ملف `AGENTS.md` الخاص به دون حذف قواعده السابقة.
3. للتثبيت الشخصي عبر كل مشاريعك، انسخ المهارات إلى `~/.agents/skills/`.
4. خطوات التحقق المطلوبة قبل أي اعتماد: `muse skills validate <مسار المهارة>` و`muse skills inspect <skill-id>` *(لم تُثبت حيًا بعد)*، بالتوازي مع المدقق الآلي المتوفر هنا: `python3 scripts/validate.py`. انظر التفاصيل في [INSTALL.md](INSTALL.md).

## 4. المراجع والقوالب والاختبارات

- أنشئ ملف `DESIGN.md` في جذر المشروع المستفيد باستخدام [templates/DESIGN.template.md](templates/DESIGN.template.md) أو استعن بمثال [examples/demo-project/DESIGN.md](examples/demo-project/DESIGN.md).
- راجع [CATALOG.md](CATALOG.md) للتحقق من حالة كل مهارة والمصادر الأحد عشر وتراخيصها.
- راجع [GOVERNANCE.md](GOVERNANCE.md) لسياسات التطوير والحوكمة.
- راجع [tests/ACCEPTANCE-TESTS.md](tests/ACCEPTANCE-TESTS.md) و[tests/INVOCATION-TESTS.md](tests/INVOCATION-TESTS.md) لمخرجات المدقق الآلي وبروتوكول الاختبار الحي المطلوب.

## 5. الترخيص

هذا المشروع مرخّص بموجب **Apache License 2.0** القياسي الصرف — راجع [LICENSE](LICENSE). حقوق النشر (`Copyright 2026 Mohamed Issaoui`) وإسناد وتراخيص المصادر الخارجية الأحد عشر موثّقة في [NOTICE](NOTICE) وبالتفصيل في [CATALOG.md](CATALOG.md).
