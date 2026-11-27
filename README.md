# claude-skills — مكتبة مهارات مؤسسة برمجيات الريادة الذكية

مرجع موحّد لإعدادات ومهارات وإضافات Claude الرسمية من Anthropic، مضافة كـ **git submodules**
(تبقى مرتبطة بالمصدر الأصلي وتتحدّث بأمر واحد، وتحتفظ بتراخيصها الأصلية).

## المستودعات

| المجلد | المحتوى | الاستخدام لدينا |
|---|---|---|
| `anthropics/claude-code-playground` | إعدادات فريق Anthropic الفعلية: hooks و CLAUDE.md و settings.json | نقطة بداية لإعداد Claude Code في StationOps وبقية المشاريع |
| `anthropics/skills` | المهارات الرسمية: docx, pdf, pptx, xlsx, mcp-builder, frontend-design… | مستندات العمل والعروض |
| `anthropics/claude-plugins-official` | كتالوج الإضافات الرسمي — ومنها إضافة **Telegram** | ربط Claude ببوت Muslih AI |
| `anthropics/launch-your-agent` | من الفكرة إلى وكيل يعمل تلقائياً على جدول | تحويل أفكار (سند، ختم، فِطنة…) إلى وكلاء |
| `anthropics/knowledge-work-plugins` | إضافات المبيعات والتسويق والمالية والقانون والمنشآت الصغيرة | تسويق المؤسسة ومنتجاتها |
| `anthropics/claude-quickstarts` | قوالب جاهزة: دعم عملاء، تحليل مالي، Computer Use | قواعد لمنتجات SaaS |
| `anthropics/prompt-eng-interactive-tutorial` | الدورة الرسمية لهندسة الأوامر | تدريب الفريق |

## الاستنساخ

```bash
git clone --recurse-submodules https://github.com/muslih92/claude-skills.git
```

## التحديث إلى آخر نسخة

```bash
git submodule update --remote --merge
git commit -am "Update Anthropic submodules" && git push
```

## تثبيت الإضافات في Claude Code

```text
/plugin marketplace add anthropics/claude-plugins-official
/plugin install telegram@claude-plugins-official

/plugin marketplace add anthropics/knowledge-work-plugins
```

مهارة launch-your-agent: افتح Claude Code داخل `anthropics/launch-your-agent` وشغّل `/launch-your-agent`.

## مهاراتنا الخاصة

ضع مهارات المؤسسة في `custom/<اسم-المهارة>/SKILL.md`.
