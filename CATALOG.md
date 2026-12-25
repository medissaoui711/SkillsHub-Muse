# CATALOG — فهرس SkillsHub-Muse وتراخيص المصادر وحالات الاعتماد (`0.1.0`)

يوثّق هذا الفهرس جميع المهارات الثماني والمراجع الثلاثة والقالبين والمثال التطبيقي وملفات الجودة الآلية والاختبارات داخل **SkillsHub-Muse** (**29 ملفًا بالضبط**)، مع سجل كامل لفحص كل مصدر من المصادر الأحد عشر وتراخيصها. الإصدار الحالي **`0.1.0`**، والانتقال إلى **`1.0.0`** مشروط بنجاح الاختبار الحي واعتماد المهارات.

> **ترخيص المشروع:** يخضع محتوى هذا المستودع الأصلي لنص **Apache License 2.0** القياسي الصرف في [LICENSE](LICENSE)، وتُحفظ حقوق النشر (`Copyright 2026 Mohamed Issaoui`) وملخص إسناد المصادر في [NOTICE](NOTICE)، مع بقاء تفاصيل وتراخيص المصادر الخارجية الأحد عشر أدناه.

## 1. سجل فحص المصادر الأحد عشر المعتمدة

> **اكتمال فحص المصادر (2026-12-25):** بعد استلام أجزاء الروابط الستة (`#1، #4، #5، #7، #8، #9`) وتركيبها كاملةً، اكتمل فحص جميع المصادر الأحد عشر وتراخيصها وإعادة صياغة مبادئها دون نسخ حرفي.

| رقم | الرابط الكامل بعد التركيب | المهارة المقابلة | تاريخ الفحص | حالة الوصول | الترخيص الفعلي | كيف عولج في SkillsHub-Muse |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `https://github.com/google-gemini/demolab/tree/main/skills/gemini-frontend-design` | `frontend-design` | 2026-12-25 | متاح ومفحوص | Apache License 2.0 | أُعيدت صياغة دورة العمل الرباعية، تجنب الافتتاحيات المكررة، حد عائلتي الخطوط، `tabular-nums`، التباين `≥ 4.5:1`، ودعم `prefers-reduced-motion` |
| 2 | `https://github.com/google-labs-code/design.md` | `design-system` | 2026-12-25 | متاح ومفحوص | Apache License 2.0 | أُعيدت صياغة مبادئ تنسيق `DESIGN.md` (ترويسة YAML للرموز + شرح Markdown) في `design-system` و`design-md-spec.md` و`DESIGN.template.md` دون نسخ حرفي |
| 3 | `https://github.com/google-labs-code/design.md/blob/main/examples/atmospheric-glass/DESIGN.md` | مرجع عام | 2026-12-25 | متاح ومفحوص | Apache License 2.0 (ضمن مستودع `design.md`) | حُوّلت مبادئ الأسطح الزجاجية المتدرجة إلى ملخص عملي مستقل في `references/atmospheric-glass.md` مع حفظ الإسناد |
| 4 | `https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-design/skills/extract-design-md` | `design-extraction` | 2026-12-25 | متاح ومفحوص | Apache License 2.0 | أُعيدت صياغة مسار الاستخراج الثابت دون بناء (كشف التقنية، مسح `@theme` و`:root`، إزالة التكرار، الترجمة الدلالية إلى `DESIGN.md`) |
| 5 | `https://github.com/google-labs-code/stitch-skills/tree/main/plugins/stitch-utilities/skills/enhance-prompt` | `prompt-enhancement` | 2026-12-25 | متاح ومفحوص | Apache License 2.0 | أُعيدت صياغة مسار تحليل الفجوات، وحقن `DESIGN.md`، وترجمة مصطلحات UI/UX، وهيكل المخرج المرقّم |
| 6 | `https://github.com/GoogleChrome/modern-web-guidance` | `modern-web` | 2026-12-25 | متاح ومفحوص | Apache License 2.0 | أُعيدت صياغة مبادئ الاعتماد على قدرات الويب الأصلية وبيانات Baseline في مهارة `modern-web` مع الإسناد |
| 7 | `https://github.com/ChromeDevTools/chrome-devtools-mcp/tree/main/skills/a11y-debugging` | `accessibility-audit` | 2026-12-25 | متاح ومفحوص | Apache License 2.0 | أُعيدت صياغة منهجية شجرة الوصولية، مسح الحقول اليتيمة، أبعاد مساحات اللمس، وفحص التباين مع التمييز بين الفحص الثابت والحي |
| 8 | `https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana` | `image-prompting` | 2026-12-25 | متاح ومفحوص | حقوق نشر وشروط Google العامة (مقال مدونة دون ترخيص مفتوح للنص) | استُخلصت المبادئ المفاهيمية فقط (الوصف الطبيعي، زاوية الكاميرا والإضاءة، وبنود الثبات `Keep Clauses`) دون نسخ نصوص |
| 9 | `https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-veo-3-1` | `video-prompting` | 2026-12-25 | متاح ومفحوص | حقوق نشر وشروط Google العامة (مقال مدونة دون ترخيص مفتوح للنص) | استُخلصت المبادئ المفاهيمية فقط (الصيغة الخماسية، الصوت المتزامن، المدة `4`/`6`/`8`ث، والاستمرارية المرجعية) دون نسخ نصوص |
| 10 | `https://design.google/library/google-ai-era-visual-identity` | مرجع عام | 2026-12-25 | متاح ومفحوص | حقوق نشر وشروط Google العامة (لم يظهر تصريح إعادة نشر نصي/شعارات مفتوح) | استُخلصت الأفكار المفاهيمية فقط في `references/google-ai-visual-identity.md` دون نسخ نصي أو استخدام شعارات/علامات تجارية |
| 11 | `https://web.dev/learn/design` | مرجع عام / `modern-web` | 2026-12-25 | متاح ومفحوص | CC BY 4.0 للنصوص / Apache 2.0 لنماذج الكود | أُعيدت صياغة مبادئ التصميم المتجاوب في `references/responsive-design.md` ودُمجت قواعده مع الإسناد الكامل |

