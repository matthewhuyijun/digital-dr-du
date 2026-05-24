# Decisions — Digital Dr. Du Question Bank

This document logs our active technical and structural decisions directly governing the question bank data format, directory organization, and mathematical transcription rules.

---

## Technical Decision Log

### D1 — Target HSC first, AP later
- **Date**: 2026-04-15
- **Rationale**: User is an HSC student — deep understanding of the curriculum. HSC is a well-defined, bounded market. AP is a future expansion, not the starting point.
- **Status**: Accepted

### D17 — Question extraction is the absolute first step of the grand goal
- **Date**: 2026-05-24
- **Rationale**: The core priority at this stage is the high-fidelity transcription and extraction of questions (verbatim text and math formulas) from the trial PDFs. Future agents must focus entirely on this foundation first. Do not design or build advanced features prematurely.
- **Status**: Accepted

### D18 — Q01-Q10 (Section I) must be organized in separate directories
- **Date**: 2026-05-24
- **Rationale**: Multiple Choice questions 1-10 must be extracted into their own individual folders (`Q01` to `Q10`) just like Section II (`Q11` to `Q16`). This maintains high-quality file organization and consistency across the repository.
- **Status**: Accepted

### D19 — Markdown and LaTeX formatting standards
- **Date**: 2026-05-24
- **Rationale**: For questions (`question_latex.txt`), use pure LaTeX math syntax. For solutions (`solution.md`), use standard Markdown structure enclosing LaTeX equations (`$ ... $` and `$$ ... $$`) for a clean rendering split.
- **Status**: Accepted

### D20 — Concise 3-scenario worked solutions system
- **Date**: 2026-05-24
- **Rationale**: Ensure mathematical correctness across **all questions (both Section I Multiple Choice Q01-Q10 and Section II Free Response Q11-Q16)**. When source worked solutions/marking schemes have errors, correct them and add a concise note. When source only provides a final answer/option or is missing/illegible (such as unrecognized handwriting), write high-quality worked steps and flag them with a simple, italicized one-line note (`*Note: ...*`) at the top, avoiding verbose or fancy visual components.
- **Status**: Accepted

### D21 — Canonical question_bank folder hierarchy
- **Date**: 2026-05-24
- **Rationale**: The `question_bank/` directory must follow a strict 4-level hierarchy: `course/year/school/question`. Course folders are named exactly `ext1` or `ext2`. Year folders are the 4-digit year (e.g., `2024`). School folders use **100% the same name as the source PDF folder** (e.g., `Baulkham_Hills_3U`) — do not rename or strip suffixes. Section II questions (Q11+) with lettered parts `(a)`, `(b)`, `(c)` get one sub-folder per letter. Roman numeral sub-parts `(i)`, `(ii)`, `(iii)` are **never** given sub-folders — they live inside the parent part's files.
- **Status**: Accepted

### D22 — question.md replaces question_latex.txt
- **Date**: 2026-05-24
- **Rationale**: Questions must be written in **Markdown + LaTeX** (`.md`), not a plain `.txt` file, to match the same Markdown+LaTeX convention used for `solution.md`. The filename is always `question.md`. This unifies the format across questions and solutions for consistent rendering.
- **Status**: Accepted

### D23 — Marks labelled per question and per sub-part
- **Date**: 2026-05-24
- **Rationale**: Each `question.md` heading must state the total marks for that question/part. If the source explicitly assigns marks at the roman-numeral sub-part level `(i)`/`(ii)`, those marks must also be included inline as `*(N mark/marks)*` directly after the sub-part label. If the source does not specify per-sub-part marks, only the total is shown in the heading — marks must never be invented or estimated.
- **Status**: Accepted

