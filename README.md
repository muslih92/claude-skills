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
| `anthropics/claude-code` | مستودع Claude Code الرسمي: سجل التغييرات، أمثلة الإضافات و hooks | متابعة الجديد في كل إصدار ونسخ أمثلة الإضافات |
| `anthropics/claude-code-action` | GitHub Action يشغّل Claude داخل الـ PRs والـ issues عند ذكر `@claude` | مراجعة تلقائية لطلبات الدمج في StationOps وبقية المستودعات |
| `anthropics/claude-cookbooks` | وصفات ودفاتر Jupyter للـ API: أدوات، RAG، وكلاء، رؤية | مرجع عند بناء ميزات ذكاء اصطناعي داخل منتجاتنا |

## مستودعات المجتمع — `community/`

| المجلد | المحتوى | الاستخدام لدينا |
|---|---|---|
| `community/superpowers` | مكتبة مهارات لسير العمل البرمجي: عصف ذهني، خطة، TDD، تتبّع الأخطاء، تطوير بوكلاء فرعيين | منهجية عمل موحّدة لفريق المطورين |
| `community/SuperClaude_Framework` | إطار أوامر وشخصيات وأنماط عمل جاهزة لـ Claude Code | أوامر جاهزة للتحليل والتصميم والتنفيذ |
| `community/claude-code-templates` | أداة `npx claude-code-templates` لتثبيت وكلاء وأوامر و MCP و hooks، مع لوحة متابعة | إعداد سريع لأي مشروع جديد |
| `community/awesome-claude-code` | قائمة منسّقة بأفضل الأدوات والأوامر والموارد | مرجع للاستكشاف |
| `community/awesome-claude-code-subagents` | أكثر من 100 وكيل فرعي جاهز حسب التخصص (Laravel، PHP، أمن، DevOps…) | وكلاء متخصصون لـ StationOps (Laravel/PHP) |
| `community/claude-squad` | تشغيل عدة جلسات Claude Code بالتوازي عبر tmux و git worktrees | عدة مهام في نفس الوقت على مشروع واحد |
| `community/ruflo` | منصة تنسيق وكلاء متعددين (Swarms) وذاكرة دائمة — الاسم الجديد لـ Claude Flow | مهام كبيرة تحتاج فريق وكلاء |
| `community/tdd-guard` | hooks تفرض TDD: تمنع كتابة كود بدون اختبار فاشل أولاً (يدعم PHPUnit وJest وpytest…) | ضبط جودة كود StationOps |
| `community/claudecodeui` | واجهة ويب وجوال لإدارة جلسات Claude Code عن بُعد | متابعة الشغل من الجوال |
| `community/ui-ux-pro-max-skill` | UI/UX Pro Max كاملة: 7 مهارات (ui-ux-pro-max, design, design-system, brand, slides, banner-design, ui-styling) مع قواعد البيانات وأداة البحث | التصميم في StationOps وكل مشاريعنا — `python3 skills/external/ui-ux-pro-max-skill/ui-ux-pro-max/scripts/search.py "..." --design-system` |

## خوادم MCP — `mcp/`

| المجلد | المحتوى | الاستخدام لدينا |
|---|---|---|
| `mcp/playwright-mcp` | خادم MCP من Microsoft للتحكم بالمتصفح عبر Playwright | اختبار واجهات StationOps وتطبيقات Lovable |
| `mcp/servers` | الخوادم المرجعية الرسمية لـ MCP: filesystem، git، fetch، memory… | أمثلة عند بناء خادم MCP خاص (مثل بوت Telegram) |
| `mcp/chrome-devtools-mcp` | خادم MCP الرسمي من Chrome DevTools: يتحكم بالمتصفح ويفحص الأداء والشبكة والكونسول، مع 8 مهارات (تتبع الأخطاء، الأداء LCP، إمكانية الوصول، تسرّب الذاكرة…) | فحص أداء StationOps وتطبيقات Lovable وإصلاح أخطائها |
| `mcp/figma-mcp-server-guide` | دليل خادم Figma MCP الرسمي مع 20 مهارة (تصميم من الكود، كود من التصميم، أنظمة التصميم، المخططات…) | نفس مهارات Figma المفعّلة في حسابك، كنسخة دائمة |
| `mcp/stripe-ai` | أدوات Stripe للوكلاء وخادم Stripe MCP (mcp.stripe.com) مع 11 مهارة (أفضل الممارسات، المدفوعات، الاشتراكات…) | الدفع والاشتراكات في منتجات المؤسسة مثل «منصّة» و«ختم» |