## 2. فهرس المهارات الثماني (لـ Muse Code فقط)

**الحالات المسموح بها فقط:** `مرشحة`، `قيد الدراسة`، `قيد الاختبار`، `معتمدة`.
لا تُمنح حالة `معتمدة` لأي مهارة قبل اجتياز اختبار التشغيل الحي داخل **Muse Code** (`muse skills list`، `muse skills validate`، والجولات الثلاث في `tests/INVOCATION-TESTS.md`)، ولذلك فأقصى حالة حالية لجميع المهارات الثماني بعد اكتمال فحص مصادرها هي `قيد الاختبار`.

| المهارة | المسار | الأمر اليدوي | المصادر المرتبطة | الفحص الهيكلي | فحص المصدر الأساسي | الحالة |
| --- | --- | --- | --- | --- | --- | --- |
| `design-system` | `.agents/skills/design-system/SKILL.md` | `/design-system` | #2 (Apache 2.0) | ناجح | مفحوص (2026-12-25) | `قيد الاختبار` |
| `frontend-design` | `.agents/skills/frontend-design/SKILL.md` | `/frontend-design` | #1 (Apache 2.0) + #2 و#11 | ناجح | مفحوص (2026-12-25) | `قيد الاختبار` |
| `modern-web` | `.agents/skills/modern-web/SKILL.md` | `/modern-web` | #6 (Apache 2.0) + #11 (CC BY 4.0) | ناجح | مفحوص (2026-12-25) | `قيد الاختبار` |
| `design-extraction` | `.agents/skills/design-extraction/SKILL.md` | `/design-extraction` | #4 (Apache 2.0) + #2 | ناجح | مفحوص (2026-12-25) | `قيد الاختبار` |
| `accessibility-audit` | `.agents/skills/accessibility-audit/SKILL.md` | `/accessibility-audit` | #7 (Apache 2.0) | ناجح | مفحوص (2026-12-25) | `قيد الاختبار` |
| `prompt-enhancement` | `.agents/skills/prompt-enhancement/SKILL.md` | `/prompt-enhancement` | #5 (Apache 2.0) | ناجح | مفحوص (2026-12-25) | `قيد الاختبار` |
| `image-prompting` | `.agents/skills/image-prompting/SKILL.md` | `/image-prompting` | #8 (شروط Google العامة — مفاهيمي) | ناجح | مفحوص (2026-12-25) | `قيد الاختبار` |
| `video-prompting` | `.agents/skills/video-prompting/SKILL.md` | `/video-prompting` | #9 (شروط Google العامة — مفاهيمي) | ناجح | مفحوص (2026-12-25) | `قيد الاختبار` |

