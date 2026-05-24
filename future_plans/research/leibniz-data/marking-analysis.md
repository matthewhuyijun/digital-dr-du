# Leibniz Marking System — Deep Analysis

_Sourced from real user attempt data, 21 questions spanning 2026-01-29 to 2026-03-13_

## Data Summary

- **21 total attempts**, 20 with AI validation enabled
- **5/21 correct** (23.8%)
- **108/151 total marks** earned (71.5%)
- **Topics**: MEX-C1 (6), Further Integration (3), ME-C2 (2), MEX-M1 (2), MEX-P1 (2), Complex Numbers (3), MEX-N1 (1), Mechanics (1)
- **Difficulty**: Mostly difficulty 4 (hard), one MCQ at difficulty 3
- **Structure**: 1 MCQ, 20 written (multi-part)

## AI Feedback Structure (The Gold Mine)

Each attempt's `ai_feedback` contains:

```
{
  "pdfUrl": "signed Supabase URL to annotated PDF",
  "pdfPath": "storage path for the validation PDF",
  "feedback": {
    "overall": "text or empty",
    "suggestions": [],
    "workingFeedback": "1-2 sentence summary of what went right/wrong"
  },
  "isCorrect": boolean,
  "reasoning": "AI's chain-of-thought reasoning for the grade",
  "annotations": [
    {
      "page": 1,                    // which page of the student's work
      "type": "correct|error|partial",  // annotation category
      "label": "detailed feedback text with LaTeX ($...$)",
      "boundingBox": {              // exact position on the page
        "x": 0.048, "y": 0.026,
        "width": 0.755, "height": 0.375
      }
    }
  ],
  "partResults": [
    {
      "partLabel": "(a)",
      "maxMarks": 3,
      "marksAwarded": 3,
      "feedback": "per-part detailed feedback with LaTeX"
    }
  ],
  "marksAwarded": 7,               // total marks from AI
  "partialCredit": 70,             // percentage
  "validationFailed": false        // whether AI couldn't process it
}
```

## Annotation Types Observed

- **`correct`**: Positive feedback highlighting what was done right. E.g., "Excellent application of integration by parts", "Correct evaluation of the boundary term"
- **`error`**: Points out mistakes. E.g., "Transcription error: wrote $I_n$ instead of $I_{n-2}$", "Missing differential $dx$", "Incorrect integration formula"
- **`partial`**: Incomplete work. E.g., "You correctly established the initial derivative expression but the simplification is incomplete"

## Key Technical Insights

### 1. Bounding Box System
Every annotation has a `boundingBox` with normalized coordinates (0-1 range) for `x`, `y`, `width`, `height`, plus a `page` number. This means they overlay annotations directly on the student's handwritten work — red/green boxes on the actual page.

### 2. OCR Pipeline
Written answers have `"working_steps": "[OCR_ENHANCED]"` — indicating they run OCR on handwritten photos before the AI marking step. The student's LaTeX-formatted answers in `student_answer` are the OCR output.

### 3. Storage: Supabase
- Validation PDFs stored in Supabase Storage at `validation-pdfs/{user_id}/{question_id}/{pdf_id}.pdf`
- Signed URLs with JWT tokens (temporary access)
- Bucket: `validation-pdfs`
- Supabase project: `qmyohghqywosevwbhygb.supabase.co`

### 4. Part-Level Marking
Each question is broken into parts with individual marks:
- Part (a): 3/3 marks, specific feedback
- Part (b): 1/1 marks, specific feedback
- Part (c): 2/3 marks, specific feedback on what went wrong

This is exactly the "node-level marking" concept — they mark each logical step independently.

### 5. Hints System
- `hints_revealed`: array of hint indices the student looked at (e.g., `[0, 1, 2]`)
- `hints_used_at_submission`: how many hints were visible when they submitted
- `part_hints_revealed`: hints per part, e.g., `{"(a)": [0, 1], "(d)": [0]}`
- One MCQ attempt shows `hints_revealed: []` and `is_correct: false` — student guessed wrong without using hints

### 6. Topic Codes
Uses HSC syllabus codes directly:
- `MEX-C1` = Extension 2 Calculus
- `MEX-M1` = Extension 2 Mechanics
- `MEX-P1` = Extension 2 Proof (inequalities)
- `MEX-N1` = Extension 2 Complex Numbers
- `ME-C2` = Extension 1 Calculus
- `Complex Numbers I/II`, `Further Integration`, `Mechanics` = named topics

### 7. Difficulty Scale
Most questions are difficulty 4 (hardest). One MCQ is difficulty 3. One basic topic is difficulty 1. The student is clearly attempting Extension 2 content at max difficulty.

### 8. The Student
- User ID: `831fd2aa-6936-4886-a30d-c8d9216f908f`
- Solving Extension 2 level problems: reduction formulas, projectile motion with air resistance, Cauchy-Schwarz inequality proofs
- 71.5% overall accuracy at difficulty 4 — strong but makes computational/transcription errors
- Typical errors: dropping coefficients, transcription mistakes (u² → u), integration formula mistakes

## What This Tells Us About Leibniz's System

### Strengths
1. **Granular feedback**: Per-part, per-step annotations with bounding boxes on the actual work
2. **LaTeX-rendered math in feedback**: Feedback contains proper math notation
3. **OCR → AI pipeline**: Handwritten → OCR → LaTeX → AI marking works end-to-end
4. **Signed PDF output**: Generates annotated PDFs as a deliverable
5. **Hints system**: Students can reveal hints before/after submission

