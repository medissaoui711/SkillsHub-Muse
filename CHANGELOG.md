# CHANGELOG — سجل التغييرات والإصدارات

يتبع هذا السجل ترقيم الإصدارات الدلالي (`MAJOR.MINOR.PATCH`) ويوثّق كل تغيير فعلي داخل مكتبة **SkillsHub** المخصصة لـ **Muse**.

## [1.0.0] — 2026-12-25

### التأسيس الأولي (القائمة المغلقة: 24 ملفًا)

#### مضاف
- **ملفات الجذر التوثيقية (6):** `CLAUDE.md`، `README.md`، `CATALOG.md`، `GOVERNANCE.md`، `INSTALL.md`، `CHANGELOG.md`.
- **مهارات Muse الثماني (8 مهارات / 9 ملفات):**
  - `.claude/skills/design-system/SKILL.md` مع مرجعه `.claude/skills/design-system/references/design-md-spec.md`
  - `.claude/skills/frontend-design/SKILL.md`
  - `.claude/skills/modern-web/SKILL.md`
  - `.claude/skills/design-extraction/SKILL.md`
  - `.claude/skills/accessibility-audit/SKILL.md`
  - `.claude/skills/prompt-enhancement/SKILL.md`
  - `.claude/skills/image-prompting/SKILL.md`
  - `.claude/skills/video-prompting/SKILL.md`
- **المراجع العملية الملخصة (3):**
  - `references/atmospheric-glass.md`
  - `references/google-ai-visual-identity.md`
  - `references/responsive-design.md`
- **القوالب القياسية (2):**
  - `templates/SKILL.template.md`
  - `templates/DESIGN.template.md`
- **مثال الدمج التطبيقي (2):**
  - `examples/demo-project/CLAUDE.md`
  - `examples/demo-project/DESIGN.md`
- **الاختبارات والتحقق (2):**
  - `tests/INVOCATION-TESTS.md`
  - `tests/ACCEPTANCE-TESTS.md`

#### فحص المصادر والقيود المسجلة
- جرى التحقق من تراخيص 5 روابط رسمية مكتملة من أصل 11 رابطًا في التكليف (`design.md`، `atmospheric-glass/DESIGN.md`، `modern-web-guidance`، `design.google`، `web.dev/learn/design`) وإعادة صياغة مبادئها مع الإسناد الكامل.
- سُجّلت الروابط الستة الأخرى (#1، #4، #5، #7، #8، #9) كروابط مقتطعة `[STRIPPED ... bytes]` دون تخمين محتواها أو تراخيصها، وانعكس ذلك بوضوح على حالة الاعتماد في `CATALOG.md`.
- نُفِّذ التحقق الهيكلي الثابت (عدّ الملفات، Frontmatter، الأقسام السبعة، خريطة الاستدعاء، الروابط الداخلية، عدم وجود عبارات مؤجلة) وسُجّلت نتائجه كاملةً في `tests/ACCEPTANCE-TESTS.md`.
- بقي التشغيل الحي داخل جلسة Muse فعلية متطلبًا مفتوحًا قبل ترقية أي مهارة إلى حالة `معتمدة`.
- **إصلاح 2026-12-25:** توحيد حالات الاعتماد على القيم الأربع المعتمدة فقط (`مرشحة`، `قيد الدراسة`، `قيد الاختبار`، `معتمدة`) مع إبقاء المهارات الست ذات الروابط المقتطعة (#1، #4، #5، #7، #8، #9) بما فيها `frontend-design` في حالة `قيد الدراسة` وإعادة فحص المصادر والقبول الهيكلي.
- **إصلاح 2 — 2026-12-25:** استكمال تركيب وفحص المصادر الستة (`#1، #4، #5، #7، #8، #9`) وتراخيصها وإعادة صياغة قواعدها داخل المهارات المقابلة مع الإسناد الكامل، وترقية جميع المهارات الثماني إلى حالة `قيد الاختبار` بانتظار التشغيل الحي في Muse.
- **حزمة الإصلاحات النهائية — 2026-12-25:** نقل محتويات المكتبة إلى الجذر وحذف ملفات قالب البيئة، وإضافة `LICENSE` (Apache 2.0 — Mohamed Issaoui) وتنظيف `.gitignore` لتصبح القائمة المغلقة 26 ملفًا مع تصحيح المسارات وإعادة التحقق النهائي.
