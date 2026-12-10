# Julya Gonçalves — Professional Portfolio

Trilingual (EN · PT · ES) static portfolio at the intersection of communication, business transformation and data.

> **Where communication meets data.**

## Public site

<https://julyagoncalves21.github.io/>

## Design and accessibility

- English is the default; complete Portuguese and Spanish copy is available through the PT | EN | ES control. The choice persists in the URL (`?lang=`) and in local storage.
- Semantic HTML, skip navigation, visible keyboard focus and reduced-motion support.
- Responsive editorial layout with no employer logos or brand assets.
- Project graphics are original, metadata-free conceptual SVGs built with synthetic data only, generated per language by `tools/build_visuals.py`.
- Accessible native dialogs present each case study with a gallery and a zoomable image viewer.
- The English overview remains readable without JavaScript; JavaScript powers the language switch, mobile navigation and case-study dialogs.

## Featured case studies

- **Pricing Intelligence** — market, network sales, model standardization and reference prices combined in a Power BI decision view (fictional data).
- **Automation Control Tower** — one entry point to run, monitor and safely recover every automation.
- **Vehicle Operations Traceability Platform** — consultation, traceability, transfer timeline and generic document status using only fictional records.
- **Kaizen Portfolio Analytics** — portfolio overview, contribution map, diagnosis and improvement pipeline using only fictional initiatives, owners and values.
- **Data Analysis & Dashboards** — four synthetic analytical views covering performance evolution, lead flow, segmentation, campaign engagement and decision support.
- **Vehicle Listing Publication Automation** (complementary) — reconciliation, approval rules and a four-operation publishing flow.

Every project visual is a new public-safe derivative. Reference screenshots are intentionally excluded from the repository.

## Privacy

The original resume files are not published because they contain personal contact details, external links and document metadata. No phone, address or unconfirmed public email is present on this site.

## Local preview

Run any static HTTP server from the repository root, for example:

```bash
python -m http.server 8000
```

Then open <http://localhost:8000/>. Test the three language states with the PT | EN | ES control and open each case study from the project cards.

Run the static checks (translation parity, references, public-safety boundary) and the browser regression check with Selenium installed:

```bash
python tests/test_static.py
python tests/portfolio_e2e.py
```

Regenerate the synthetic visuals after editing `tools/visuals/strings.py` or `tools/build_visuals.py`:

```bash
python tools/build_visuals.py
```