### Weaknesses / Opportunities
1. **No 错题本**: Each attempt is standalone — no cross-question mistake tracking
2. **No node-level error frequency**: Can't see "you always mess up integration by parts coefficients"
3. **No recommendation engine**: After marking, nothing suggests what to practice next
4. **OCR quality unknown**: The `student_answer` fields look like clean LaTeX — unclear if OCR is actually good on messy handwriting
5. **Feedback is generic**: "Excellent work on part (a)" is nice but doesn't connect to a learning journey
6. **No parent visibility**: Nothing here shows a parent dashboard or progress tracking
7. **No careless mistake pattern detection**: The transcription errors (u² → u) are a perfect example — a system should flag "you frequently drop exponents"

## Implications for Digital Dr. Du

Everything Leibniz does well (AI marking, per-part feedback, annotated PDFs) we can replicate — it's just vision API + prompt engineering. What they DON'T do is where our moat lives:

1. **错题本 across all questions** — track mistakes over time, not just per-question
2. **Node-level error frequency** — "you fail at coefficient management 73% of the time"
3. **Careless mistake detection** — flag transcription errors vs. conceptual errors
4. **Recommendations** — "do these 5 questions to fix your weak nodes"
5. **Parent dashboard** — the discipline system parents pay for
6. **Works with ANY question source** — not just their bank, but Dr. Du booklets, school homework, etc.

## OCR Error Analysis (critical finding)

From the annotated PDF (`validation-pdf-annotated.pdf`), comparing OCR output vs actual handwriting on a correct answer that scored 4/4:

| OCR read | Student wrote | Type of error |
|----------|--------------|---------------|
| `\text{et}` | `\text{let}` | Dropped character |
| `5 \times 2` | `5x^2` | Symbol confusion (x² → × 2) |
| `[ = \int` | `I = \int` | Letter-symbol confusion |
| `\tan^2 x` | `\tan^{-1}x` | Superscript error (-1 → 2) |
| `dl` | `dx` | Character confusion (x → l) |

**`latexConfidence: 0.82`** — consistent across two submissions of the same question. Suggests Mathpix-like engine with known ~18% uncertainty on handwritten math.

**Implication**: Their entire AI marking pipeline depends on OCR accuracy. If OCR reads `5x²` as `5 × 2`, the AI is evaluating incorrect input. In this case the AI was smart enough to infer the correct meaning, but on harder questions or more ambiguous handwriting, OCR errors would cause false negatives.

## Vision Model Pricing Comparison (2026-04-16)

Per-attempt cost comparison for marking one handwritten math page (~1500 input tokens + ~500 output tokens):

| Approach | Service | Cost/attempt | Cost/month (30K attempts) |
|----------|---------|-------------|--------------------------|
| Leibniz way | Mathpix OCR ($0.002) + Claude Sonnet text ($0.012) | ~$0.014 | ~$420 |
| Vision direct | **Gemini 2.5 Flash** | ~$0.0017 | **~$51** |
| Vision direct | **Qwen2.5-VL-32B** | ~$0.0006 | **~$18** |
| Vision direct | Gemini 2.5 Flash-Lite | ~$0.0004 | ~$12 |
| Vision direct | Gemini 3 Flash | ~$0.0023 | ~$69 |

**NOTE**: Prices will keep dropping. Do NOT pin to a specific model. Re-evaluate at build time (post-HSC). Current best candidates (2026-04): Gemini 3 Flash, Gemini 3.1 Flash Lite, Qwen3.5 VL variants.

**Conclusion**: Vision models are **8-23x cheaper** than Leibniz's OCR+Claude pipeline. And they're more accurate (no OCR errors). No reason to use OCR when vision models exist.

**Selection criteria (not model name)**: (1) native bounding box support, (2) strong math reasoning, (3) cheapest on OpenRouter at build time, (4) WeChat pay support. **ZERO chance of OpenAI or Anthropic** — too expensive, no advantage for marking.

## Bounding Box Capability (2026-04-16 web research)

**Gemini 2.0/2.5**: Native bounding box support. Returns `[y0, x0, y1, x1]` normalized to 0-1000. Gemini 2.5 also returns contour masks (not just rectangles). Custom instructions work without training.

**Qwen2.5-VL**: Built-in bounding box and point detection. Top-tier on OCRBench_v2 and DocVQA. Designed for document understanding.

**DeepSeek-OCR**: Returns structured output with bounding boxes for handwritten notes and math content.

**GPT-4o**: Can attempt coordinates but accuracy is very poor — 5/200 attempts accurate.

**Claude**: Does NOT support native bounding boxes. Refuses to provide coordinates.

**Conclusion**: Vision models can now replace the entire OCR→text AI pipeline in one call. Gemini Flash ($0.002) + native bounding boxes = cheaper, simpler, more accurate than Leibniz's OCR ($0.002) + Claude text ($0.012) approach.

## Marking System API Response Format

```json
{
  "success": true,
  "data": {
    "pdfUrl": "signed Supabase URL",
    "pdfPath": "storage path",
    "marksAwarded": 4,
    "totalMarks": 4,
    "isCorrect": true,
    "feedback": "Formatted markdown with LaTeX ($...$) — starts with 'Marks Awarded: X/Y'",
    "reasoning": "1-sentence AI reasoning",
    "extractedLatex": "OCR output as LaTeX string",
    "latexConfidence": 0.82,
    "annotations": [
      {
        "page": 1,
        "type": "correct|error|partial",
        "boundingBox": {"x": 0.0, "y": 0.0, "width": 0.0, "height": 0.0},
        "label": "Feedback text with LaTeX"
      }
    ],
    "pageCount": 1,
    "originalSizeBytes": 326356,
    "compressedSizeBytes": 326356
  }
}
```

Note: `extractedLatex`, `latexConfidence`, `pageCount`, `originalSizeBytes`, `compressedSizeBytes` only appear in the submission response, not in the historical attempts list.
