# History — Digital Dr. Du

Full record of all discussions, analysis, and superseded ideas. Current state is in `memory/project_digital_dr_du.md`. Active decisions in `decisions.md`.

---

## 2026-04-15 — Initial Idea

### Core Innovation: Node Graph
Decompose every math question into a graph of nodes (skills) and edges (dependencies). Example: substitution → trig substitution → split integral → reverse chain rule. Nodes can branch. This avoids copyright — extract patterns, generate new questions. The "content factory."

### 6 Product Components
1. Self-learning guides — AI-written textbook, algebra → Ext 2
2. Question bank + AI marking via photo (vision model direct, no OCR)
3. External question upload — photo any Q, AI extracts nodes, adds to profile
4. Personalized 错题本 — tracks from start to HSC, careless mistakes per node
5. Parent dashboard — questions done, time, progress
6. Discipline system — weekly tests, accountability

### Business Model
$20 AUD/mo, $200/yr. Target 4000 subs (Dr. Du volume) = $80K AUD/mo ≈ $960K AUD/yr. One-person company, AI does everything.

### Positioning
Absorbs Dr. Du, doesn't compete. Students with AND without tutors use it. To C only — sell to parents. Free content, paid intelligence.

---

## 2026-04-15 — Question Generation Strategies

**Track 1 — Hard Questions (Ext 1/2):**
Source globally: China 高考, UK A-Level, India IIT-JEE, Japan, Germany, France, Russia. AI extracts node graph → adapt to HSC ("套马甲"). Creative, unique, higher cost.

**Track 2 — Foundation (代码生成):**
Simple topics (factoring, basic algebra, simple integrals). 2-3 nodes max. Code-generated, template-based, parameterized. Thousands at near-zero cost.

---

## 2026-04-15 — Two-Part Architecture

**Part 1 — AI Content Factory (users don't see):**
Constantly produces questions, tutorials, answers. Hard Qs: global sourcing → node extraction → HSC adaptation. Basic Qs: code gen. Guides: AI from node graph.

**Part 2 — User Product (users interact with):**
Learn → Practice → Photo → AI mark → Review 错题本. Recommendations from weak nodes. Parent dashboard. Weekly tests. Discipline system.

---

## 2026-04-15 — Tech Decisions

- **Main backend**: Supabase (DB, auth, everything)
- **Image storage**: Cloudflare R2 (cheaper than Supabase for images)
- **AI API**: OpenRouter (WeChat pay, model-agnostic)
- **Marking**: Vision model direct (NOT OCR+text). One API call = judgment + feedback + bounding box coordinates. 7-23x cheaper than Leibniz's OCR+Claude pipeline.
- **Model**: Cheapest capable vision model on OpenRouter at build time. Selection: (1) native bounding boxes, (2) strong math reasoning, (3) cheapest, (4) WeChat pay. Candidates (2026-04): Gemini 3 Flash, Gemini 3.1 Flash Lite, Qwen3.5 VL. ZERO chance OpenAI/Anthropic — too expensive, no advantage.
- **Platform**: Website-first (desktop/iPad). Not an app initially.
- **Data model**: PostgreSQL adjacency list. Node/Edge/Question entities. Nodes global with syllabus_tags.

---

## 2026-04-15 — Dr. Du Replication (3 pillars)

1. **A/B/C Class System** — ranked by progress/performance. Discord server for community.
2. **Hellish Discipline** — parents see everything. Core reason parents pay.
3. **Weekly Booklets** — PDF, free download, mandatory completion. Same pressure as in-person.

---

## 2026-04-15 — Matthew's Background & Elite Acceleration

- Came from China with strong algebra, competitive mindset. Self-taught Ext 2 in Year 10, finished Year 11-12 in one year.
- Core thesis: **higher-level practice subsumes lower-level skills**. If you can do Ext 2, you ace Year 10/11 automatically.
- "You think Dr. Du is fast? You come to me."
- Product is for students who want to be the best, not just keep up.

---

## 2026-04-16 — Leibniz Competitor Deep Dive

**Marking pipeline**: photo → OCR (Mathpix, `latexConfidence: 0.82`) → LaTeX → text AI → annotated PDF. OCR has errors: 5x²→5×2, tan⁻¹→tan², dx→dl.

**Tech stack**: Supabase, Vercel (Next.js), Stripe, Google OAuth, Calendly, OpenRouter.

**8 AI models** in backend config. Default: DeepSeek V3 (cheapest). Students don't choose.

**Key diff**: B2B to schools vs our To C. 10+ people vs 1. 800K nodes (ML/KNN) vs our directed dependency edges. No 错题本, no cross-question tracking, no recommendation engine.

**Leibniz has NO moat**: marking = OpenRouter API + prompt, graph = downloadable from their website. Our moat: 错题本 data, real dependency edges, black box, VC-proof pricing.

Full competitor analysis in `research/_competitors-leibniz.md`. Raw scraped data in `research/leibniz-data/`.

---

## 2026-04-15 — Pre-HSC Pause

Everything recorded. HSC is the only priority. Build after final exam. "If I succeed, maybe I will be Dr. Hu."

---

## 2026-05-01 — US Expansion & Philosophy Refinement

### Key Decisions (see decisions.md D12-D16):
- **Math-only**: Smarter to expand geographically (HSC → AP) than to new subjects. Physics/chemistry = new graphs + paid teachers, not capital-efficient. Previous 数理化 bundle plan REVERSED.
- **US Phase 2**: AP Calculus BC as flagship, only after Sydney is profitable. No SAT/ACT/state test prep needed. Target Chinese-American families. 60-70% node graph reuse.
- **Foundation vs Hard clarified**: Foundation = isolated nodes (2-3). Hard = connections of nodes into paths. Difficulty comes from connections, not individual nodes. This is why directed dependency edges are the core IP.
- **Elite acceleration as product filter**: Don't cater to low-tier exams. Strong foundations make everything below automatic.
- **Tiger parent retention**: Students don't need to love us. Parents need the dashboard to enforce study. Dashboard = their leverage. They renew. Duolingo-style positive feedback (streaks, XP, instant marking) is garnish, not the engine.
- **Lifetime side career**: Run alongside medicine. Sustainable, no exit pressure.
- **Stripe Tax**: Handles US sales tax + AU GST for cross-market To C.

### Previous AP scope changed:
AP was originally "unlikely unless HSC super success." Now: confirmed Phase 2 after Sydney.
