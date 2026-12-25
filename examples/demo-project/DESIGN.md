---
name: "مدار المعرفة (مثال تجريبي)"
description: "هوية بصرية ورقية هادئة لمنصة عربية لتنظيم الملاحظات والمراجع البحثية — مثال إثبات تكامل فقط."
direction: "rtl"
language: "ar"

colors:
  primary: "#1B4353"
  on-primary: "#FFFFFF"
  secondary: "#4D6D7A"
  on-secondary: "#FFFFFF"
  accent: "#9B4E1A"
  on-accent: "#FFFFFF"
  background: "#F8F7F4"
  surface: "#FFFFFF"
  surface-muted: "#EFECE6"
  border: "#DDD7CC"
  text-primary: "#1A1F24"
  text-secondary: "#525C66"
  success: "#236B46"
  warning: "#995C0A"
  error: "#A62626"

typography:
  display:
    fontFamily: "IBM Plex Sans Arabic, system-ui, sans-serif"
    fontSize: "2rem"
    fontWeight: 700
    lineHeight: 1.3
  heading:
    fontFamily: "IBM Plex Sans Arabic, system-ui, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: "IBM Plex Sans Arabic, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.75
  label:
    fontFamily: "IBM Plex Sans Arabic, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.45
  mono:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: "0.875rem"
    fontWeight: 400
    lineHeight: 1.6

spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  2xl: "48px"

rounded:
  sm: "6px"
  md: "10px"
  lg: "14px"
  full: "9999px"

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    paddingInline: "18px"
    paddingBlock: "10px"
  button-primary-hover:
    backgroundColor: "#143340"
  button-primary-disabled:
    backgroundColor: "{colors.border}"
    textColor: "{colors.text-secondary}"
  reference-card:
    backgroundColor: "{colors.surface}"
    borderColor: "{colors.border}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  search-input:
    backgroundColor: "{colors.surface}"
    borderColor: "{colors.border}"
    textColor: "{colors.text-primary}"
    rounded: "{rounded.md}"
    paddingInline: "14px"
    paddingBlock: "10px"
  tag-topic:
    backgroundColor: "{colors.surface-muted}"
    textColor: "{colors.secondary}"
    rounded: "{rounded.full}"
    paddingInline: "12px"
    paddingBlock: "4px"
---

# DESIGN.md — مدار المعرفة (هوية تجريبية)

> **غرض الملف:** مثال إثبات متكامل يُظهر كيف يقرأ **Muse Code** ملف `DESIGN.md` قبل تصميم أي واجهة عربية. هذا المشروع تجريبي ولا يضم تطبيقًا فعليًا.

## 1. الاتجاه العام والنبرة البصرية

- **الطابع:** مكتبي، دافئ، قليل الضوضاء البصرية، يُعلي راحة العين في جلسات القراءة والبحث الطويلة.
- **اللغة والاتجاه:** العربية هي اللغة الأساسية (`lang="ar"`، `dir="rtl"`). المراجع الأجنبية والأرقام البرمجية ومعرّفات DOI تُعرض داخل نطاق `dir="ltr"` مع الحفاظ على محاذاة السياق العربي.
- **الخصائص المنطقية:** يُشترط استخدام `margin-inline` و`padding-inline` و`border-inline-start` و`text-align: start` في كل الأنماط.

## 2. الألوان ومبررات الاستخدام

- **الأساسي (`#1B4353` — أزرق نفطي داكن):** للأفعال الرئيسية (مثل «إضافة مرجع» و«حفظ») والعناوين التفاعلية المهمة. يمنح جدية وهدوءًا دون حدّة الأسود الصريح.
- **الثانوي (`#4D6D7A`):** للوسوم والمعلومات الوصفية والأزرار الثانوية.
- **التأكيد (`#9B4E1A` — نحاسي داكن):** لتمييز الإشارات المرجعية النشطة أو تنبيهات التحديد المهمة فقط؛ لا يُستخدم كخلفية لمساحات نصية واسعة.
- **الخلفيات الورقية (`#F8F7F4`، `#FFFFFF`، `#EFECE6`):** خلفية دافئة تقلّل وهج الشاشة وتفصل البطاقات المصمتة بوضوح.

## 3. الطباعة العربية واللاتينية

- **العائلة الأساسية:** `IBM Plex Sans Arabic` لوضوحها في الأحجام الصغيرة والمتوسطة، مع بديل نظام آمن.
- **ارتفاع السطر:** `1.75` لنصوص المتن والملاحظات لإتاحة مساحة تنفس مريحة للحروف العربية.
- **المحتوى التقني:** `JetBrains Mono` للشيفرات ومعرّفات المراجع القصيرة فقط.

## 4. التخطيط والمسافات والشبكة

- **إيقاع المسافات:** مضاعفات `4px`/`8px` حصريًا.
- **عرض القراءة:** يُحدّد عمود القراءة الأساسي بحد أقصى `72ch`، ولوحة الفهرسة بحد أقصى `1280px`.
- **الاستجابة:** يتحول التخطيط الجانبي إلى درج/قائمة سفلية أو علوية منظمة على الشاشات الصغيرة دون تمرير أفقي، وتُبنى بطاقات المراجع بـ `@container` لتتلاءم مع عرض القائمة أو الشبكة.

## 5. المكونات والحالات التفاعلية

- لجميع الأزرار وحقول البحث حالات صريحة: الافتراضي، التحويم (`hover`)، التركيز المرئي (`focus-visible` بإطار `2px` من `colors.primary` أو `colors.accent`)، والتعطيل (`disabled`).
- تُستخدم أسطح مصمتة بحدود `1px` رفيعة (`colors.border`) بدل الظلال الثقيلة أو الأسطح الزجاجية المضبّبة.

## 6. الممنوعات البصرية

- يُمنع استخدام الأسطح الزجاجية (`backdrop-filter: blur`) على بطاقات القراءة أو خلف النصوص البحثية.
- يُمنع استخدام أكثر من لون تأكيد واحد داخل البطاقة أو الشاشة الواحدة.
- يُمنع إدخال ألوان أو مقاسات خطوط خارج رموز YAML أعلاه.
- يُمنع فرض المحاذاة إلى اليسار (`text-align: left`) على المحتوى العربي أو عكس أسهم التنقل في `RTL`.
