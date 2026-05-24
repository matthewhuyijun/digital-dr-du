---
last_updated: 2026-04-15
---

# Leibniz Data Analysis

## What We Got (via F12 API scrape)

### File 1: idea-graph-full.json — Complete Knowledge Graph
- **3,530 nodes** — every node is a math concept/skill
- **23,538 edges** — KNN-based connections (k=10) between concepts
- **87 topic groups** (tid 0-86)

Node fields:
- `id`: unique identifier (0-3529)
- `t`: text description (e.g., "Apply the Fundamental Theorem of Calculus to evaluate definite integrals using antiderivatives")
- `x`, `y`: 2D coordinates (visualization — implies high-dimensional embedding + dimensionality reduction)
- `s`: score/weight (range 50-2159, possibly frequency or importance)
- `f`: flag (all 0 currently)
- `tid`: topic ID (0-86)

Edge fields:
- `s`: source node ID
- `t`: target node ID
- `d`: distance/weight (0.0-0.23, smaller = more related; KNN distances)

Graph stats:
- Average degree: 13.3
- Max degree: 38
- No isolated nodes
- Mean edge weight: 0.064

### File 2: hierarchy.json — Full HSC Syllabus Tree
- **1,245 dot points**, **3,061 unique ideas**
- 6 courses: Advanced, Advanced (2017), Ext 1, Ext 1 (2017), Ext 2, Ext 2 (2017)
- Structure: Syllabus → Course → Topic → Subtopic → Dot Point
- Each level has `ideaIds` mapping to nodes in the graph

Course breakdown:
| Course | Topics | Ideas |
|--------|--------|-------|
| Advanced | 14 | 1,075 |
| Advanced (2017) | 14 | 892 |
| Extension 1 | 11 | 739 |
| Extension 1 (2017) | 12 | 636 |
| Extension 2 | 5 | 426 |
| Extension 2 (2017) | 7 | 379 |

## Nodes vs Edges — The Critical Difference

### Nodes: Essentially the Same
Both approaches produce the same math concepts/skills as nodes. "Apply the Fundamental Theorem of Calculus" is the same concept regardless of how you discovered it. Math concepts are universal — different methods converge on the same set.

Leibniz's 3,530 nodes are well-described and comprehensive. Our nodes will be very similar.

### Edges: Completely Different

| | Leibniz (KNN) | Digital Dr. Du (解题路径) |
|---|---|---|
| Meaning | "These concepts are mathematically similar" | "To solve this question, do A then B then C" |
| Direction | Undirected (A near B = B near A) | Directed (must do A before B) |
| Source | Embedding space distance | Real solution paths from real questions |
| Noise | High (similar but unrelated concepts get connected) | Low (every edge has a real question backing it) |
| Useful for | Clustering, visualization | Learning paths, error tracking, recommendations |

**Example**: Leibniz's edges say "trig substitution and inverse trig functions are similar" (proximity). Our edges say "you must do trig substitution BEFORE using inverse trig identity" (dependency). The first tells you what's related; the second tells you what order to learn.

### Why Our Edges Are Superior for a Tutoring Product

**Structural comparison** — the killer feature KNN can't do:

```
Question 1: ∫(1/(1+x²))dx     Path: [trig sub] → [inv trig identity] → [evaluate bounds]
Question 2: ∫(1/√(1-x²))dx    Path: [trig sub] → [inv trig identity] → [evaluate bounds]
Question 3: ∫(x/(1+x²))dx     Path: [u-sub] → [log integral]
```

- Q1 and Q2: SAME structure (same path, different numbers) → batch-generate variants
- Q1 and Q3: DIFFERENT structure (different paths) → different question types
- Leibniz's KNN can tell you "all three involve integration" but NOT that Q1 and Q2 are the same type

**Practical implications of structural comparison:**
- Cluster questions by path → each path cluster = a "question type"
- Generate variants of a type → change numbers, keep path
- Judge difficulty → longer/more branching path = harder
- Precise recommendations → student fails at step 3 of path → give more questions with step 3
- Careless mistake tracking → track which NODE in the PATH the student consistently gets wrong

