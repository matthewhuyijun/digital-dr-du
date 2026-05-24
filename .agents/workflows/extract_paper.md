# HSC Trial Paper Extraction Workflow

> [!IMPORTANT]
> **🎯 THE ULTIMATE GOAL**
> Your absolute, non-negotiable target is to transcribe **100% of all questions and worked solutions** (verbatim text, mathematical formulas, and inline marks) from the selected trial examination PDFs into a high-fidelity LaTeX/Markdown database, accompanied by mathematically precise monochrome vector diagrams (`diagram.svg`).
> 
> - **Ingestion (Step 2) is only the means**: Running the Python pipeline only generates raw visual assets in `_temp_questions` and `_temp_solutions`. This is only 1% of the work.
> - **The AI Agent does 99% of the work**: You MUST read the rendered reference PNG pages (even if they are scanned or handwritten) and manually transcribe every single question and solution into LaTeX.
> - **Stopping at `raw_extracted` is a failure**: You must complete the full transcription (Step 4) and diagram generation (Step 5) to write `question.md` and `solution.md` under the nested folders and set the paper status to `transcribed`!

> [!NOTE]
> **📂 OUTPUT STRUCTURE**
> Save all output files under the 4-level canonical hierarchy:
> `extraction/question_bank/<course>/<year>/<school_suffix>/Qxx/` (and sub-folders for parts like `a/`, `b/` if applicable):
> - `question.md` (verbatim question text with inline marks in LaTeX)
> - `solution.md` (step-by-step LaTeX worked steps and AI Vision grading guidelines)
> - `diagram.svg` (monochrome black SVG code, only if a diagram exists)
> - `diagram_reference.png` (raw crop from PDF, visual reference only)

> [!IMPORTANT]
> **SOLE SOURCE OF TRUTH: `registry.json`**
> - **NO MARKDOWN DASHBOARD**: We do **NOT** use, write, or maintain any markdown dashboard files like `extraction_progress.md`. It has been completely deprecated and deleted.
> - **REGISTRY IS THE BRAIN**: All trial papers, extraction states, crops, and review metadata are stored strictly in `extraction/registry.json`.
> - **CONVERSATIONAL HUMAN-IN-THE-LOOP**: All review tables, diagram audits, and question edits are presented and approved **directly inside the chat window** with Matthew. Do not expect Matthew to read or edit any markdown file tables.

---

## 📊 PAPER STATUS LIFECYCLE — REFERENCE TABLE

Every paper in `registry.json` has a `status` field. The only valid values and their exact meanings are:

| Status | Meaning | Next Action |
|:---|:---|:---|
| `pending` | PDF exists, nothing has been done yet | Ready to be selected for extraction |
| `processing` | Extraction script is currently running | Set automatically at start of Step 2 |
| `raw_extracted` | PDF has been split, pages rendered, diagram crops saved | Ready for transcription (Step 4) |
| `transcribed` | All `question.md`, `solution.md`, and `diagram.svg` files written | Ready for Matthew's diagram review (Step 6) |
| `approved` | Matthew has reviewed and approved all diagrams | Fully complete — do not touch |
| `failed` | Extraction crashed — `feedback` field contains the error traceback | Needs investigation before retry |
| `needs_review` | A specific question has a flagged issue (blurry diagram, math ambiguity) | Present to Matthew in chat for resolution |

**Lifecycle flow**:
```
pending → processing → raw_extracted → transcribed → approved
                              ↓
                           failed  (if crash)
```

## 🔌 SESSION STARTUP PROTOCOL

At the **start of every session**, before doing anything else, run:
```bash
python3 extraction/registry_tool.py summary
```
This prints the live count of papers in each status. Report the summary to Matthew in the chat so he has full visibility before approving any extraction run.

---

## 🚨 CRITICAL RULES & CONSTRAINTS

