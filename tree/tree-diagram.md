# Tree Diagram — Daily Reflection Tree

Visual representation of all branching paths. Generated in Mermaid format — paste into [mermaid.live](https://mermaid.live) to render.

```mermaid
flowchart TD
    START([🌙 START\nEvening check-in]) --> A1_OPEN

    %% AXIS 1
    A1_OPEN{A1_OPEN\nHow did today feel?}
    A1_OPEN -->|A: On top of it| A1_D1_H[A1_D1\nDecision]
    A1_OPEN -->|B or D: Hard / Unsure| A1_D1_L[A1_D1\nDecision]
    A1_OPEN -->|C: Mixed| A1_D1_M[A1_D1\nDecision]

    A1_D1_H --> A1_Q1_HIGH[A1_Q1_HIGH\nWhat made it work?]
    A1_D1_L --> A1_Q1_LOW[A1_Q1_LOW\nWhat did you find yourself doing?]
    A1_D1_M --> A1_Q1_MID[A1_Q1_MID\nWhere did your mind go first?]

    A1_Q1_HIGH -->|A or C: internal| A1_Q2
    A1_Q1_HIGH -->|B or D: external| A1_Q2
    A1_Q1_LOW -->|A or C: internal| A1_Q2
    A1_Q1_LOW -->|B or D: external| A1_Q2
    A1_Q1_MID -->|A: internal| A1_Q2
    A1_Q1_MID -->|B/C/D: external| A1_Q2

    A1_Q2{A1_Q2\nFirst reaction when\nsomething went wrong?}
    A1_Q2 -->|A: internal| A1_D2[A1_D2\nDecision: locus_dominant]
    A1_Q2 -->|B/D/E: external| A1_D2
    A1_Q2 -->|C: self_harsh| A1_D2

    A1_D2 -->|internal dominant| A1_R_INTERNAL[/A1_R_INTERNAL\nYou kept finding the next move.../]
    A1_D2 -->|external dominant| A1_R_EXTERNAL[/A1_R_EXTERNAL\nToday had things not yours to control.../]
    A1_D2 -->|self_harsh| A1_R_HARSH[/A1_R_HARSH\nYou were hard on yourself today.../]

    A1_R_INTERNAL --> BRIDGE_1_2
    A1_R_EXTERNAL --> BRIDGE_1_2
    A1_R_HARSH --> BRIDGE_1_2

    %% BRIDGE
    BRIDGE_1_2([⟶ BRIDGE 1→2\nFrom how you handled things\nto what you gave])

    %% AXIS 2
    BRIDGE_1_2 --> A2_OPEN

    A2_OPEN{A2_OPEN\nEnergy toward people today?}
    A2_OPEN -->|A or D: contribution| A2_D1_C[A2_D1\nDecision]
    A2_OPEN -->|B: neutral| A2_D1_N[A2_D1\nDecision]
    A2_OPEN -->|C: entitlement| A2_D1_E[A2_D1\nDecision]

    A2_D1_C --> A2_Q1_CONTRIBUTION[A2_Q1_CONTRIBUTION\nDid anyone notice?]
    A2_D1_N --> A2_Q1_NEUTRAL[A2_Q1_NEUTRAL\nWas there a moment\nsomeone needed you?]
    A2_D1_E --> A2_Q1_ENTITLEMENT[A2_Q1_ENTITLEMENT\nWhat did it feel like\nby end of day?]

    A2_Q1_CONTRIBUTION --> A2_Q2
    A2_Q1_NEUTRAL --> A2_Q2
    A2_Q1_ENTITLEMENT --> A2_Q2

    A2_Q2{A2_Q2\nDid you do something\nbeyond your responsibility?}
    A2_Q2 -->|A/D: contribution| A2_D2[A2_D2\nDecision: orientation_dominant]
    A2_Q2 -->|B: entitlement| A2_D2
    A2_Q2 -->|C: neutral| A2_D2

    A2_D2 -->|contribution dominant| A2_R_CONTRIBUTION[/A2_R_CONTRIBUTION\nYou put something in\nthat wasn't required.../]
    A2_D2 -->|entitlement dominant| A2_R_ENTITLEMENT[/A2_R_ENTITLEMENT\nWanting recognition\nisn't wrong.../]
    A2_D2 -->|neutral| A2_R_NEUTRAL[/A2_R_NEUTRAL\nYou were heads-down today.../]

    A2_R_CONTRIBUTION --> BRIDGE_2_3
    A2_R_ENTITLEMENT --> BRIDGE_2_3
    A2_R_NEUTRAL --> BRIDGE_2_3

    %% BRIDGE
    BRIDGE_2_3([⟶ BRIDGE 2→3\nFrom what you gave\nto who was in your world])

    %% AXIS 3
    BRIDGE_2_3 --> A3_OPEN

    A3_OPEN{A3_OPEN\nWho came to mind\nduring hardest moment?}
    A3_OPEN -->|A: just me| A3_D1_N[A3_D1\nDecision]
    A3_OPEN -->|B/C/D: others| A3_D1_W[A3_D1\nDecision]

    A3_D1_N --> A3_Q1_NARROW[A3_Q1_NARROW\nWere you aware of anyone\nstruggling around you?]
    A3_D1_W --> A3_Q1_WIDE[A3_Q1_WIDE\nHow far does today's\nimpact travel in your mind?]

    A3_Q1_NARROW --> A3_Q2
    A3_Q1_WIDE --> A3_Q2

    A3_Q2{A3_Q2\nIs anyone still on\nyour mind right now?}
    A3_Q2 -->|A: specific person| A3_D2[A3_D2\nDecision: radius_dominant]
    A3_Q2 -->|B: tomorrow's list| A3_D2
    A3_Q2 -->|C: the team| A3_D2
    A3_Q2 -->|D: outside company| A3_D2

    A3_D2 -->|self dominant| A3_R_NARROW[/A3_R_NARROW\nYou were inside\nyour own day.../]
    A3_D2 -->|wide/other| A3_R_WIDE[/A3_R_WIDE\nYou were thinking\nbeyond your circle.../]
    A3_D2 -->|team default| A3_R_TEAM[/A3_R_TEAM\nYou held your team\nin mind today.../]

    A3_R_NARROW --> SUMMARY
    A3_R_TEAM --> SUMMARY
    A3_R_WIDE --> SUMMARY

    %% SUMMARY & END
    SUMMARY[["📋 SUMMARY\nInterpolated from:\nlocus_dominant + orientation_dominant + radius_dominant"]]
    SUMMARY --> END([🌑 END\nSee you tomorrow.])

    %% Styling
    classDef question fill:#1e2a3a,stroke:#7d9eb5,color:#e8e4dc
    classDef decision fill:#1a1a1a,stroke:#444,color:#888,font-style:italic
    classDef reflection fill:#1e1a2e,stroke:#9e7db5,color:#c4b0d8
    classDef bridge fill:#111,stroke:#555,color:#777
    classDef summary fill:#1a2a1a,stroke:#6b9e7a,color:#a8d4b0
    classDef endpoint fill:#0f0f0f,stroke:#c4a97d,color:#c4a97d

    class A1_OPEN,A1_Q1_HIGH,A1_Q1_LOW,A1_Q1_MID,A1_Q2,A2_OPEN,A2_Q1_CONTRIBUTION,A2_Q1_NEUTRAL,A2_Q1_ENTITLEMENT,A2_Q2,A3_OPEN,A3_Q1_NARROW,A3_Q1_WIDE,A3_Q2 question
    class A1_D1_H,A1_D1_L,A1_D1_M,A1_D2,A2_D1_C,A2_D1_N,A2_D1_E,A2_D2,A3_D1_N,A3_D1_W,A3_D2 decision
    class A1_R_INTERNAL,A1_R_EXTERNAL,A1_R_HARSH,A2_R_CONTRIBUTION,A2_R_ENTITLEMENT,A2_R_NEUTRAL,A3_R_NARROW,A3_R_TEAM,A3_R_WIDE reflection
    class BRIDGE_1_2,BRIDGE_2_3 bridge
    class SUMMARY summary
    class START,END endpoint
```

---

## Node Count by Type

| Type | Nodes | IDs |
|------|-------|-----|
| Start | 1 | START |
| Question | 10 | A1_OPEN, A1_Q1_HIGH, A1_Q1_LOW, A1_Q1_MID, A1_Q2, A2_OPEN, A2_Q1_CONTRIBUTION, A2_Q1_ENTITLEMENT, A2_Q1_NEUTRAL, A2_Q2, A3_OPEN, A3_Q1_NARROW, A3_Q1_WIDE, A3_Q2 |
| Decision | 6 | A1_D1, A1_D2, A2_D1, A2_D2, A3_D1, A3_D2 |
| Reflection | 7 | A1_R_INTERNAL, A1_R_EXTERNAL, A1_R_HARSH, A2_R_CONTRIBUTION, A2_R_ENTITLEMENT, A2_R_NEUTRAL, A3_R_NARROW, A3_R_TEAM, A3_R_WIDE |
| Bridge | 2 | BRIDGE_1_2, BRIDGE_2_3 |
| Summary | 1 | SUMMARY |
| End | 1 | END |
| **Total** | **31** | |

---

## How to Render

1. Go to [mermaid.live](https://mermaid.live)
2. Paste the code block above
3. Export as PNG or SVG for submission
