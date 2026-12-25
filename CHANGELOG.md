# CHANGELOG — سجل التغييرات والإصدارات

يتبع هذا السجل ترقيم الإصدارات الدلالي (`MAJOR.MINOR.PATCH`) ويوثّق كل تغيير فعلي داخل مكتبة **SkillsHub-Muse** المخصصة لـ **Muse Code**.

> **سياسة الترقيم:** الإصدار الحالي هو **`0.1.0`** ما دامت المهارات الثماني بحالة `قيد الاختبار`. الوصول إلى الإصدار **`1.0.0`** مشروط بنجاح الاختبار الحي داخل Muse Code واعتماد المهارات رسميًا.

## [0.1.0] — 2026-12-25

### التأسيس الأولي والجودة الآلية (القائمة المغلقة: 29 ملفًا)

- **اختبار حي خارجي في بيئة وكيل خارجية (غير Muse Code) — 2026-12-25:** تثبيت المهارات الثماني ونجاح جولة تلقائية لكل مهارة في جلسة مستقلة بطلب لا يسمي المهارة، مع احترام حدود كل مهارة. دليل داعم فقط؛ تبقى المهارات `قيد الاختبار` والإصدار `0.1.0` حتى نجاح الجولات الثلاث داخل Muse Code.

#### المحتوى المعتمد
- **ملفات الجذر والترخيص والضبط (9):** `.gitignore`، `LICENSE` (Apache 2.0 القياسي الصرف)، `NOTICE`، `AGENTS.md`، `README.md`، `CATALOG.md`، `GOVERNANCE.md`، `INSTALL.md`، `CHANGELOG.md`.
- **الجودة الآلية والتكامل المستمر (2):** `scripts/validate.py`، `.github/workflows/validate.yml`.
- **مهارات Muse Code الثماني (8 مهارات / 9 ملفات):**
  - `.agents/skills/design-system/SKILL.md` مع مرجعه الداخلي `.agents/skills/design-system/references/design-md-spec.md`
  - `.agents/skills/frontend-design/SKILL.md`
  - `.agents/skills/modern-web/SKILL.md`
  - `.agents/skills/design-extraction/SKILL.md`
  - `.agents/skills/accessibility-audit/SKILL.md`
  - `.agents/skills/prompt-enhancement/SKILL.md`
  - `.agents/skills/image-prompting/SKILL.md`
  - `.agents/skills/video-prompting/SKILL.md`
- **المراجع العملية الملخصة (3):** `references/atmospheric-glass.md`، `references/google-ai-visual-identity.md`، `references/responsive-design.md`.
- **القوالب القياسية (2):** `templates/SKILL.template.md`، `templates/DESIGN.template.md`.
- **مثال الدمج التطبيقي (2):** `examples/demo-project/AGENTS.md`، `examples/demo-project/DESIGN.md`.
- **الاختبارات والتحقق (2):** `tests/INVOCATION-TESTS.md`، `tests/ACCEPTANCE-TESTS.md`.

#### سجل التعديلات والهجرات ضمن `0.1.0`
- **التحقق المصدري الأولي — 2026-12-25:** فحص 5 مصادر مكتملة وتوثيق تراخيصها، وتوحيد حالات الاعتماد على القيم الأربع المعتمدة فقط (`مرشحة`، `قيد الدراسة`، `قيد الاختبار`، `معتمدة`).
- **استكمال المصادر الستة — 2026-12-25:** تركيب وفحص المصادر الستة (`#1، #4، #5، #7، #8، #9`) وتراخيصها وإعادة صياغة قواعدها داخل المهارات المقابلة، ووضع المهارات الثماني كلها بحالة `قيد الاختبار`.
- **إعادة هيكلة الجذر — 2026-12-25:** نقل محتويات المكتبة إلى الجذر وحذف ملفات قالب البيئة وتنظيف `.gitignore` وإضافة ترخيص Apache License 2.0.
- **هجرة Muse Code — 2026-12-25:** نقل توجيه المشروع كاملًا إلى **Muse Code** (`.agents/skills/`، `~/.agents/skills/`، `AGENTS.md`).
- **حزمة إصلاحات `0.1.0` والجودة الآلية — 2026-12-25:** جعل المهارات الثماني مكتفية ذاتيًا، إضافة قاعدتي «دون تعديل أي ملف» والحد الرقمي للتباين في `design-system`، إعادة `LICENSE` لنصه القياسي الصرف وإنشاء `NOTICE` و`scripts/validate.py` و`.github/workflows/validate.yml` (القائمة المغلقة 29 ملفًا)، توسيع اختبارات عدم الاستدعاء الخاطئ، ووسم فرضيات Muse Code غير المختبرة حيًا، وخفض رقم الإصدار إلى `0.1.0` لحين نجاح الاختبار الحي والاعتماد.
