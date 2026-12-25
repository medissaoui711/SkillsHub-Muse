# CHANGELOG — سجل التغييرات والإصدارات

يتبع هذا السجل ترقيم الإصدارات الدلالي (`MAJOR.MINOR.PATCH`) ويوثّق كل تغيير فعلي داخل مكتبة **SkillsHub-Muse** المخصصة لـ **Muse Code**.

## [1.0.0] — 2026-12-25

### التأسيس الأولي (القائمة المغلقة: 26 ملفًا بعد الهجرة النهائية)

#### مضاف ومهيكل
- **ملفات الجذر التوثيقية والترخيص (8):** `.gitignore`، `LICENSE`، `AGENTS.md`، `README.md`، `CATALOG.md`، `GOVERNANCE.md`، `INSTALL.md`، `CHANGELOG.md`.
- **مهارات Muse Code الثماني (8 مهارات / 9 ملفات):**
  - `.agents/skills/design-system/SKILL.md` مع مرجعه `.agents/skills/design-system/references/design-md-spec.md`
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

#### سجل التعديلات والهجرات
- **التحقق المصدري الأولي — 2026-12-25:** فحص 5 مصادر مكتملة وتوثيق تراخيصها مع تسجيل 6 روابط مقتطعة بوضوح.
- **إصلاح — 2026-12-25:** توحيد حالات الاعتماد على القيم الأربع المعتمدة فقط (`مرشحة`، `قيد الدراسة`، `قيد الاختبار`، `معتمدة`).
- **إصلاح 2 — 2026-12-25:** استكمال تركيب وفحص المصادر الستة (`#1، #4، #5، #7، #8، #9`) وتراخيصها وإعادة صياغة قواعدها داخل المهارات المقابلة مع الإسناد الكامل، وترقية جميع المهارات الثماني إلى حالة `قيد الاختبار`.
- **حزمة الإصلاحات النهائية — 2026-12-25:** نقل محتويات المكتبة إلى الجذر وحذف ملفات قالب البيئة، وإضافة `LICENSE` (Apache 2.0 — Mohamed Issaoui) وتنظيف `.gitignore` لتصبح القائمة المغلقة 26 ملفًا.
- **هجرة Muse Code — 2026-12-25:** نقل توجيه المشروع كاملًا من المسارات والصيغ القديمة إلى **Muse Code** (`.agents/skills/`، `~/.agents/skills/`، `AGENTS.md`، `Skill recall`، الثقة بالمجلد، وأوامر `muse skills`) مع بقاء المهارات الثماني في حالة `قيد الاختبار`.