## إبداع وتصميم وفيديو — `creative/`

| المجلد | المحتوى | الاستخدام لدينا |
|---|---|---|
| `creative/three.js` | مكتبة الرسوم ثلاثية الأبعاد للويب | مشاهد 3D في صفحات المنتجات والعروض |
| `creative/anidoodle` | مهارة رسم وتحريك بالكود: رسوم وأفلام وشرح وفن تفاعلي في 32 أسلوباً مع تعليق صوتي وترجمة | فيديوهات شرح للمنتجات ومحتوى LinkedIn |
| `creative/papercraft` | مهارة بأسلوب الورق المجسّم المنبثق: ألعاب ومشاهد وصفحات وفيديو (16:9 و 9:16) | مواد تسويقية بطابع مميز |
| `creative/mg-styles-15` | 15 أسلوب موشن جرافيك، لكل واحد فيلم 10 ثوانٍ مع البرومبت والكود الكامل | مرجع أساليب لفيديوهات الموشن |
| `creative/lottie-web` | مشغّل رسوم Lottie (After Effects → JSON) في الويب | حركات خفيفة داخل التطبيقات والمواقع |
| `creative/rembg` | أداة Python لإزالة خلفية الصور محلياً | صور المنتجات والبنرات بدون خدمات مدفوعة |
| `creative/unslop` | مهارة تحوّل الواجهة «المولّدة بالذكاء الاصطناعي» إلى تصميم له شخصية | تحسين واجهات Lovable و StationOps |
| `creative/hallmark` | مهارة تصميم صفحات جديدة لا تبدو مولّدة، مع فحص في متصفح حقيقي (من Together AI) | صفحات هبوط المنتجات |
| `creative/open-design` | مساحة عمل تصميم بالذكاء الاصطناعي: مهارات وقوالب وأنظمة تصميم (مفهرسة في SKILLS-EXTERNAL.md) | قوالب تصميم جاهزة |
| `creative/mcp-for-blender` | خادم MCP يربط Claude ببرنامج Blender للنمذجة ثلاثية الأبعاد | نماذج 3D بالأوامر |
| `creative/hyperframes` | إطار HeyGen لتحويل HTML و CSS و JS إلى فيديو MP4، مع مهارات للوكلاء | فيديوهات إعلانية وتعليمية بالكود |
| `creative/remotion` | إنشاء فيديو برمجياً بـ React، مع مهاراته الرسمية (14 مهارة) | فيديوهات بيانات وتقارير متحركة |
| `creative/awesome-design-md` | 134 ملف DESIGN.md لأنظمة تصميم مواقع معروفة (Stripe، Linear، Shopify، Vercel…): ألوان، خطوط، مسافات، مكونات — مفهرسة في **[DESIGNS.md](DESIGNS.md)** | نعطي الوكيل ملف موقع يعجبك ليبني واجهات منتجاتنا بنفس الجودة |

## مكتبات الواجهات والاختبار — `ui/`

| المجلد | المحتوى | الاستخدام لدينا |
|---|---|---|
| `ui/shadcn-ui` | مكونات shadcn/ui (Radix + Tailwind) مع مهارتيها الرسميتين: shadcn و migrate-radix-to-base | أساس واجهات React في منتجات المؤسسة |
| `ui/motion` | مكتبة Motion (سابقاً Framer Motion) للحركة في React و JS | حركات الواجهات والانتقالات |
| `ui/lucide` | مكتبة أيقونات Lucide (SVG مفتوحة) | الأيقونات الموحّدة — نفس أيقونات تصاميم StationOps |
| `ui/dnd-kit` | السحب والإفلات في React | لوحات المهام وترتيب العناصر |
| `ui/recharts` | رسوم بيانية لـ React مبنية على D3 | لوحات المؤشرات والتقارير |
| `ui/penpot` | أداة تصميم مفتوحة المصدر بديلة لـ Figma | تصميم ذاتي الاستضافة بدون اشتراك |
| `ui/axe-core` | محرك فحص إمكانية الوصول (Accessibility) | فحص التباين والملصقات قبل التسليم |
| `ui/playwright` | إطار اختبار المتصفح، مع 3 مهارات رسمية: playwright-cli و component-testing و trace | الاختبار الآلي لـ StationOps وتطبيقات Lovable |

