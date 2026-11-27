---
name: "dashboard-ui-tremor-mantine"
description: "Use when building React dashboards, admin panels, charts, KPI cards or data-heavy forms with Tremor (Tailwind charts) or Mantine (full component library)."
---

# Dashboards: Tremor vs Mantine

Sources: github.com/tremorlabs/tremor (Tremor Raw, copy-paste, Tailwind v4 + Radix + Recharts), github.com/mantinedev/mantine (v9.x, React 19).

## Choosing
- Project already on Tailwind/shadcn → **Tremor** (charts, KPI, tracker).
- Need a complete app kit (forms, dates, modals, notifications, tables, RTL built-in) and not tied to Tailwind → **Mantine**.
- Don't mix both styling systems in one screen.

## Tremor (Raw)
- Copy components from tremor.so/docs into `components/` (no npm package for v4 line). Deps: `recharts`, `@radix-ui/*`, `tailwind-variants`, `clsx`, `tailwind-merge`, `@remixicon/react`.
- Needs a `cx()` util (clsx + tailwind-merge) and `chartUtils.ts` (chart colors) from the docs.
- Components: AreaChart, BarChart, LineChart, ComboChart, DonutChart, SparkChart, BarList, CategoryBar, ProgressBar, ProgressCircle, Tracker, Card, Badge, Callout, Table, Tabs, TabNavigation, DatePicker, Calendar, Select, Dialog, Drawer, Toast, Tooltip, etc.
- Chart API: `<AreaChart data={rows} index="date" categories={["Flow","Pressure"]} colors={["blue","emerald"]} valueFormatter={(v)=>`${v} m³/h`} />`.
- Tracker is ideal for uptime/status strips (e.g. pump availability per day).

## Mantine v9
- Install: `npm i @mantine/core @mantine/hooks` (+ `@mantine/charts recharts`, `@mantine/dates dayjs`, `@mantine/form`, `@mantine/notifications`, `@mantine/modals`, `@mantine/spotlight`, `@mantine/dropzone`, `@mantine/schedule`).
- Import CSS once: `import '@mantine/core/styles.css';` (+ each extension's styles.css).
- Wrap app: `<MantineProvider theme={createTheme({ primaryColor:'blue', fontFamily:'WTT, sans-serif' })}>`.
- RTL: `<DirectionProvider initialDirection="rtl">` + `dir="rtl"` on html.
- Styling: props (`p="md" c="dimmed"`), `classNames`/`styles` API, CSS modules; postcss-preset-mantine for `rem()` and breakpoints.
- Next.js App Router: add `ColorSchemeScript` in `<head>`, `mantineHtmlProps` on `<html>`.
- Charts: `@mantine/charts` (AreaChart, BarChart, LineChart, DonutChart, Sparkline, Heatmap) built on Recharts.
- Forms: `useForm({ initialValues, validate })` with zod via `zodResolver`.

## Dashboard rules
- Lead with 3–5 KPI cards, then trend chart, then detail table.
- Units on every value (m³/h, bar, %, °C); consistent number formatting with `Intl.NumberFormat('ar-SA')` or 'en' per context.
- Status colors: green=normal, amber=warning, red=alarm, gray=offline; never color-only — add icon/label.
- Check charts read correctly in RTL (x-axis time direction) and dark mode.
- Use the dataviz skill for color/accessibility and ui-ux-pro-max for layout decisions.