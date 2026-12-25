# INSTALL — دليل التثبيت والاستعمال في Muse Code

يشرح هذا الدليل خطوة بخطوة طريقة استعمال وتثبيت مكتبة **SkillsHub-Muse** داخل **Muse Code**، وفق المسار الرسمي `.agents/skills/` والمسار الشخصي `~/.agents/skills/`، دون إضافة حزم أو أدوات خارجية.

## 1. الاستعمال داخل المستودع نفسه

1. افتح **Muse Code** في جذر مستودع **SkillsHub-Muse** مباشرةً.
2. **امنح الثقة بمجلد المشروع (Folder Trust)** عندما يطلبها Muse Code؛ لأن قواعد `AGENTS.md` والمهارات المحلية لا تُحمّل قبل الثقة بالمجلد.
3. تحقّق من اكتشاف المهارات بالأمر التالي:

```bash
muse skills list
```

4. ظهور المهارات الثماني (`design-system`، `frontend-design`، `modern-web`، `design-extraction`، `accessibility-audit`، `prompt-enhancement`، `image-prompting`، `video-prompting`) في ناتج الأمر هو **دليل الاكتشاف الفعلي** داخل Muse Code.

## 2. التثبيت في مشروع مستفيد

1. انسخ مجلد `.agents/skills/` كاملًا من جذر **SkillsHub-Muse** إلى جذر المشروع المستفيد (مع عدم استبدال أي مهارات خاصة موجودة مسبقًا فيه):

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

3. إذا أردت المراجع العملية محليًا، انسخ مجلد `references/` من جذر المستودع إلى المشروع المستفيد.
4. انسخ [templates/DESIGN.template.md](templates/DESIGN.template.md) إلى جذر المشروع المستفيد باسم `DESIGN.md` وعبّئ قيم الهوية الفعلية (انظر المثال المكتمل في [examples/demo-project/AGENTS.md](examples/demo-project/AGENTS.md) و[examples/demo-project/DESIGN.md](examples/demo-project/DESIGN.md)).
5. افتح Muse Code في جذر المشروع المستفيد، وامنح الثقة للمجلد، ثم شغّل `muse skills list` للتأكد من ظهور المهارات.

## 3. التثبيت الشخصي (لكل مشاريع المستخدم)

لإتاحة مهارات **SkillsHub-Muse** في جميع مشاريعك دون نسخها لكل مستودع، انسخ محتويات `.agents/skills/` إلى المسار الشخصي:

```text
~/.agents/skills/
```

عند اجتماع مهارة محلية داخل `.agents/skills/` مع مهارة شخصية داخل `~/.agents/skills/`، يظل المسار الرسمي في جذر المستودع هو المرجع الأوضح لقواعد ذلك المشروع، مع التزام Muse Code بترتيب الأولوية المذكور في `AGENTS.md`.

## 4. التحقق من أي مهارة قبل اعتمادها

قبل ترقية أي مهارة أو دمج تعديل جديد عليها داخل Muse Code، تحقّق من صلاحية بنيتها ثم افحص بياناتها:

```bash
muse skills validate .agents/skills/<اسم-المهارة>
muse skills inspect <skill-id>
```

استخدم `muse skills validate` للتحقق من سلامة Frontmatter والمسارات والهيكل، واستخدم `muse skills inspect <skill-id>` لمراجعة التعريف والوصف ومصدر الاكتشاف كما يراه Muse Code فعليًا.

## 5. الاستدعاء (تلقائي ويدوي)

- **الاستدعاء التلقائي:** يكتشف Muse Code المهارات من `.agents/skills/` و`~/.agents/skills/`، ويعمل مراقب **Skill recall** على إبراز المهارة المنطبقة استنادًا إلى حقل `description` وكلمات التفعيل وحدود عدم الاستدعاء في الترويسة.
- **الاستدعاء اليدوي:** يمكن فرض تفعيل أي مهارة مباشرةً داخل الجلسة بصيغة `/اسم-المهارة` (مثل `/frontend-design` أو `/accessibility-audit`).
- لاختبار الاستدعاء الفعلي ومنع التفعيل الخاطئ، اتبع الجولات الثلاث الموثّقة في [tests/INVOCATION-TESTS.md](tests/INVOCATION-TESTS.md).
