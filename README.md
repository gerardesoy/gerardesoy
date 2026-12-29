<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg" />
  <img alt="Gerard Esoy — Structural engineering profile banner featuring BeamSolver Free Body Diagram and Bending Moment Diagram" src="assets/hero-light.svg" width="100%" />
</picture>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg" />
  <img alt="Terminal-style profile summary for gerardesoy" src="assets/terminal-light.svg" width="100%" />
</picture>

I build [**BeamSolver**](https://beamsolver.app) — a web-based structural analysis platform that turns complex beam problems into complete, step-by-step mathematical derivations instead of black-box numbers. I also produce visual mechanics explainers on TikTok ([`@natt_math`](https://www.tiktok.com/@natt_math)) and Instagram ([`@beamsolver`](https://www.instagram.com/beamsolver/)).

---

## Featured Engineering Systems

### [BeamSolver](https://beamsolver.app) — Production Platform

> Live deployment on Railway (`0cfdad6` · PR #49, December 30, 2026) · `2,095+` registered accounts as of the December 18, 2026 snapshot · Next.js 16.4.6, React 19, FastAPI, SymPy, NumPy/SciPy, KaTeX, Plotly, headless LaTeX (`pdflatex`).

Built for civil engineering students, educators, and structural engineers who need verifiable intermediate steps alongside numerical accuracy.

| Category | Shipped Capabilities |
| :--- | :--- |
| **Statics & Indeterminate Analysis** | Global and span-by-span Gerber substructure equilibrium, Three-Moment Equation (3ME), Method of Superposition / Consistent Deformations (Force Method), Fixed-End Moments (FEM), and **Moment Distribution Method (Hardy Cross)** with standard (`4EI/L`) and modified (`3EI/L`) stiffness. |
| **Slope & Deflection Methods** | **Macaulay's Singularity Functions** (interactive term explanations + evaluate-at-`x` bracket check), **Piecewise Equation Method**, **Conjugate Beam Method** (including floating free-free dual beams for fixed-fixed spans), **Area-Moment Method (AMM)** (elastic-curve tangent sketch & `M/EI` by parts; max-deflection UI in progress), and **Virtual Work / Unit Load Method** — with indeterminate beam support across Virtual Work, Conjugate Beam, and Area-Moment. |
| **Advanced Modeling** | Simply supported, cantilever, overhanging, propped cantilever, fixed-fixed, multi-span continuous, and compound Gerber beams with internal hinges, stepped non-prismatic `EI` zones, support settlements, translational springs, cross-sectional flexural & shear stress calculations, and automatic `E`/`EI` conversion across `Metric_kN`, `Metric_N`, `US_kips`, and `US_lb`. |
| **1:1 PDF Solution Manual** | Server-side Latin Modern `pdflatex` export matching live-site diagrams 1:1 — vector Free Body Diagrams, 4-panel `V/M/θ/δ` plots, Virtual Work section-cut FBDs, Conjugate Beam & Area-Moment sketches, non-bold numbers, dual `mm`/`in` deflection, and explicit SVG overbars (`R̄`, `M̄`, `V̄`, `w̄`). |
| **Platform & Workflow** | Interactive `TextbookFbd` vector drafting, 4-tier randomized Practice Mode, real-time point inspection, shareable URL/JSON configurations, Clerk auth, and 5-hour rolling Free/Pro tiers with 2-device session protection. |

<sub>*Note: BeamSolver is also the subject of my undergraduate BSCE thesis, framed as a proposed-development study and documented separately from the live production platform.*</sub>

---

### [Soil Classifier (USCS)](https://github.com/gerardesoy/soil-classifier-USCS-) — Open Source (`MIT`)

Automated geotechnical soil classification implementing **ASTM D2487** in Python, Streamlit, and Matplotlib.

- **Decision Logic:** Parses sieve analysis (particle-size distribution) and Atterberg limits against standardized criteria (Das, 8th ed., Table 5.2 / Figure 5.3).
- **Boundary Handling:** Supports dual symbols (`SW-SM`, `SP-SC`), the plasticity-chart hatched zone (`CL-ML`), and organic soil detection using oven-dried liquid limits.
- **Visualization:** Interactive plasticity chart plotting specimens directly against the A-Line and U-Line.

---

### Visual Mechanics & Engineering Media

- **[TikTok `@natt_math`](https://www.tiktok.com/@natt_math)** (`21k+` followers) — Vertical structural mechanics and mathematics explainers rendered programmatically with **Manim CE v0.19**, `anastruct`, and **MiKTeX**.
- **[Instagram `@beamsolver`](https://www.instagram.com/beamsolver/)** — Narrated step-by-step beam analysis Reels produced with **HyperFrames** and authentic `TextbookFbd` vector exports.

---

## Contributions Reimagined

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contrib-city-dark.svg" />
  <img alt="Isometric 3D GitHub contribution skyline for gerardesoy: 1,051 contributions in the last 12 months" src="assets/contrib-city-light.svg" width="100%" />
</picture>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/contrib-activity-dark.svg" />
  <img alt="Last 90 days GitHub contribution activity curve and 2026 monthly totals for gerardesoy" src="assets/contrib-activity-light.svg" width="100%" />
</picture>

---

## Technical Scope

| Domain | Focus Areas & Tools |
| :--- | :--- |
| **Structural & Geotechnical** | Euler-Bernoulli Beam Theory · Direct Stiffness Method (1D FEM) · Macaulay Singularity Functions · Hardy Cross MDM · Conjugate Beam · Area-Moment · Virtual Work · ASTM D2487 |
| **Computation & Backend** | Python 3.10 · FastAPI · Pydantic · SymPy · NumPy · SciPy · `mpmath` · `pdflatex` (Latin Modern) · CairoSVG · SQLite WAL |
| **Frontend & Visualization** | Next.js 16 · React 19 · TypeScript · Tailwind CSS v4 · KaTeX · Plotly · Custom Vector SVG Drafting |
| **Infrastructure & Media** | Docker · Railway · Cloudflare DNS · Clerk · Manim CE · `anastruct` · HyperFrames |

---

## Links

[beamsolver.app](https://beamsolver.app) · [BeamSolver Workspace](https://beamsolver.app/solver) · [Soil Classifier (USCS)](https://github.com/gerardesoy/soil-classifier-USCS-) · [TikTok `@natt_math`](https://www.tiktok.com/@natt_math) · [Instagram `@beamsolver`](https://www.instagram.com/beamsolver/)