1. **NO UNSANCTIONED RUNS**:
   - **NEVER** run bulk extraction scripts or test runners blindly in the background without explicit authorization.
   - **Exception**: Scheduled automated runs triggered by the background scheduler sidecar are authorized, provided they strictly read and respect the limits in [schedule_config.json](file:///Users/matthew/Digital%20Maths%20Tutoring/digital-dr-du/extraction/schedule_config.json) and follow the selection heuristics.
   - For manual runs in the chat, you must first propose the exact scope (Course, Year, School Name, Number of papers, Expected duration) in the chat and obtain Matthew's explicit approval (e.g. "YES") before invoking any extraction processes.

2. **PROTECT MATTHEW'S FEEDBACK**:
   - Do **NOT** overwrite, wipe out, or discard any manual feedback, review comments, or approved statuses in `registry.json`.
   - All state updates must be strictly incremental and non-destructive.

3. **CONVERSATIONAL COLLABORATION**:
   - Do **NOT** create or maintain Markdown tables or force Matthew to change statuses in files.
   - The entire loop (progress reporting, showing diagrams to review, collecting feedback, and fixing SVG codes) must be conducted directly in the chat window.

---

## 📋 SCHEDULED DAILY AUTOMATED RUN PROTOCOL

The background scheduler sidecar runs automatically at `01:00 AM` daily to extract pending papers. When triggered, the agent must perform the following actions:

1. **Read Configuration**:
   - Open and read [schedule_config.json](file:///Users/matthew/Digital%20Maths%20Tutoring/digital-dr-du/extraction/schedule_config.json) to retrieve the limits:
     - `ext1_papers_to_extract`: Count of Extension 1 papers to process.
     - `ext2_papers_to_extract`: Count of Extension 2 papers to process.
2. **Apply Selection Heuristic**:
   - Query [registry.json](file:///Users/matthew/Digital%20Maths%20Tutoring/digital-dr-du/extraction/registry.json) to identify all papers currently in the `"pending"` status.
   - Sort the pending papers for each course by year (oldest first, e.g. 2024 before 2025) and then by school name alphabetically.
   - Select exactly the top N papers for Extension 1 and top M papers for Extension 2 according to the counts in `schedule_config.json`.
3. **Execute Ingestion & High-Fidelity Transcription**:
   - For each selected paper, set its status in the registry to `"processing"`, and run the Python ingestion process to extract raw assets (`_temp_questions`, `_temp_solutions`, and diagram crops), which sets the status to `"raw_extracted"`.
   - **CRITICAL TRANSCRIPTION REQUIREMENT**: The Python script only generates raw image crops and rendered pages. It does NOT write any questions or solutions.
   - You (the AI Agent) must then read those rendered PNG reference pages and crops, and manually execute **Step 4 (LaTeX Transcription)** and **Step 5 (Code-Generate Black Diagrams)** for ALL questions in the paper.
   - Create directories (e.g., `Q01`–`Q10` flat folders, `Q11`–`Q16` with sub-folders for part `a`, `b`, etc.) and write the final `question.md`, `solution.md` (Markdown + LaTeX formatted), and any TikZ `diagram.svg` files under the canonical nested structure.
   - Once all questions are fully written, update the paper status in the registry to `"transcribed"`.
4. **Summary Posting**:
   - Once all selected papers are fully transcribed, print a clean and beautiful summary table of all processed papers, listing their old status, new status (`transcribed`), and output paths in the chat window.

---

## 📋 SCANNED PAPER PROTOCOL (SPP) - TECHNICAL SPECIFICATION

This protocol defines the exact technical execution path when a paper is detected to be purely scanned (i.e. contains no digital text layer or vector graphics).

1. **AUTOMATIC DETECTION TRIGGER**:
   - During Step 2 (Ingestion), if the extracted text from pages 1–5 is completely empty (`""`) or contains less than 50 characters, the paper is flagged as scanned.
   - The agent must set `"scanned": true` in `registry.json` for that paper.

2. **PAGE SPLIT FALLBACK**:
   - The split heuristic will fail due to lack of text. The agent must check the registry or chat history for a manually specified page split. If none is specified, fall back to the standard `num_pages // 2 + 1` solution start page and log a warning: `"[SPP Warning]: Scanned paper detected. Falling back to default split."`

3. **DIAGRAM HARVESTING (RASTER-TO-VECTOR DETECT & CROP)**:
   - Since `pdfplumber` vector coordinates will return 0 diagrams, the agent is technically **forbidden** from skipping the diagrams.
   - The agent must execute a cropping PIL script (located in scratch) to crop diagrams visually from the rendered page PNGs based on pixel coordinates, OR immediately schedule the question for **Visual-to-SVG Reconstruction** (re-drawing based on visual reference page).

4. **MULTIMODAL VISUAL TRANSCRIPTION PROTOCOL**:
   - When transcribing questions (`question.md`) and solutions (`solution.md`), the agent must read the scanned handwriting/formulas directly from the rendered page PNGs.
   - You must strictly enforce **Scenario C** (transcribe from scratch) and append a specific attribution note: `*Note: Transcribed from scanned source via AI Vision.*`

---

## 🚨 HUMAN-IN-THE-LOOP (HITL) ISSUE FLAGGING PROTOCOL

This protocol defines how the agent must technically flag and escalate issues (diagram blurriness, math ambiguities, source contradictions) for Matthew's conversational review.

1. **TRIGGERING AN ISSUE FLAG**:
   - If you encounter:
     - Mathematical ambiguities in scanned handwriting.
     - Extracted diagrams that are extremely low-resolution or physically distorted.
     - Contradictory steps or clear errors in the marking guidelines.
   - You must technically set the question's status in `registry.json` to `"needs_review"`.
   - You must write a detailed, technical explanation of the problem inside the `"issue"` field of `registry.json` for that specific question.

2. **PRESENTATION SYSTEM**:
   - When Matthew asks *"What issues or diagrams do I need to review?"*, read the registry and retrieve all questions marked as `"needs_review"` or containing a non-empty `"issue"` field.
   - Format them clearly in the chat with absolute file paths to the raw crops and the generated SVGs so Matthew can click and view them instantly in his markdown previewer.

3. **CLOSING THE RESOLUTION LOOP**:
   - Once Matthew provides the solution in the chat (e.g. *"Draw it with a dashed line"*), execute the fix in the SVG/LaTeX code.
   - Update the status in `registry.json`, clear the `"issue"` field, and report back to Matthew with the updated file link.

---

## 🛠 WORKFLOW STEPS

### 1. Pre-Run Discuss & Align
- **Action**: Check `registry.json` for pending papers. In the chat, discuss with Matthew to align on what papers to extract.
- **Batch Command Protocol**: 
  - If Matthew says a batch command (e.g. *"Extract 5 papers from Extension 1"*), you must **NOT** start extracting immediately.
  - Instead, query `registry.json` for `pending` papers in E1.
  - Apply the **Oldest-First & Alphabetical Selection Heuristic**: Select the oldest year (e.g., 2024 first) and sort the pending schools alphabetically. Take exactly the top N papers.
  - Present the selected list clearly in the chat (e.g. *"Matthew, I proposed the following 5 E1 papers for extraction: [List]. Total estimate: 2 minutes. Do you approve?"*) and explicitly wait for his **"YES"** before triggering the run.
- **Verification**: Wait for Matthew to say "YES" or authorize the run before proceeding to Step 2.

### 2. Smart Ingestion & "Doing/Done" Tracking
- **Action**: For the authorized papers, execute `run_single_test_paper.py` or the incremental script.
- **Doing State**: Immediately before processing a paper, mark its status in `registry.json` as `"processing"`.
- **Done State**: Upon successful extraction, change its status in `registry.json` to `"raw_extracted"` (or `"failed"` with the error traceback if it fails).
- **Extraction Rules**:
  - Locate PDF, run the smart split heuristic to find the boundary of Questions and Solutions.
  - Crop graphical diagrams with **excess padding (loose margins)** to prevent coordinate/label clipping.
  - Render whole reference pages as PNGs.

### 3. Directory Structure & File Organisation

> [!IMPORTANT]
> **CANONICAL FOLDER STRUCTURE — ALL AGENTS MUST FOLLOW THIS EXACTLY.**

The `question_bank/` directory is organised in **4 levels** as follows:

```
question_bank/
├── ext1/                          ← Course: always "ext1" or "ext2"
│   └── 2024/                      ← Year
│       └── Baulkham_Hills_3U/     ← School name — 100% identical to the source PDF folder name. DO NOT rename.
│           ├── Q01/               ← Section I: Multiple Choice (Q01–Q10)
│           │   ├── question.md
│           │   └── solution.md
│           ...
│           └── Q11/               ← Section II: Free Response (Q11 onwards)
│               ├── a/             ← One sub-folder per letter part (a), (b), (c) …
│               │   ├── question.md
│               │   ├── solution.md
│               │   ├── diagram.svg            ← Code-generated SVG (ONLY if this part has a diagram)
│               │   └── diagram_reference.png  ← Raw crop from PDF (visual reference only, never edited)
│               └── b/
│                   ├── question.md
│                   └── solution.md
└── ext2/
    └── 2024/
        └── Ascham_4U/
            └── ...
```

> [!NOTE]
> **Diagram placement rule**: `diagram.svg` and `diagram_reference.png` always live in the **same folder as the `question.md` they belong to** — never in a parent folder. If a question has no diagram, do not create these files.

**Sub-part rules (STRICTLY ENFORCED)**:
- **Section I Q01–Q10** (Multiple Choice): No sub-parts. Each question gets its own flat `Q01/` folder containing `question.md` and `solution.md`.
- **Section II Q11+**: If a question has lettered parts `(a)`, `(b)`, `(c)` — create **one sub-folder per letter** inside the question folder.
- **Roman numeral sub-parts `(i)`, `(ii)`, `(iii)`** — these are **NEVER** given their own sub-folder. They always live inside the parent part's `question.md` and `solution.md` files.

---

### 4. LaTeX Transcription (Questions & Answers)

**Question Format (`question.md`)**:

Transcribe each question in **Markdown + LaTeX** (NOT plain `.txt`). The file must start with a heading that includes the question number and its total marks. If the source specifies marks at the sub-part level `(i)/(ii)`, include those marks inline as well.

Template for a Section I (MC) question:
```markdown
## Question 3 — 1 mark

Which expression is equal to $\cos 2\theta$?

**(A)** $1 - 2\sin^2\theta$
**(B)** $2\cos\theta - 1$
**(C)** $\sin^2\theta - \cos^2\theta$
**(D)** $1 + 2\cos^2\theta$
```

Template for a Section II part with roman numeral sub-parts (marks per sub-part if provided):
```markdown
## Question 11(b) — 4 marks

Let $f(x) = \ln(x^2 + 1)$.

**(i)** *(1 mark)* Find $f'(x)$.

**(ii)** *(3 marks)* Hence evaluate $\displaystyle\int_0^1 \frac{2x}{x^2+1}\,dx$.
```

> [!IMPORTANT]
> - If the source specifies marks for `(i)`/`(ii)`, **always include them** as `*(N mark/marks)*` inline after the sub-part label.
> - If the source only gives a total mark for the whole part (e.g. 4 marks), put the total in the `##` heading only — do not invent per-sub-part marks.
> - **Never use `question_latex.txt`** — the canonical filename is always `question.md`.

**Solution Format (`solution.md`)**:

Transcribe step-by-step worked solutions using **Markdown + LaTeX math blocks** (`$ ... $` inline, `$$ ... $$` display). Use `### Part (i)` / `### Part (ii)` headings to separate roman-numeral sub-parts within one solution file.

- **Correction Scenarios (Attributions)** — place the note on the **first line** of the relevant part's solution, in italics:
  - *Scenario A (Source has error)*: `*Note: Corrected a mathematical error in the source — [describe error].*`
  - *Scenario B (Source has final answer only)*: `*Note: Source provided final option/answer only; worked steps generated by AI.*`
  - *Scenario C (Source solution is missing/illegible)*: `*Note: Source solution missing/illegible; worked steps generated by AI.*`

Template — **Section I (MC) solution**:
```markdown
## Solution — Question 3

**Answer: (A)**

$$\cos 2\theta = 1 - 2\sin^2\theta$$

Options (B), (C), (D) are algebraically incorrect double-angle identities.
```

Template — **Section II free-response solution** with roman-numeral sub-parts:
```markdown
## Solution — Question 11(b)

### Part (i)

$$f'(x) = \frac{2x}{x^2 + 1}$$

### Part (ii)

*Note: Source provided final answer only; worked steps generated by AI.*

Using the result from Part (i):

$$\int_0^1 \frac{2x}{x^2+1}\,dx = \Big[\ln(x^2+1)\Big]_0^1 = \ln 2 - \ln 1 = \ln 2$$
```


**Marking Criteria**:

If the source paper or answer sheet explicitly provides marking criteria (e.g. circled marks `②`, `③`, text like `"1 mark for..."`, or a criteria table), transcribe that information **faithfully and verbatim** — preserving the exact mark allocations and conditions exactly as written in the source. Place it at the end of the relevant `solution.md` under the heading `🚨 Marking Guidelines for AI Vision Grading`.

> [!IMPORTANT]
> **NEVER** invent, estimate, or add any marking criterion that is not explicitly written in the source document. Every line you record must have a direct, visible counterpart in the source. Different papers express criteria differently — that is fine. Just faithfully extract what is there. If the source provides nothing → **omit this section entirely**.

### 5. Code-Generate Pure Black Diagrams
- **Action**: For questions requiring diagrams, write pure black monochrome SVG/TikZ illustrations according to `hsc_tikz_agent_skill.md`.
- **Formatting Rules**:
  - Use exact mathematical models (e.g. true parabolas, true projectile equations).
  - Use Times New Roman italic for math labels, Inter for sans-serif text.
  - **NEVER** write "Diagram not to scale" or "not to scale".
- **Reference Crop Copying**: If a question has an SVG diagram, you **MUST** find the original raw cropped diagram (typically named e.g. `page_xx_diagram_xx.png` in the paper's root or temp folder) and copy it into the same nested folder as the SVG, named exactly **`diagram_reference.png`** for side-by-side comparison.

### 6. Dialogue-Driven Review Loop
- **Action**: When Matthew asks "What do I need to review?" or "Show me diagrams to review":
  - Read `registry.json` to find transcribed papers with diagrams.
  - Present a highly readable list in the chat with absolute file links to the original crops (`diagram.png`) and generated SVGs (`diagram_generated.svg`).
  - Listen for Matthew's feedback in the chat (e.g., "Fix label X on Sydney Boys Q14").
  - Auto-apply the changes to the SVG code, update the status in `registry.json`, and report back with the updated SVG link.
