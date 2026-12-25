---
name: "اسم المشروع"
description: "وصف مختصر للهوية البصرية ونبرة التصميم والجمهور المستهدف."
direction: "rtl"
language: "ar"

colors:
  primary: "#0F3D5E"
  on-primary: "#FFFFFF"
  secondary: "#2E6F7E"
  on-secondary: "#FFFFFF"
  accent: "#A85118"
  on-accent: "#FFFFFF"
  background: "#F7F9FA"
  surface: "#FFFFFF"
  surface-muted: "#EEF2F5"
  border: "#D5DFE6"
  text-primary: "#13222E"
  text-secondary: "#4A5D6B"
  success: "#1E7A4C"
  warning: "#A66308"
  error: "#B42318"

typography:
  display:
    fontFamily: "IBM Plex Sans Arabic, system-ui, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 700
    lineHeight: 1.25
  heading:
    fontFamily: "IBM Plex Sans Arabic, system-ui, sans-serif"
    fontSize: "1.5rem"
    fontWeight: 600
    lineHeight: 1.35
  body:
    fontFamily: "IBM Plex Sans Arabic, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.7
  label:
    fontFamily: "IBM Plex Sans Arabic, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.4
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
  lg: "16px"
  full: "9999px"

components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    rounded: "{rounded.md}"
    paddingInline: "20px"
    paddingBlock: "10px"
  button-primary-hover:
    backgroundColor: "#0B2E47"
  card-default:
    backgroundColor: "{colors.surface}"
    borderColor: "{colors.border}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  input-default:
    backgroundColor: "{colors.surface}"
    borderColor: "{colors.border}"
    textColor: "{colors.text-primary}"
    rounded: "{rounded.sm}"
    paddingInline: "12px"
    paddingBlock: "10px"
---

# دليل الهوية البصرية — [اسم المشروع]

> قالب قياسي مستند في بنيته المفاهيمية (ترويسة YAML للرموز + شرح Markdown للمبررات) إلى مواصفة `google-labs-code/design.md` (رخصة Apache 2.0)، مُعاد الصياغة ومكيّف لدعم اللغة العربية واتجاه `RTL`.

## 1. الاتجاه العام والنبرة البصرية

- **الطابع:** [مثال: هادئ، موثوق، قليل الزخرفة، مرتكز على الوضوح القرائي].
- **اللغة والاتجاه:** العربية افتراضيًا (`lang="ar"`، `dir="rtl"`). عند عرض أرقام تقنية أو شيفرة أو روابط لاتينية، تُحاط باتجاه `dir="ltr"` مع الحفاظ على محاذاة السياق.
- **الخصائص المنطقية:** يُلزم استخدام `margin-inline` و`padding-inline` و`inset-inline` و`text-align: start` بدل الخصائص المكانية الثابتة (`left`/`right`).

## 2. الألوان ومبررات الاستخدام

- **الأساسي (`primary`):** للأفعال الرئيسية وعناوين الإجراءات البارزة فقط، مع ضمان تباين نص `on-primary` وفق معيار WCAG AA على الأقل.
- **الثانوي (`secondary`):** للعناصر المساندة والوسوم والتدرجات الهادئة.
- **التأكيد (`accent`):** لإشارات الانتباه المحدودة أو مؤشرات الحالة الفعّالة، دون استخدامه كخلفية واسعة للنصوص الطويلة.
- **المحايدة (`background`، `surface`، `border`، `text-*`):** لتكوين طبقات واضحة بين الصفحة والبطاقات وتأمين قراءة مريحة في الجلسات الطويلة.

## 3. الطباعة العربية واللاتينية

- **العائلة الأساسية:** [استبدل بخط المشروع المعتمد؛ خط `IBM Plex Sans Arabic` مثال فقط].
- **ارتفاع السطر:** يُرفع لنصوص المتن العربية (`1.65–1.8`) لمنع تداخل التشكيل والحروف السفلية.
- **الهرمية:** تفاوت واضح بين `display` و`heading` و`body` و`label` دون استخدام أوزان عشوائية.

## 4. التخطيط والمسافات والشبكة

- **قاعدة الأساس:** مضاعفات `4px` / `8px` فقط.
- **أقصى عرض للمحتوى:** [مثال: `1200px` لصفحات المحتوى، `1440px` للوحات البيانات].
- **الاستجابة:** تصميم يبدأ من الشاشة الضيقة ثم يتوسع باستخدام CSS Grid وFlexbox وContainer Queries دون تمطيط أو تمرير أفقي.

## 5. المكونات والحالات

- لكل مكون تفاعلي أربع حالات موثقة: الافتراضي، التحويم (`hover`)، التركيز المرئي (`focus-visible`)، والتعطيل (`disabled`).
- تبقى أسماء مفاتيح المكونات في YAML مسطّحة (مثل `button-primary-hover`) لتسهيل القراءة الآلية.

## 6. الممنوعات البصرية

- [مثال: يُمنع استخدام أكثر من لون تأكيد واحد في الشاشة الواحدة.]
- [مثال: يُمنع استخدام ظلال ثقيلة أو خلفيات متدرجة تقلل تباين النص.]
- يُمنع كسر اتجاه `RTL` أو محاذاة الجداول والعناوين إلى اليسار قسرًا في الواجهات العربية.