### Our Approach: Convergent, Not Top-Down

The user's method:
1. Start with existing questions that have answers
2. AI extracts nodes + edges from each solution
3. Existing nodes get reused, new nodes only when needed
4. Pool converges over time

This is different from Leibniz's top-down embedding approach. Ours is bottom-up, grounded in real problems. Every node and edge has a real question backing it.

## Using Leibniz's Nodes as a Reference Dictionary

When AI decomposes our questions, use Leibniz's 3,530 node descriptions as a lookup table:

1. AI extracts a concept from the solution
2. Check against Leibniz's node pool for a match
3. If match found → use similar description (math concepts aren't copyrightable)
4. If no match → create new node
5. Use hierarchy.json mapping for syllabus_tags (which dot point this node belongs to)

Benefits:
- Don't need to name nodes from scratch — Leibniz wrote good descriptions
- Ensures consistent naming across questions
- Accelerates initial graph building
- Hierarchy file already maps nodes to HSC dot points → instant syllabus_tag system

**Use their nodes as dictionary, their hierarchy as skeleton, our solution paths as real edges.**

## Why ~1,000 Questions Is Enough (vs Leibniz's 250K)

### The Math
- HSC total nodes: ~3,530
- Each question uses ~3-5 nodes
- 1,000 questions × 4 nodes avg = 4,000 node appearances
- Nodes get reused across questions, edges get validated multiple times
- 1,000 well-chosen questions (covering all topics) maps the entire graph

### Why Leibniz Needs 250K
- KNN is a statistical method — needs massive data for embeddings to converge
- They're discovering structure through proximity in high-dimensional space
- More data = more accurate proximity = better clustering
- Their method is inherently data-hungry

### Why We Need Less
- Each question gives DIRECT signal: "this question walks path A→B→C"
- Not statistical inference — it's an explicit instruction
- AI only does decomposition (input: question + answer, output: nodes + edges)
- Token cost is low: short input, structured short output
- No embedding model to train or maintain

### Cost Comparison
| | Leibniz | Digital Dr. Du |
|---|---|---|
| Questions needed | 250,000 | ~1,000 |
| Processing per question | Train embedding model | One AI API call (decomposition only) |
| Input | Raw question | Question + existing answer (shorter prompt) |
| Infrastructure | Embedding model + vector DB | Just AI API calls |
| Foundation cost | Very high | Low |

### The Foundation Principle
1,000 questions = build the foundation. Every subsequent question = verify and expand. Cost goes DOWN over time, not up. The graph converges, new nodes become rare, and you're mostly just adding questions to existing nodes.

## How We Can Use Leibniz's Data

### 1. Curriculum Structure (可以直接用)
- The hierarchy tree IS the HSC syllabus — public curriculum data, not proprietary
- We can use it as the backbone for our syllabus_tag system
- Already maps every dot point to idea IDs

### 2. Node Descriptions (参考)
- 3,530 well-written math concept descriptions
- We can use these as a starting point for naming our nodes
- Math concepts are not copyrightable

### 3. What They're Missing (我们的机会)
- **Year 9-10 content**: They only cover 11-12 level. We start at Year 9.
- **Real dependency edges**: Their KNN edges are similarity, not prerequisites
- **Structural question comparison**: They can't compare question structures
- **The 错题本 layer**: They have the graph, but not personal error tracking
- **Parent-facing features**: They're school-focused, we're parent-focused
- **Careless mistake tracking**: Not in their data model at all

### 4. Their 800K vs 3530 Nodes
- LinkedIn post says "800,000+ nodes" — likely the full high-dimensional embedding space
- Public API exposes 3,530 curated/visible nodes
- We don't need 800K — 3,530 is a reasonable granularity

## Technical Notes
- Data was accessed via browser F12 network tab (public API endpoints)
- Files are ~1.2MB + ~785KB = ~2MB total
- JSON format, easily parseable
- Nodes have 2D coordinates suggesting they use t-SNE or UMAP for visualization
