---
name: "libreoffice-headless"
description: "Use to convert or batch-process office files with LibreOffice headless: docx/xlsx/pptx/odt ↔ PDF, recalc spreadsheets, CSV conversion, printing-ready PDFs, including Arabic documents."
---

# LibreOffice headless (soffice)

Source: github.com/LibreOffice/core (mirror; MPL-2.0). Free Microsoft Office alternative: Writer, Calc, Impress, Draw.

## Install / check
```bash
which soffice || which libreoffice
# Linux: apt-get install -y libreoffice-core libreoffice-writer libreoffice-calc libreoffice-impress fonts-noto-core fonts-kacst
# macOS: brew install --cask libreoffice  (binary: /Applications/LibreOffice.app/Contents/MacOS/soffice)
# Windows: winget install TheDocumentFoundation.LibreOffice  ("C:\Program Files\LibreOffice\program\soffice.exe")
```

## Conversions
```bash
soffice --headless --convert-to pdf --outdir out/ file.docx
soffice --headless --convert-to pdf --outdir out/ *.docx *.pptx *.xlsx     # batch
soffice --headless --convert-to docx file.odt
soffice --headless --convert-to xlsx data.csv
soffice --headless --convert-to "csv:Text - txt - csv (StarCalc):44,34,76,1,,0,false,true,false,false,false,-1" book.xlsx   # UTF-8 CSV, all sheets (-1)
soffice --headless --convert-to png slide.pptx          # first page/slide image
soffice --headless --convert-to "pdf:writer_pdf_Export:{\"SelectPdfVersion\":{\"type\":\"long\",\"value\":\"2\"}}" file.docx   # PDF/A-2
```
- Filter suffix: `pdf:writer_pdf_Export` (Writer), `calc_pdf_Export`, `impress_pdf_Export`.
- PDF → docx: `soffice --headless --infilter="writer_pdf_import" --convert-to docx file.pdf` (layout-limited; prefer pdf skill for extraction).

## Reliability tips
- Only one instance per profile: if hanging, use a temp profile: `-env:UserInstallation=file:///tmp/lo_profile_$$`.
- Long jobs: add `timeout 180`.
- Recalculate formulas after editing xlsx with openpyxl: open+convert to xlsx via soffice (formulas recalculated) or use the xlsx skill's recalc script.
- Exit code 0 even if nothing produced → verify output file exists and open/render it (e.g. `pdftoppm -png -r 60 out.pdf preview`).

## Arabic / RTL
- Install Arabic fonts first, or text falls back to boxes. For WTCO documents the official font is WTT (Wtt-Regular): install it to `~/.fonts` and `fc-cache -f`.
- Check that paragraph direction is RTL in source docx; LibreOffice keeps it in PDF.
- Verify the PDF visually (render a page) before delivering.

## Macros / scripting
- Python-UNO for advanced automation (fill templates, mail merge): start `soffice --headless --accept="socket,host=localhost,port=2002;urp;"` and connect with `uno`.
- Prefer the docx/xlsx/pptx skills for building files; use LibreOffice for conversion, recalculation and PDF export.