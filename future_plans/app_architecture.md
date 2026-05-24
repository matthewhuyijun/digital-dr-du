# App Architecture & Design — Digital Dr. Du

This document logs our futuristic app software designs, AI models, OCR alternatives, and mathematical node graph abstractions. These decisions are archived here to keep active data extraction workflows clean and focused.

---

## App Design Decision Log

### D2 — Node graph as core abstraction
- **Date**: 2026-04-15
- **Rationale**: Enables question generation without copyright issues, personalized recommendations, and careless mistake tracking. Every feature chains off this data structure.
- **Status**: Accepted

### D3 — AI marks, not rubrics
- **Date**: 2026-04-15
- **Rationale**: Vision AI is now capable enough to mark handwritten math directly, rather than relying on rigid node-based rubric matching. Nodes are for tracking/analysis, not for mechanical marking.
- **Status**: Accepted

### D7 — Question quality via node constraints
- **Date**: 2026-04-15
- **Rationale**: Don't let AI freestyle questions. Constrain it with specific nodes and step-by-step instructions. This ensures quality matches Dr. Du's standard.
- **Status**: Accepted

### D11 — Vision model direct marking, no OCR
- **Date**: 2026-04-16
- **Rationale**: Vision models now support native bounding box coordinates — no need for OCR pipeline. One API call = judgment + feedback + precise coordinates. 7-23x cheaper than Leibniz's OCR+Claude approach. Bypasses OCR text errors (OCR misinterprets equations like 5x²→5×2, dx→dl). Bypasses OCR limitations on handwritten diagrams.
- **Status**: Accepted

### D15 — Foundation = isolated nodes, Hard = node connections
- **Date**: 2026-05-01
- **Rationale**: Foundation questions target 2-3 isolated nodes. Hard questions are paths connecting many nodes — difficulty comes from connections, not individual nodes. This is why directed dependency edges are the core IP: they encode real solution paths. KNN similarity (Leibniz) can't capture this.
- **Status**: Accepted
