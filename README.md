# Daily Reflection Tree

**DT Fellowship Assignment — Part A + Part B**

An end-of-day deterministic reflection tool that walks employees through three psychological axes using a decision tree. No LLM calls at runtime. Same answers → same path → same reflection. Every time.

---

## Structure

```
/tree/
  reflection-tree.json     ← The complete tree (Part A deliverable)
  tree-diagram.md          ← Mermaid visual diagram of branching structure
/agent/
  index.html               ← Web UI agent (open in any browser)
  agent.py                 ← Python CLI agent
/transcripts/
  persona-1-victim-transcript.md     ← Riya: External · Entitlement · Self-centric path
  persona-2-victor-transcript.md     ← Arjun: Internal · Contribution · Altrocentric path
write-up.md                ← Design rationale (Part A)
README.md                  ← This file
```

---

## The Three Axes

| Axis | Spectrum | Psychology |
|------|----------|------------|
| **Locus** | Victim ↔ Victor | Rotter (1954) Locus of Control · Dweck (2006) Growth Mindset |
| **Orientation** | Entitlement ↔ Contribution | Campbell et al. (2004) · Organ (1988) OCB |
| **Radius** | Self-Centric ↔ Altrocentric | Maslow (1969) Self-Transcendence · Batson (2011) Perspective-Taking |

---

## How to Read the Tree

The tree is in `/tree/reflection-tree.json`. Every possible conversation path can be traced by following the data:

- **`type: question`** — Employee picks one of the fixed options. Each option has a `next` node and optional `signal`.
- **`type: decision`** — Invisible routing node. No user interaction. Routes based on `routing` rules (either an array of conditions or a named strategy like `"locus_dominant"`).
- **`type: reflection`** — Employee reads a reframe. Auto-advances on Continue. Records a `signal` for the summary.
- **`type: bridge`** — Transition between axes. Auto-advances.
- **`type: summary`** — Uses `interpolations` to build a personalized closing paragraph from the three axis-dominant signals.

**Signals:** Every question option can carry a signal like `"locus:internal"` or `"orientation:entitlement"`. These tally into the state object. Decision nodes route based on which signal dominates.

**Interpolation:** The summary node uses `{locus_summary}`, `{orientation_summary}`, `{radius_summary}` placeholders — filled by looking up the dominant signal for each axis in the `interpolations` table.

---

## How to Run

### Option A: Web UI (recommended)

Open `/agent/index.html` in any browser. No installation needed. The tree data is embedded in the HTML.

For best experience, use Chrome or Firefox. The web UI features:
- Live clock (IST-friendly)
- Axis progress indicator
- Animated transitions between nodes
- Axis-specific color coding
- Personalized summary with axis breakdown

### Option B: Python CLI

```bash
# From the project root
python agent/agent.py
```

Requires Python 3.7+. No dependencies. The CLI:
- Loads `tree/reflection-tree.json` automatically
- Color-coded terminal output
- Slow-print typing effect for a more conversational feel
- Displays axis label on each question

---

## Tree Statistics

| Metric | Count |
|--------|-------|
| Total nodes | 31 |
| Question nodes | 10 |
| Decision nodes | 6 |
| Reflection nodes | 7 |
| Bridge nodes | 2 |
| Summary node | 1 |
| Start + End | 2 |
| Options per question | 3–5 |
| Distinct conversation paths | 12+ |
| Axes covered | 3 (in sequence) |

---

## Key Design Decisions

1. **No option telegraphs the "right" answer.** Every choice in every question should feel like something a real person would honestly pick on a real day.

2. **Signals accumulate — the last answer doesn't determine the reflection.** If you lean external across two questions and internal on one, the tree reflects the pattern, not the final click.

3. **Tone is a wise colleague, not a therapist.** Reflections don't moralize. They hold up a mirror, ask a quiet question, and move on.

4. **Axes flow as one conversation.** Each bridge node connects the insight from the previous axis to the opening of the next. Axis 2 opens with *"from how you handled things — to what you gave."* The progression is intentional: agency (Locus) → giving (Orientation) → who you held in mind (Radius).

---

## Psychological Sources

- Rotter, J.B. (1954). *Social learning and clinical psychology.* Prentice-Hall.
- Dweck, C.S. (2006). *Mindset: The new psychology of success.* Random House.
- Campbell, W.K. et al. (2004). Psychological entitlement: Interpersonal consequences and validation of a self-report measure. *Journal of Personality Assessment.*
- Organ, D.W. (1988). *Organizational citizenship behavior: The good soldier syndrome.* Lexington Books.
- Maslow, A.H. (1969). Various meanings of transcendence. *Journal of Transpersonal Psychology.*
- Batson, C.D. (2011). *Altruism in humans.* Oxford University Press.

---

*Built for the DT Fellowship recruitment assignment. Part A (tree) is the primary deliverable. Part B (agents) is the bonus.*
