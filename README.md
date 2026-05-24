# Digital Dr. Du — Project Workspace

Welcome to the **Digital Dr. Du** project workspace.

To ensure high productivity, clear separation of concerns, and maximum focus, this repository is organized into exactly two top-level directories:

---

## 📂 Directory Organization

### 1. `extraction/` — ⚡ ALL We Care About Now!
This folder houses our active, 24/7 high-fidelity question and solution extraction pipeline. **Everything you need to read and write is inside this directory.**
- **`question_bank/`**: Verbatim mathematical transcriptions (`question_latex.txt`), worked solutions (`solution.md`), and monochrome vector diagrams (`diagram_generated.svg`) organized cleanly by trial paper and question number folders (`Q01`–`Q16`).
- **`pipeline/`**: The automated Python ingestion, PDF page rendering, and crop scripts.
- **`decisions.md`**: Active technical decisions directly governing the data extraction rules (e.g. Markdown/LaTeX split, 3-scenario solutions standard, Q01-Q10 folder organization).
- **`registry.json`**: The central, machine-readable JSON registry that tracks the extraction status, crops, and review metadata for all trial papers incrementally.
- **`hsc_tikz_agent_skill.md`**: The monochrome drawing and SVG vector generation guidelines.

### 2. `future_plans/` — 🎯 Speculative Future Roadmap & Design
This folder is purely for our future business strategy and speculative app architecture plans. **Do NOT touch or read this folder during current extraction tasks.**
- **`business_strategy.md`**: Outlines our pricing model, direct-to-consumer strategy, founder doctor-career plans, and US AP Calculus BC expansion roadmaps.
- **`app_architecture.md`**: Outlines future software details including DAG node graphs, vision AI direct marking models, and OCR comparative analyses.
- **`research/` & `scratch/`**: Research papers, strategic competitive analyses, and raw notes.

---

## 🚨 CRITICAL RULE FOR ALL AI AGENTS & CO-PILOTS

> [!IMPORTANT]
> **Your scope of operation is strictly limited to the `extraction/` directory.**
> 
> - **UNCONDITIONAL WORKFLOW ADHERENCE**: You must **ALWAYS** strictly follow the formal step-by-step guidelines defined in [.agents/workflows/extract_paper.md](file:///Users/matthew/Digital%20Maths%20Tutoring/digital-dr-du/.agents/workflows/extract_paper.md) for all trial paper extraction, conversational progress tracking (`registry.json`), and diagram/solution reviews.
> - **NEVER** get distracted by files inside `future_plans/`. Do not import them, read them, or modify them.
> - **NEVER** attempt to write business strategies or implement futuristic software components (like node graphs, WeChat pay, or vision marking algorithms) during your shift.
> - **Focus 100%** on transcribing mathematical formulas with perfect LaTeX accuracy, ensuring 100% correct worked solutions, and code-generating elegant, monochrome SVG diagrams in accordance with the rules inside `extraction/`.
