---
last_updated: 2026-04-16
---

# Competitor: Leibniz Education

## Company Overview
- **Founder**: Michael Shen (99.95 ATAR, dropped out of uni, dropped $60K scholarship)
- **Website**: start.leibniz.com.au
- **Team**: ~10+ people (SWEs: Ethan Ong, Rawnak Hossain Deepto, Oliver Nguyen; Analysts: Joe Kerruish, Joshua Jia, Rahul Desai; Growth: Bethany Leong in Victoria)
- **Funding**: VC-backed, actively seeking investors (flew to Melbourne to meet investors)
- **Status**: V3 launched Feb 2, 2026. 1000+ new users week one, 600 questions/day, #42 on App Store

## Technical Approach
- **Knowledge space**: 800,000+ nodes built from 250,000+ question corpus
- **Node analysis**: Novel linear algebra techniques and ML — NOT LLM-based. They understand structure, hierarchy, and connections between nodes mathematically
- **Question generation**: Each question combines, subverts, and reconstructs ideas — mathematically optimised for novelty, difficulty, and syllabus alignment
- **Student tracking**: Each question fires signals to the knowledge space, updating idea-states and propagating to adjacent nodes — real-time high-resolution student picture, not limited by LLM context windows
- **Marking**: Revamped marking engine, instant feedback with annotated solutions
- **iOS app**: Full native app with Apple Pencil support for handwriting

## Marking Pipeline (confirmed from API data, 2026-04-16)
1. Student uploads handwritten photo → Supabase Storage
2. OCR extracts LaTeX (likely Mathpix, `latexConfidence: 0.82`)
3. AI (text model, via OpenRouter) evaluates LaTeX — NOT the image
4. System generates annotated PDF with bounding boxes (from OCR coords) + feedback (from AI)
5. PDF stored in Supabase Storage, signed URL returned to frontend

## OCR Quality Issues (observed)
- `5x²` read as `5 × 2` — symbol confusion
- `tan⁻¹` read as `tan²` — superscript error
- `I` read as `[` — letter-symbol confusion
- `dx` read as `dl` — character confusion
- `let` read as `et` — dropped character
- Consistent `latexConfidence: 0.82` across attempts

## AI Models for Grading (from admin/frontend config, 2026-04-17)
Leibniz's backend config lists available models. Students do NOT pick — this is internal config:
- `kimi-k2-thinking` — Moonshot AI Kimi K2
- `deepseek-v3.2` — DeepSeek V3.2
- `deepseek-r1` — DeepSeek R1 (reasoning)
- `gemini-flash-thinking` — Gemini 2.5 Flash Preview
- `gemini-pro-thinking` — Gemini 2.5 Pro Preview
- `claude-sonnet` — Claude Sonnet 4
- `o3-mini` — OpenAI o3-mini
- `gpt-4.1` — OpenAI GPT-4.1
- **Default: `deepseek-chat`** (DeepSeek V3 — cheapest)
- Student-facing: photo in → graded PDF out. No model choice.

## Tech Stack (from CSP header)
- **Backend**: Supabase (DB, Auth, Storage, Realtime, Edge Functions)
- **Hosting**: Vercel (Next.js App Router)
- **Payments**: Stripe (Elements, embedded)
- **Auth**: Google OAuth
- **Scheduling**: Calendly (B2B demo booking)
- **CDN**: jsdelivr, cdnjs
- **AI**: OpenRouter (server-side only, not exposed in CSP)
- **OCR**: Server-side (not exposed in CSP), likely Mathpix

## Files
All research data in `_leibniz-data/` — see `_leibniz-data/README.md` for full index.
- **Visualization**: User-facing knowledge space visualization — students see their progress and personal knowledge graph in real time

## Business Model
- **B2B to schools**: Attended Sydney Morning Herald schools conference ($3K booth, down from $8K)
- **Pilot pricing**: $16,000 pilot trial offered as raffle prize
- **Expansion**: NSW, Victoria, Queensland, IB curricula
- **Pricing**: Free tier + Pro tier (Pro was free until Oct 2025)
- **Sales motion**: Direct outreach to schools, conferences, growth team in multiple states

## Philosophy
- "Practice over shortcuts" — no flashcards, no AI lecture summaries, no LLM tutors
- "Build fast, post less" — founder believes you can't build in public AND move fast
- Challenging learning, not shortcut learning — "you can't use a bolt-cutter"

---

## Key LinkedIn Posts (Michael Shen)

### Post: V3 Launch Stats (2mo ago)
"One week on from Leibniz Education v3: 1000+ new users, 600 questions per day, 42nd on the App Store charts. 300k views on socials."
Launch day was chaotic — broken code, app stuck in review, overslept, last-minute fixes. Raw building with a deadline, no VC fallback.

### Post: Technical Deep-Dive (2mo ago)
"We built an edtech startup that doesn't involve flashcards, AI lecture summaries or LLM tutors with shoddy context engineering."
- 800,000+ nodes from 250,000+ problems
- Novel linear algebra + ML, not LLM vibes
- Full iOS app for native Apple Pencil
- Instant feedback with annotated solutions
- User-facing knowledge space visualization

### Post: Move Fast, Don't Post (3mo ago)
"I think the whole notion of 'move fast and build in public' is a complete farce."
Past month: collated 250K question dataset, mapped 800K ideas, hired 3 analysts, 3 new SWEs, onboarded growth team in Victoria, collaborated with Vieta Space (visual maths editor), shipped 10+ features for V3.

### Post: Dropping Out (1mo ago)
"I got a 99.95 ATAR but I'm dropping out of uni. And throwing away my scholarship worth $60k."
Found certainty in building. The work of shipping PRs, fixing bugs, resolving support tickets.

### Post: $0.67 in the Bank (1mo ago)
Spent life savings on SMH schools conference booth ($3K). Flew team member from Brisbane ($500). "When you have real talent and acquisition, price tags become irrelevant."

### Post: Ethan's Story (1mo ago)
Ethan Ong had $100K salary + full uni scholarship, threw it away for Leibniz. First session: 48 hours, 3 hours sleep each, shipped multiple full features. "We move quickly, and we design, implement, review, fix, ship, over and over and over again."

### Post: Melbourne Trip (3w ago)
"Ethan Ong and I are flying down this weekend to meet with investors and creators."
Actively seeking investment.

---

## Comparison with Digital Dr. Du

| Dimension | Leibniz | Digital Dr. Du |
|-----------|---------|----------------|
| Team | 10+ people | One person, zero employees |
| Funding | VC-backed, seeking investors | Zero external funding, API fees only |
| Model | B2B (schools) | To C (parents) |
| Year level | Year 11–12 + IB | Year 9–12 |
| Core product | Question bank + adaptive learning | Super-smart 错题本 + node tracking |
| Node approach | 800K nodes, ML-driven, upfront mapping | Convergent: start with Qs, AI extracts, grows organically |
| Tech | Linear algebra + ML (not LLM) | LLM-driven (AI marking, generation, recommendations) |
| Price | $16K pilot (school), Free+Pro | $20 AUD/month (parent subscription) |
| Geography | NSW + VIC + QLD + IB | NSW only |
| Content strategy | 250K corpus, ML-optimised generation | Code gen (basics) + global sourcing (hard Qs) |

## Why Leibniz Validates the Market
- 3000+ students using AI HSC math = demand is real
- AI marking on handwritten math = technically feasible
- Schools willing to pay $16K pilots = institutional interest exists
- Their B2B focus leaves the To C parent market largely untouched