## 3. فهرس المراجع الداخلية والقوالب والمثال والاختبارات

| النوع | المسار | المصدر/المرجع | الحالة |
| --- | --- | --- | --- |
| مرجع مهارة | `.agents/skills/design-system/references/design-md-spec.md` | #2 (`google-labs-code/design.md` — Apache 2.0) | ناجح وموثق |
| مرجع عام | `references/atmospheric-glass.md` | #3 (`atmospheric-glass/DESIGN.md` — Apache 2.0) | ناجح وموثق |
| مرجع عام | `references/google-ai-visual-identity.md` | #10 (`design.google` — إسناد مفاهيمي دون نسخ نصوص أو شعارات) | ناجح وموثق مع تقييد العلامة التجارية |
| مرجع عام | `references/responsive-design.md` | #11 (`web.dev/learn/design` — CC BY 4.0 / Apache 2.0) | ناجح وموثق |
| قالب | `templates/SKILL.template.md` | معيار SkillsHub-Muse لـ Muse Code | جاهز ومطابق |
| قالب | `templates/DESIGN.template.md` | #2 (`google-labs-code/design.md` — Apache 2.0) | جاهز ومطابق |
| مثال | `examples/demo-project/AGENTS.md` | نموذج دمج خريطة التوجيه | ناجح ومطابق |
| مثال | `examples/demo-project/DESIGN.md` | هوية تجريبية عربية RTL («مدار المعرفة») | ناجح ومطابق |
| اختبار | `tests/INVOCATION-TESTS.md` | مصفوفة الاستدعاء وعدم التفعيل الخاطئ للمهارات الثماني | منفذ توثيقيًا (التشغيل الحي داخل Muse Code معلق) |
| اختبار | `tests/ACCEPTANCE-TESTS.md` | نتائج القبول ومخرجات المدقق الآلي | منفذ ومسجلة نتائجه |
| إشعار حقوق | `NOTICE` | حقوق النشر (`Copyright 2026 Mohamed Issaoui`) وإسناد المصادر الأحد عشر | مكتمل |
| مدقق آلي | `scripts/validate.py` | فحص آلي بلا تبعيات خارجية (مكتبة Python القياسية فقط) | مكتمل ومُشغَّل |
| تكامل مستمر | `.github/workflows/validate.yml` | تشغيل `python3 scripts/validate.py` عند الدفع وطلبات السحب | مكتمل |

## 4. سياسة الإسناد وعدم النسخ

- كل محتوى مأخوذ من مصادر مرخصة بـ **Apache 2.0** أو **CC BY 4.0** جرت إعادة صياغته بأسلوب SkillsHub-Muse مع الإسناد الصريح للمصدر والترخيص.
- المحتوى المشار إليه في `design.google` ومقالات Google Cloud Blog (`#8`، `#9`، `#10`) اقتُصر على استخلاص المبادئ المفاهيمية العامة دون نسخ نصوص أو استعمال أي شعارات أو علامات تجارية مملوكة لـ Google.
- **حالة فحص المصادر (2026-12-25):** اكتمل فحص وتوثيق جميع المصادر الأحد عشر كاملةً، ولا توجد روابط معلّقة أو ناقصة.
