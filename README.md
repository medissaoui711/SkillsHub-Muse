# SkillsHub — مكتبة المهارات المركزية لـ Muse

**SkillsHub** هي مكتبة مهارات مركزية موثَّقة ومخصصة لوكيل **Muse** فقط. تجمع مهارات التصميم، الواجهات الأمامية، الويب الحديث، استخراج الهويات البصرية، إمكانية الوصول، وصياغة البرومبتات داخل مستودع واحد منظم، بحيث يمكن استدعاؤها تلقائيًا أو يدويًا داخل أي مشروع مستفيد دون تكرار التعليمات أو فقدان الاتساق.

> **تنبيه نطاق:** هذا المشروع مكتبة مهارات وتوثيق واختبارات فقط. لا يتضمن موقعًا أو تطبيقًا ولا حزمًا برمجية خارجية، ولا يدعم أي وكيل غير **Muse**.

## 1. قائمة الملفات المغلقة (26 ملفًا)

يحتوي المستودع في جذره على 26 ملفًا بالضبط، مرتبة كما يلي:

1. `.gitignore` — قواعد تجاهل `.DS_Store` وملفات المحررات المؤقتة فقط.
2. `LICENSE` — ترخيص Apache License 2.0 الكامل للمشروع (`Copyright 2026 Mohamed Issaoui`).
3. `CLAUDE.md` — تعليمات التوجيه الإلزامية وحسم التعارض.
4. `README.md` — التعريف العام وطريقة الاستدعاء والهيكل والترخيص.
5. `CATALOG.md` — فهرس المهارات والمراجع وتراخيص المصادر وحالات الاختبار.
6. `GOVERNANCE.md` — سياسة الإضافة والتعديل والترخيص والاعتماد.
7. `INSTALL.md` — خطوات التثبيت داخل أي مشروع مستفيد جديد.
8. `CHANGELOG.md` — سجل الإصدارات والتغييرات.
9. `.claude/skills/design-system/SKILL.md` — مهارة بناء وتعديل أنظمة التصميم و`DESIGN.md`.
10. `.claude/skills/design-system/references/design-md-spec.md` — المرجع التفصيلي لمواصفة `DESIGN.md`.
11. `.claude/skills/frontend-design/SKILL.md` — مهارة تصميم وتنفيذ الواجهات والصفحات.
12. `.claude/skills/modern-web/SKILL.md` — مهارة CSS والأنيميشن والتوافق الحديث.
13. `.claude/skills/design-extraction/SKILL.md` — مهارة استخراج الهوية البصرية من مشاريع قائمة.
14. `.claude/skills/accessibility-audit/SKILL.md` — مهارة تدقيق إمكانية الوصول والتباين والكيبورد وقارئ الشاشة.
15. `.claude/skills/prompt-enhancement/SKILL.md` — مهارة تحويل الأفكار الغامضة إلى برومبتات تصميم واضحة.
16. `.claude/skills/image-prompting/SKILL.md` — مهارة صياغة برومبتات الصور الثابتة.
17. `.claude/skills/video-prompting/SKILL.md` — مهارة صياغة برومبتات الفيديو والمشاهد المتحركة.
18. `references/atmospheric-glass.md` — ملخص عملي لمرجع الأسطح الزجاجية المتدرجة.
19. `references/google-ai-visual-identity.md` — ملخص عملي لمرجع الهوية البصرية في عصر الذكاء الاصطناعي.
20. `references/responsive-design.md` — ملخص عملي لمرجع التصميم المتجاوب.
21. `templates/SKILL.template.md` — قالب قياسي لإنشاء مهارة Muse جديدة.
22. `templates/DESIGN.template.md` — قالب قياسي لإنشاء ملف `DESIGN.md` جديد.
23. `examples/demo-project/CLAUDE.md` — مثال دمج خريطة الاستدعاء داخل مشروع مستفيد.
24. `examples/demo-project/DESIGN.md` — مثال هوية بصرية مكتملة العناصر (مدار المعرفة — منصة تجريبية عربية RTL).
25. `tests/INVOCATION-TESTS.md` — اختبارات الاستدعاء التلقائي واليدوي وعدم التفعيل الخاطئ.
26. `tests/ACCEPTANCE-TESTS.md` — اختبارات القبول والتحقق الهيكلي والفني المسجلة نتائجها.

## 2. آليات الاستدعاء في Muse

تدعم مكتبة SkillsHub طريقتين للاستدعاء داخل أي مشروع مستفيد بعد تثبيتها وفق [INSTALL.md](INSTALL.md):

### أ. الاستدعاء التلقائي (عبر `description`)

