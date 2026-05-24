# HSC TikZ & SVG Drawing Specification

> [!IMPORTANT]
> **MISSION STATEMENT & CORE AIM**
> We are not just performing simple file formatting or raw text parsing. Our ultimate aim is to compile a mathematically rigorous, 100% accurate LaTeX database of questions and solutions, accompanied by premium, mathematically precise monochrome vector diagrams (SVG/TikZ). 
> This database serves as the vital fuel and absolute foundation for the **Digital Dr. Du** personalized tutoring and AI vision-based marking platform. 
> **QUALITY ALWAYS TRUMPS QUANTITY**. Every character, formula, and vector coordinate must be crafted with professional pride and extreme visual excellence.

This document defines the formal style and mathematical guidelines for generating vector diagrams (TikZ/SVG) for the **Digital Dr. Du** question bank. All diagrams must strictly adhere to these standards to ensure visual elegance, curricular accuracy, and absolute consistency.

---

## 1. Core Principles

1. **Mathematical Sufficiency & Fidelity**:
   - The diagram must contain all information required to solve the question, and *only* that information.
   - **Never add subjective annotations** (e.g., right-angle symbols, congruence ticks, parallel arrows) that are not explicitly printed in the original trial paper, unless they are mathematically trivial and explicitly defined in the question text.
   - Curves (e.g., parabolas, ellipses, hyperbolas, trigonometric functions) must be plotted using their exact mathematical equations rather than hand-drawn approximations.

2. **Visual Consistency & Monochrome Aesthetic**:
   - High contrast monochrome theme. All diagrams must ALWAYS be drawn using black lines to match traditional professional exam papers.
   - Use dashed patterns, dotted lines, and varying line weights to differentiate overlapping curves/lines instead of color.

3. **Reference Diagram Crops (Screenshots)**:
   - When cropping reference diagrams from the PDF, **always use a larger padding/buffer**.
   - It is far better to have excess white space or include surrounding letters/words than to have a tight crop that accidentally clips curves, axis labels, or variables. The reference image is only for visual comparison and has no impact on code generation.

4. **Marking Guidelines & AI Grading Notes**:
   - Only compile and record `🚨 Side Notes & Marking Guidelines for AI Vision Grading` in the solutions if the original trial paper or handwritten answer sheet explicitly provides scoring details (e.g. circled marks `②`, `③`, or clear text criteria like `1 mark for...`).
   - If no scoring criteria are given in the source document, omit this section entirely. **Never invent or fabricate generic grading criteria.**

---

## 2. Typography Standard

- **Math Variables ($x, y, z$, coordinates, labels)**:
   - Must use a high-quality serif font that matches standard LaTeX math rendering.
   - **SVG**: `font-family: 'Times New Roman', Times, serif; font-style: italic; font-size: 16px;`
   - **TikZ**: Standard math mode (e.g., `$x$`, `$y$`, `$Z_1$`).
- **Text Labels**:
   - Must use a clean, modern sans-serif font.
   - **SVG**: `font-family: 'Inter', -apple-system, sans-serif; font-size: 12px; font-weight: 500;`
   - **TikZ**: `\node[font=\sffamily\small] ...`
   - **Rule**: **NEVER** include the text `"Diagram not to scale"` or `"not to scale"` in code-generated diagrams, even if it is printed on the original paper.

---

## 3. Line Style & Monochrome Styling Tokens

All diagram paths must be pure black (`#000000` / `black`). Differentiation is achieved via dashes and weights:

| Element | Color | Description | TikZ / SVG Styling |
| :--- | :--- | :--- | :--- |
| **Primary Geometry** | `#000000` | Major shapes, polygons, primary curves | `stroke: #000000; stroke-width: 2.0;` |
| **Secondary/Highlight** | `#000000` | Highlight curves or special paths (dashed/dotted) | `stroke: #000000; stroke-width: 2.0; stroke-dasharray: 6,4;` |
| **Axes & Core Structure** | `#000000` | Coordinate axes, solid asymptotes | `stroke: #000000; stroke-width: 1.2;` |
| **Auxiliary/Gridlines** | `#555555` | Fine dashed projections, midpoints | `stroke: #555555; stroke-width: 0.8; stroke-dasharray: 4,4;` |
| **Area Fills (Primary)** | `#000000` (10%) | Shaded region (e.g. integration area) | `fill: #000000; fill-opacity: 0.10;` or black diagonal hatch pattern |
| **Area Fills (Secondary)**| `#000000` (20%) | Shaded region for second overlapping area | `fill: #000000; fill-opacity: 0.20;` or black cross-hatch pattern |
| **Text Color** | `#000000` | All text labels and annotations | `fill: #000000;` |

---

## 4. Technical Category Specifications

### A. 3D Vector Diagrams (3-D Vectors)
- **Isometric Projection**:
  - Always use a standard isometric or consistent 3D viewpoint. 
  - **TikZ**: Use `tdplot` package or explicit viewpoint settings: `view={60}{30}`.
- **Occlusion & Depth**:
  - Hidden edges must be drawn with a dashed auxiliary style (dashed black, thinner) to convey spatial relations.
  - Visible edges must be drawn with primary geometry style (solid black, standard weight).
- **Axes**:
  - Standard right-handed coordinate system: $x$ pointing forward-left, $y$ pointing right, $z$ pointing straight up.

### B. Projectile Motion Diagrams
- **True Physical Trajectories**:
  - Do not use arbitrary Bézier curves to represent gravity-bound paths.
  - Trajectories must follow the true parametric equation:
    $$y(x) = x \tan\theta - \frac{g x^2}{2 v^2 \cos^2\theta}$$
  - Define $g = 9.8$ or $10$, launch angle $\theta$, and initial velocity $v$ explicitly in your code to compute the exact coordinates.
- **Key Reference Points**:
  - Explicitly mark launch point $(0,0)$, peak $(x_h, y_h)$, and landing/impact point $(R, 0)$ with solid points:
    `\fill (x,y) circle (1.5pt);` or `<circle cx="x" cy="y" r="2.5" fill="#333333" />`.

### C. Argand Diagrams (Complex Numbers)
- **Real & Imaginary Axes**:
  - Label horizontal axis as $\operatorname{Re}(z)$ and vertical axis as $\operatorname{Im}(z)$.
  - Axes must intersect at $(0,0)$, labeled with origin $O$.
- **Loci Shading**:
  - When drawing loci (e.g., $|z - z_0| \le r$ or $\alpha \le \arg(z - z_0) \le \beta$), use the precise bounds with transparent black fills (`fill-opacity: 0.10`) or black hatching.

---

## 5. Output Formats

1. **SVG (Preferred for Web Frontend)**:
   - Use `viewBox` rather than hardcoded dimensions to ensure perfect responsiveness.
   - Include inline `<style>` section containing the standard typography and stroke tokens.
   - Use `<polygon>`, `<path>`, and `<line>` for geometric accuracy.

2. **TikZ (Preferred for LaTeX/PDF Generation)**:
   - Wrap in standalone `\begin{tikzpicture}` environment.
   - Use `pgfplots` or standard domain plotting for curves.
   - Keep scale factors relative (e.g., `[scale=1.5]`) for easy compilation.
