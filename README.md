# Julya Gonçalves — Professional Portfolio

> **Where communication meets data.**

Trilingual (PT · EN · ES) static portfolio connecting Organizational Communication, commercial strategy, data analytics, automation and continuous improvement.

**Live site:** <https://julyagoncalves21.github.io/> · [Português](https://julyagoncalves21.github.io/?lang=pt) · [English](https://julyagoncalves21.github.io/?lang=en) · [Español](https://julyagoncalves21.github.io/?lang=es)

---

## Contents

- [Case studies](#case-studies)
- [Languages](#languages)
- [Technology and structure](#technology-and-structure)
- [How the site works](#how-the-site-works)
- [Local preview and tests](#local-preview-and-tests)
- [How to update the site](#how-to-update-the-site)
- [Publishing](#publishing)
- [Privacy and public-content boundary](#privacy-and-public-content-boundary)

## Case studies

Each case study opens in an accessible dialog with: problem, contribution, solution, technologies and methods, business value, a zoomable gallery, learnings and the project status. All visuals are new, synthetic and contain **no corporate data**.

| # | Case study | Focus | Status shown on the site | Public repository |
|:-:|---|---|---|---|
| 1 | **Pricing Intelligence** *(new)* | Market listings, network sales, model standardization and reference prices in one Power BI decision view (Python, Power Query, DAX, Deneb) | In operational use · full update validated end to end (Dec 2026) | — |
| 2 | **Automation Control Tower** *(new)* | One entry point to run, monitor, pause and diagnose every automation; shared safeguards, logs and test modes | In use · self-test passing for every launcher (Dec 2026) | — |
| 3 | **Vehicle Operations Traceability Platform** | Vehicle consultation, traceability, transfer timeline and document status (Power Apps + automation) | Preserved · in operational use, scheduled weekday runs (2026) | [chassis-operations-platform](https://github.com/JulyaGoncalves21/chassis-operations-platform) |
| 4 | **Kaizen Portfolio Analytics** | Portfolio overview, contribution map, diagnosis and improvement pipeline | Preserved · in use, latest full update validated (Dec 2026) | [kaizen-analytics-pipeline](https://github.com/JulyaGoncalves21/kaizen-analytics-pipeline) |
| 5 | **Data Analysis & Dashboards** | Performance evolution, lead flow, segmentation, campaign engagement and decision support | Preserved · capability showcase built with synthetic data | — |
| 6 | **Vehicle Listing Publication Automation** *(complementary)* | Reconciliation between systems, approval rules, a four-operation publishing flow and photo upload checks | Implemented and partially validated · read-only update executed; publishing operations under controlled validation | — |

Projects 1, 2 and 6 are presented as **conceptual demonstrations**: the source code belongs to a private corporate context and is not published.

## Languages

| Language | File | Notes |
|---|---|---|
| English (default) | `content/en.json` | Also rendered directly in `index.html`, so the page is readable without JavaScript |
| Português (Brasil) | `content/pt.json` | `?lang=pt` |
| Español (internacional) | `content/es.json` | `?lang=es` |

- The PT | EN | ES switcher updates every text, button, caption, `alt` text, `aria-label`, page title and meta description.
- Each project image exists in the three languages (`assets/projects/<name>.<lang>.svg`).
- The selected language persists in the URL (`?lang=`) and in `localStorage`, so it survives navigation and reloads.

## Technology and structure

| Area | What is used |
|---|---|
| Front end | Semantic HTML, CSS (no framework), vanilla JavaScript, native `<dialog>` |
| Accessibility | Skip link, visible focus, keyboard navigation in dialogs and image viewer, live region for language changes, reduced-motion support, 12 px+ labels and 40 px+ touch targets on mobile |
| Visuals | Python generator producing metadata-free SVGs from fictional data |
| Tests | Python `unittest` (static checks) and Selenium + Microsoft Edge (browser checks) |
| Hosting | GitHub Pages through GitHub Actions |

```text
index.html            ← page structure (English fallback text + data-i18n keys)
styles.css            ← base visual identity (palette, typography, layout)
responsive.css        ← refinements: cards, dialogs, galleries, viewer, breakpoints
script.js             ← language switch, persistence, mobile menu, dialogs, image viewer
content/{en,pt,es}.json  ← all copy, one identical structure per language
assets/projects/      ← 69 SVGs (23 visuals × 3 languages)
tools/build_visuals.py, tools/visuals/  ← SVG generator and its translations
tests/test_static.py  ← translation parity, references and public-safety checks
tests/portfolio_e2e.py ← browser checks on desktop, tablet and mobile in PT/EN/ES
.github/workflows/pages.yml ← deploys `main` to GitHub Pages
```

## How the site works

1. `index.html` ships the English copy. Every translatable element carries a key: `data-i18n` (text), `data-i18n-aria` (aria-label), `data-i18n-alt` (alt text), `data-i18n-src` (language-specific image) or `data-i18n-list` (tag lists).
2. `script.js` reads `?lang=` or the saved preference, loads `content/<lang>.json` and replaces every keyed value, plus `<html lang>`, title and meta description.
3. Project cards open `<dialog>` case studies. Gallery images open a viewer with previous/next buttons, arrow keys and `Esc`; focus returns to the element that opened it.

## Local preview and tests

```bash
python -m http.server 8765        # from the repository root
# open http://127.0.0.1:8765/?lang=pt  (or ?lang=en / ?lang=es)
```

```bash
python tests/test_static.py       # no browser needed
python tests/portfolio_e2e.py     # needs Selenium and Microsoft Edge; uses PORTFOLIO_URL if set
```

The browser test emulates 1440 px (desktop), 834 px (tablet) and 390 px (mobile) and checks, in the three languages: every translated key, images, the six case studies, the image viewer, keyboard focus return, language persistence after reload and the absence of horizontal overflow.

To test the published site instead of a local server:

```bash
PORTFOLIO_URL=https://julyagoncalves21.github.io/ python tests/portfolio_e2e.py
```

## How to update the site

| I want to… | Do this |
|---|---|
| Change a text | Edit the same key in `content/en.json`, `content/pt.json` **and** `content/es.json`. If the key is English fallback text in `index.html`, update it there too |
| Add a new text block | Add the element in `index.html` with `data-i18n="section.key"` and add the key to the three JSON files |
| Change or add a project image | Edit `tools/visuals/strings.py` (translations) and/or `tools/build_visuals.py`, then run `python tools/build_visuals.py` |
| Add a case study | Copy an existing card and `<dialog>` in `index.html`, create its keys in the three JSON files, add its visuals and register the dialog id in `tests/portfolio_e2e.py` (`DIALOGS`) |
| Adjust layout | Prefer `responsive.css`; keep the palette and typography defined in `styles.css` |

Before every publication run both test files. `test_static.py` fails if a language is missing a key, a value is empty, an image is missing or a forbidden internal term appears.

## Publishing

1. Work on a branch (`git switch -c update/<topic>`), commit and push.
2. Open a Pull Request and merge into `main`.
3. The **Deploy GitHub Pages** workflow publishes `main` automatically (about 1–2 minutes). Other branches never change the public site.
4. Check <https://julyagoncalves21.github.io/> in the three languages (a hard refresh may be needed after a deploy).

The previous published version is preserved in the tag `backup/main-20261210`.

## Privacy and public-content boundary

No phone, address, corporate data, internal URLs, screenshots, spreadsheets, credentials or code from private repositories is published. See [SECURITY.md](SECURITY.md) for the full boundary.
