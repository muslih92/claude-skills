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


## 📚 مجموعة المهارات الموحّدة — `skills/`

كل المهارات مجمّعة كنسخ فعلية في مجلد واحد، والفهرس الكامل في **[SKILLS.md](SKILLS.md)**:

- `skills/muslih/` — مهاراتنا الخاصة (21st، ui-ux-pro-max، theme-palettes، muapi، Obsidian…)
- `skills/community/` — مهارات مجتمعية مختارة (الكتابة، التسويق، n8n، Vercel، Hugging Face، NotebookLM…) مع تراخيصها
- `skills/anthropic/<المستودع>/` — كل مهارات Anthropic من المستودعات أعلاه

لاستخدام أي مهارة في Claude Code: انسخ مجلدها إلى `~/.claude/skills/` (أو `.claude/skills/` داخل المشروع).

### تحديث المجموعة
```bash
git submodule update --remote --merge
python3 scripts/sync-skills.py path/to/our-skills   # يعيد بناء skills/ و SKILLS.md
```

## مهاراتنا الخاصة

ضع أي مهارة جديدة في `custom/<اسم-المهارة>/SKILL.md`، ثم شغّل `python3 scripts/sync-skills.py custom` لتدخل في `skills/muslih/` والفهرس.
