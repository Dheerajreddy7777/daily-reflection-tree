# Write-Up: Design Rationale — Daily Reflection Tree

*DT Fellowship Assignment · Part A*

---

## Why These Questions

The hardest constraint in this assignment was writing questions where no option feels obviously "right." Most reflection tools fail here — they telegraph the virtuous answer, so the person performs self-awareness instead of actually experiencing it.

My design principle: **every option should feel like something a real person would genuinely choose on a real day.** The signal the tree records should be invisible to the person answering.

For Axis 1 (Locus), I started with the opening question: *"How did today actually feel?"* — deliberately vague. I wanted the person to locate themselves emotionally before I asked anything analytical. The four options (on top of it / on top of me / mixed / not sure) branch the tree without revealing that the branching is happening. Someone who picks "on top of me" gets asked what they *did* when things got hard — not *why* it got hard. The second question probes for agency indirectly.

For Axis 2 (Orientation), the trickiest design challenge was making entitlement-leaning options feel reasonable rather than shameful. "I felt like I was giving more than I was getting" is something nearly every working person has felt — it shouldn't feel like a confession. So I wrote it alongside options that sound equally reasonable. The branching separates them; the wording doesn't.

For Axis 3 (Radius), I used the structure of *who came to mind* rather than *how much do you care about others* — the latter is too easy to game. The former is a recall question: you either thought about your colleague or you didn't. Options progress naturally from narrow (just me) to wide (downstream stakeholders), but none of them signal virtue clearly. Someone deep in their own work all day will honestly pick A. Someone with a wider lens will honestly pick C or D.

---

## How I Designed the Branching

The tree has three types of branching:

**1. Entry branching (Axis opening):** The first question in each axis routes the person into one of two or three question paths. This is visible branching — but the *reason* for the branch isn't explained. Someone who says "it was on top of me" gets a different follow-up than someone who said "I was on top of it" — not to validate their framing, but to ask a question that's calibrated to where they actually are.

**2. Signal accumulation (decision nodes):** Within each axis, every option the person picks records a signal. By the end of Axis 1, the state holds a count for `internal`, `external`, and `self_harsh`. The decision node routes based on whichever dominates — so the reflection the person receives is earned by the pattern of their answers, not just the last one.

**3. Interpolated summary:** The final summary uses three `dominant_*` signals — one per axis — to construct a personalized closing paragraph. This interpolation is pure string lookup; no LLM, no generation. The language was written by hand for each of the eight possible combinations.

**Trade-offs I made:**

- I chose depth over breadth. The tree has 30+ nodes but doesn't branch infinitely — some question nodes are shared across paths (A1_Q2, A2_Q2, A3_Q2 are each convergence points that both paths visit). This gives richer signal accumulation without an unmanageable tree.

- I didn't include a "neutral" reflection for Axis 1. The psychology of Locus of Control doesn't really have a neutral pole — you lean one way or the other. A self-harsh response is a special case of internal locus (you still see agency — you're just blaming yourself), so it gets its own reflection that gently separates ownership from punishment.

- Bridge nodes are intentionally short. They exist to give the person a moment to shift gear, not to editorialize. "From how you handled things — to what you gave" is all you need. The less the tree explains itself, the more the conversation feels real.

---

## Psychological Sources

**Axis 1 — Locus:** Julian Rotter's 1954 Internal-External Locus of Control scale was the primary source. The key insight from Rotter: locus of control is not about optimism or pessimism, but about perceived causation. Someone with an internal locus believes their actions influenced outcomes — whether good or bad. Carol Dweck's Growth Mindset (2006) shaped the self-harsh branch: the fixed mindset often looks like self-blame, not external attribution.

**Axis 2 — Orientation:** Campbell et al. (2004) on Psychological Entitlement identified that entitlement operates invisibly — the entitled person rarely identifies as entitled. This shaped my option writing: the entitlement options (C in A2_OPEN, A in A2_Q1_ENTITLEMENT) feel reasonable and even sympathetic. Dennis Organ's Organizational Citizenship Behavior (1988) framework defined what contribution looks like in practice: discretionary effort, helping beyond job description, volunteering for unglamorous work.

**Axis 3 — Radius:** Maslow's 1969 paper on self-transcendence — the often-overlooked peak above self-actualization — provided the conceptual frame. The progression from self → team → organization → customer maps directly onto Maslow's transcendence hierarchy. Batson's perspective-taking work (2011) shaped the A3_Q1 questions: I used recall-based prompts ("who came to mind") rather than attitude questions ("how much do you care") because perspective-taking is a cognitive act, not a feeling.

---

## What I Would Improve With More Time

1. **Axis 2 needs a fourth question node.** The current tree reaches the reflection after two questions in Axis 2. A third question — asking specifically about a moment the employee *chose not to* give discretionary effort, and why — would add texture to the entitlement path. Right now the entitlement reflection is slightly softer than it could be.

2. **The summary interpolation is 3×3 — 27 possible combinations, but I only wrote 3×3×3 = 27 distinct phrases.** With more time, I'd write unique language for more of the meaningful combinations: someone who is internal + entitlement + wide is a very specific profile (a person who sees their agency clearly, wants credit for it, but genuinely thinks about the world) and deserves a summary that captures that specificity.

3. **The "self-harsh" branch in Axis 1 doesn't propagate into the summary.** It sets `dominant_internal` — which is technically correct — but a person who leaned self-harsh deserves language in the summary that reflects the nuance, not just "kept finding your agency."

4. **I would add a lightweight save/log mechanism.** Not to track users, but to show the person their reflection from a week ago. The gap between how you described last Tuesday vs. this Tuesday is often more revealing than either reflection alone.

---

*Total nodes: 31 | Question nodes: 10 | Decision nodes: 6 | Reflection nodes: 7 | Bridge nodes: 2 | Summary: 1 | Start/End: 2*
*All three axes covered in sequence. Every path fully deterministic. No LLM calls at runtime.*
