# Leibniz Research Data

_All competitor intelligence files for Leibniz Education, collected 2026-04-15 to 2026-04-16._

## Files Index

### Source Data (from Matthew's browser)
| File | Description |
|------|-------------|
| `marking-response-data.rtf` | Raw RTF from DevTools — 21 user attempts with full AI feedback |
| `marking-response-data.json` | Cleaned JSON version of above (parsed from RTF) |
| `marking-response-submission.json` | API response from a single marking submission (OCR + AI feedback) |
| `marking-response-second-attempt.json` | Second submission response for same question (different PDF, same OCR) |
| `question-page-cbe8162b.html` | HTML source of a Leibniz question page (Next.js App Router, client-rendered) |
| `validation-pdf-annotated.pdf` | The actual annotated PDF Leibniz generates — student work + green/red bounding boxes + LaTeX feedback |
| `user-attempts-full.json` | Complete 24 user attempts with full AI feedback (supersedes marking-response-data.json) |
| `grade-models-list.json` | Leibniz's AI model selection list — 8 models, default DeepSeek, user-selectable |
| `marking-response-raw.txt` | Failed parse attempt excerpt (kept for debugging) |

### Analysis Files
| File | Description |
|------|-------------|
| `marking-analysis.md` | **Deep analysis** — data summary, AI feedback structure, annotation types, tech insights, OCR error analysis, vision model pricing comparison |
| `csp-tech-stack.md` | Tech stack extracted from Content-Security-Policy header |

### Pre-existing (from earlier session)
| File | Description |
|------|-------------|
| `analysis.md` | Earlier graph/node analysis |
| `hierarchy.json` | Leibniz's syllabus hierarchy (scraped) |
| `idea-graph-full.json` | Full node+edge graph data (3530 nodes, 23538 edges) |

## Key Findings Summary

1. **OCR pipeline**: Handwritten photo → Mathpix-like OCR → LaTeX → AI (text) → annotated PDF
2. **OCR is the weak link**: 5 errors found in a single correct answer (`5x²` → `5 × 2`, `tan⁻¹` → `tan²`, `I` → `[`, `dx` → `dl`, `let` → `et`)
3. **Vision model direct approach is 8-23x cheaper** and eliminates OCR errors entirely
4. **Recommended**: Gemini 2.5 Flash or Qwen2.5-VL via OpenRouter (~$0.0006-0.002/attempt)
5. **Tech stack**: Supabase (everything), Vercel, Stripe, Google OAuth, Calendly (B2B)
6. **AI models**: 8 in backend config (DeepSeek, Gemini, Claude, GPT, Kimi K2). Default is DeepSeek V3. Students don't choose — internal config only.
7. **OCR likely Mathpix**: `latexConfidence` field is Mathpix-specific. Quality varies with photo quality, not service quality.
8. **No moat**: No 错题本, no cross-question tracking, no recommendation engine, no careless mistake pattern detection, no duplicate submission detection