## البروتوكولات — `protocols/`

| المجلد | المحتوى | الاستخدام لدينا |
|---|---|---|
| `protocols/A2A` | مواصفات بروتوكول Agent2Agent (A2A) من مؤسسة Agentic AI: كيف تتواصل الوكلاء من أنظمة مختلفة وتتبادل المهام عبر Agent Card و JSON-RPC، مع SDK رسمي (`pip install a2a-sdk`) | ربط وكلائنا ببعض (مثل بوت Muslih AI ووكلاء منتجات المؤسسة) — MCP يربط الوكيل بالأدوات، و A2A يربط الوكيل بوكيل آخر |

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

/plugin marketplace add obra/superpowers-marketplace
/plugin install superpowers@superpowers-marketplace

/plugin marketplace add ruvnet/ruflo
```

```bash
claude mcp add playwright npx @playwright/mcp@latest   # خادم Playwright MCP
claude mcp add chrome-devtools npx chrome-devtools-mcp@latest   # Chrome DevTools MCP
claude mcp add --transport http stripe https://mcp.stripe.com   # Stripe MCP (يطلب تسجيل دخول Stripe)
npx claude-code-templates@latest                        # متصفح القوالب التفاعلي
```

> **تنبيه:** `anthropics/claude-cookbooks` و `mcp/servers` مستودعات كبيرة. لاستنساخ مستودع واحد فقط:
> `git submodule update --init --depth 1 community/superpowers`

مهارة launch-your-agent: افتح Claude Code داخل `anthropics/launch-your-agent` وشغّل `/launch-your-agent`.


## 📚 مجموعة المهارات الموحّدة — `skills/`

كل المهارات مجمّعة كنسخ فعلية في مجلد واحد، والفهرس الكامل في **[SKILLS.md](SKILLS.md)**:

- `skills/muslih/` — مهاراتنا الخاصة (21st، ui-ux-pro-max، theme-palettes، muapi، Obsidian…)
- `skills/community/` — مهارات مجتمعية مختارة (الكتابة، التسويق، n8n، Vercel، Hugging Face، NotebookLM…) مع تراخيصها
- `skills/anthropic/<المستودع>/` — كل مهارات Anthropic من المستودعات أعلاه
- `skills/external/<المستودع>/` — مهارات superpowers و SuperClaude و UI/UX Pro Max و Remotion و HyperFrames و unslop و hallmark و anidoodle و papercraft و shadcn و Playwright و Chrome DevTools و Figma و Stripe (مع LICENSE و SOURCE.md)
- **[SKILLS-EXTERNAL.md](SKILLS-EXTERNAL.md)** — فهرس بأكثر من 1500 مهارة من claude-code-templates و ruflo و open-design، بروابط مباشرة للمصدر (لم تُنسخ لحجمها الكبير)

لاستخدام أي مهارة في Claude Code: انسخ مجلدها إلى `~/.claude/skills/` (أو `.claude/skills/` داخل المشروع).

### تحديث المجموعة
```bash
git submodule update --init --remote --merge --depth 1
python3 scripts/sync-skills.py path/to/our-skills   # يحدّث skills/ و SKILLS.md و SKILLS-EXTERNAL.md
```

السكربت آمن على النسخ الجزئية: أي submodule غير مسحوب يُتجاوز وتبقى نسخته السابقة كما هي،
ومجلد `skills/community/` (المختار يدوياً) لا يُلمس أبداً. لإضافة مستودع مجتمعي جديد للنسخ أو للفهرسة
عدّل قائمتي `COPY_REPOS` و `INDEX_ONLY_REPOS` أعلى السكربت.

## مهاراتنا الخاصة

ضع أي مهارة جديدة في `custom/<اسم-المهارة>/SKILL.md`، ثم شغّل `python3 scripts/sync-skills.py custom` لتدخل في `skills/muslih/` والفهرس.