يقرأ Muse حقل `description` في الترويسة (Frontmatter) لكل مهارة، ويطابقه مع نية طلب المستخدم وكلمات التفعيل وحدود عدم الاستدعاء، ثم يطبّق خريطة التوجيه الموجودة في [CLAUDE.md](CLAUDE.md).

**مثال استدعاء تلقائي:**
- طلب المستخدم: *«أنشئ صفحة هبوط عربية لعرض باقات اشتراك سحابية مع الالتزام بهوية المشروع»*
- النتيجة المتوقعة: يفعّل Muse مهارة [frontend-design](.claude/skills/frontend-design/SKILL.md) تلقائيًا، ويبدأ بقراءة `DESIGN.md` الخاص بالمشروع المستفيد قبل اقتراح التخطيط أو كتابة الواجهة، مع فرض اتجاه `RTL` والخصائص المنطقية.

### ب. الاستدعاء اليدوي (بصيغة `/اسم-المهارة`)

يمكن للمستخدم فرض استدعاء أي مهارة مباشرة باستخدام الأمر المبدوء بشرطة مائلة:

| المهارة | أمر الاستدعاء اليدوي | مثال استعمال مباشر | الحالة الحالية |
| --- | --- | --- | --- |
| `design-system` | `/design-system` | `/design-system أنشئ ملف DESIGN.md لمنصة تعليمية عربية بألوان هادئة وخط واضح` | `قيد الاختبار` |
| `frontend-design` | `/frontend-design` | `/frontend-design صمم لوحة متابعة طلبات متوافقة مع RTL وبناءً على DESIGN.md` | `قيد الاختبار` |
| `modern-web` | `/modern-web` | `/modern-web استبدل حوار JavaScript المخصص بعنصر dialog مع انتقال ناعم` | `قيد الاختبار` |
| `design-extraction` | `/design-extraction` | `/design-extraction استخرج الألوان والخطوط والمسافات من ملفات CSS الحالية إلى مسودة DESIGN.md` | `قيد الاختبار` |
| `accessibility-audit` | `/accessibility-audit` | `/accessibility-audit افحص تباين الألوان والتنقل بالكيبورد في نموذج تسجيل الدخول` | `قيد الاختبار` |
| `prompt-enhancement` | `/prompt-enhancement` | `/prompt-enhancement حوّل فكرة "تطبيق حجوزات أنيق وسريع" إلى برومبت تصميم تفصيلي` | `قيد الاختبار` |
| `image-prompting` | `/image-prompting` | `/image-prompting اكتب برومبت صورة افتتاحية لمجلة تقنية بضوء طبيعي وألوان متزنة` | `قيد الاختبار` |
| `video-prompting` | `/video-prompting` | `/video-prompting اكتب برومبت فيديو تعريفي مدته 6 ثوانٍ لإطلاق منتج رقمي` | `قيد الاختبار` |

> **الحالات المسموحة فقط:** `مرشحة`، `قيد الدراسة`، `قيد الاختبار`، `معتمدة`. لا توجد أي مهارة بحالة `معتمدة` حاليًا لأن اختبار التشغيل الحي داخل Muse معلق ولم يُنفذ بعد.

## 3. التثبيت والبدء السريع

1. انسخ مجلد `.claude/skills/` من جذر هذا المستودع إلى جذر المشروع المستفيد، وأضف خريطة التوجيه إلى `CLAUDE.md` الخاص به دون حذف تعليماته السابقة — انظر الخطوات الكاملة في [INSTALL.md](INSTALL.md).
2. أنشئ ملف `DESIGN.md` في جذر المشروع المستفيد باستخدام [templates/DESIGN.template.md](templates/DESIGN.template.md) أو استعن بمثال [examples/demo-project/DESIGN.md](examples/demo-project/DESIGN.md).
3. راجع [CATALOG.md](CATALOG.md) للتحقق من حالة كل مهارة والمصادر وتراخيصها.
4. راجع [tests/ACCEPTANCE-TESTS.md](tests/ACCEPTANCE-TESTS.md) و[tests/INVOCATION-TESTS.md](tests/INVOCATION-TESTS.md) للاطلاع على نتائج الفحص الفعلي.

## 4. الترخيص

هذا المشروع مرخّص بموجب **Apache License 2.0** — حقوق النشر © 2026 **Mohamed Issaoui**. راجع نص الترخيص الكامل في [LICENSE](LICENSE)، مع بقاء إسناد وتراخيص المصادر الخارجية الأحد عشر محفوظة كما هي موثّقة في [CATALOG.md](CATALOG.md).
