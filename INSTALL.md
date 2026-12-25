# INSTALL — دليل التثبيت وخطوات التحقق المطلوبة في Muse Code (`0.1.0`)

يشرح هذا الدليل خطوات استعمال وتثبيت مكتبة **SkillsHub-Muse** داخل **Muse Code**، وفق المسار الرسمي `.agents/skills/` والمسار الشخصي `~/.agents/skills/`، دون إضافة حزم أو أدوات خارجية.

> **وسم الفرضيات غير المختبرة حيًا:** الأوامر والآليات المذكورة أدناه (`muse skills list`، `muse skills validate`، `muse skills inspect`، مراقب **Skill recall**، وشرط **الثقة بمجلد المشروع**) هي **خطوات تحقق مطلوبة لم تُثبت حيًا بعد في هذا المشروع**، وليست وقائع تشغيل منجزة.

## 1. الاستعمال والتحقق المطلوب داخل المستودع نفسه

1. افتح **Muse Code** في جذر مستودع **SkillsHub-Muse** مباشرةً.
2. يُتوقّع أن يطلب Muse Code **الثقة بمجلد المشروع (Folder Trust)** قبل تحميل قواعد `AGENTS.md` والمهارات المحلية؛ تحقّق من ذلك أثناء الجلسة الحية.
3. شغّل أمر التحقق التالي للتثبت من اكتشاف المهارات *(لم يُنفَّذ حيًا في هذا المشروع بعد)*:

```bash
muse skills list
```

4. يُعد ظهور المهارات الثماني (`design-system`، `frontend-design`، `modern-web`، `design-extraction`، `accessibility-audit`، `prompt-enhancement`، `image-prompting`، `video-prompting`) في ناتج الأمر شرطًا للاعتراف بالاكتشاف الحي.

## 2. التثبيت في مشروع مستفيد

كل مهارة داخل `.agents/skills/` **مكتفية ذاتيًا بالكامل** (لا روابط تخرج من مجلدها)، لذا يمكن نسخ المكتبة كاملةً أو نسخ مهارة واحدة منفردة دون روابط مكسورة:

1. انسخ مجلد `.agents/skills/` كاملًا (أو مجلد مهارة محددة) من جذر **SkillsHub-Muse** إلى جذر المشروع المستفيد دون استبدال مهارات خاصة موجودة مسبقًا:

```text
المشروع-المستفيد/
└── .agents/
    └── skills/
        ├── design-system/
        │   ├── SKILL.md
        │   └── references/design-md-spec.md
        ├── frontend-design/
        │   └── SKILL.md
        ├── modern-web/
        │   └── SKILL.md
        ├── design-extraction/
        │   └── SKILL.md
        ├── accessibility-audit/
        │   └── SKILL.md
        ├── prompt-enhancement/
        │   └── SKILL.md
        ├── image-prompting/
        │   └── SKILL.md
        └── video-prompting/
            └── SKILL.md
```

2. افتح ملف `AGENTS.md` في جذر المشروع المستفيد (أو أنشئه إن لم يوجد)، ثم **أضف خريطة الاستدعاء التالية في نهايته دون حذف أو تعديل قواعد المشروع السابقة**:

```markdown
## تكامل SkillsHub-Muse (Muse Code)

- عند إنشاء أو تعديل هوية بصرية أو ألوان أو خطوط: استدعِ `design-system` (`/design-system`).
- عند تصميم أو إعادة تصميم واجهة أو صفحة: استدعِ `frontend-design` (`/frontend-design`) بشرط قراءة `DESIGN.md` الخاص بهذا المشروع أولًا.
- عند العمل على CSS أو أنيميشن أو توافق متصفحات: استدعِ `modern-web` (`/modern-web`).
- عند استخراج هوية بصرية من كود أو مشروع قائم: استدعِ `design-extraction` (`/design-extraction`).
- عند فحص تباين الألوان أو التنقل بلوحة المفاتيح أو قارئ الشاشة: استدعِ `accessibility-audit` (`/accessibility-audit`).
- عند تحسين فكرة غامضة إلى برومبت تصميم: استدعِ `prompt-enhancement` (`/prompt-enhancement`).
- عند كتابة برومبت صورة: استدعِ `image-prompting` (`/image-prompting`).
- عند كتابة برومبت فيديو: استدعِ `video-prompting` (`/video-prompting`).

### ترتيب الأولوية عند التعارض
1. تعليمات هذا المشروع المستفيد في `AGENTS.md`.
2. ملف `DESIGN.md` الخاص بهذا المشروع المستفيد.
3. المهارة المتخصصة من `.agents/skills/` (أو `~/.agents/skills/`).
4. المهارة العامة والمراجع المساندة.

### قاعدة اللغة والاتجاه
تُلتزم جميع مخرجات التصميم والواجهات العربية باتجاه `RTL` والخصائص المنطقية في CSS ما لم تنص تعليمات المشروع أو `DESIGN.md` على خلاف ذلك.
```

3. عند الرغبة في المراجع العامة الإضافية داخل المشروع المستفيد، انسخ مجلد `references/` من جذر المستودع (علمًا أن القواعد الجوهرية اللازمة لكل مهارة مضمَّنة أصلًا داخل مجلدها).
4. انسخ [templates/DESIGN.template.md](templates/DESIGN.template.md) إلى جذر المشروع المستفيد باسم `DESIGN.md` وعبّئ قيم الهوية الفعلية مع نسب التباين المحسوبة (انظر المثال في [examples/demo-project/AGENTS.md](examples/demo-project/AGENTS.md) و[examples/demo-project/DESIGN.md](examples/demo-project/DESIGN.md)).
5. افتح Muse Code في جذر المشروع المستفيد، وتحقّق من الثقة بالمجلد، ثم شغّل `muse skills list` *(خطوة تحقق مطلوبة لم تُثبت حيًا بعد)*.

## 3. التثبيت الشخصي (لكل مشاريع المستخدم)

لإتاحة مهارات **SkillsHub-Muse** في جميع مشاريعك دون نسخها لكل مستودع، انسخ محتويات `.agents/skills/` إلى المسار الشخصي:

```text
~/.agents/skills/
```

تحقّق أثناء الاختبار الحي من أولوية المهارة المحلية داخل `.agents/skills/` مقارنةً بالنسخة الشخصية في `~/.agents/skills/`.

## 4. التحقق الآلي والحي من أي مهارة قبل اعتمادها

- **التحقق الهيكلي الآلي (متاح ويعمل داخل المستودع):**

```bash
python3 scripts/validate.py
```

- **خطوات التحقق المطلوبة داخل Muse Code (لم تُنفَّذ حيًا في هذا المشروع بعد):**

```bash
muse skills validate .agents/skills/<اسم-المهارة>
muse skills inspect <skill-id>
```

## 5. الاستدعاء (تلقائي ويدوي — قيد الاختبار الحي)

- **الاستدعاء التلقائي:** يُفترض أن يكتشف Muse Code المهارات من `.agents/skills/` و`~/.agents/skills/`، وأن يُبرز مراقب **Skill recall** المهارة المنطبقة استنادًا إلى `description` وكلمات التفعيل وحدود عدم الاستدعاء *(آلية مطلوبة التحقق حيًا، لم تُثبت بعد في هذا المشروع)*.
- **الاستدعاء اليدوي:** صيغة `/اسم-المهارة` (مثل `/frontend-design` أو `/design-system`).
- لتنفيذ الاختبار الحي الكامل، اتبع الجولات الثلاث في [tests/INVOCATION-TESTS.md](tests/INVOCATION-TESTS.md).
