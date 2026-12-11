---
style_id: cyber-intel
kind: style
summary: Light threat-intelligence briefing method — precision network linework on a bright canvas with a strict semantic colour law, built for executive and investor decisions in lit rooms.
keywords: [cybersecurity, threat-intel, network, semantic-color, executive]
---

# Cyber Intelligence — Style Specification

> Method and design defaults only. No project communication contract, brand identity, page structure, or SVG prototypes.

## I. Style Overview

| Property | Value |
|---|---|
| Style Name | Cyber Intelligence |
| Best Fit | Executive and investor cybersecurity briefings, threat-landscape and capability explanations, security architecture and posture reviews — anywhere adversary/defence structure must be understood quickly by decision-makers in a lit room on a laptop or projector |
| Reusable Intent | Render security structure — actors, assets, perimeters, flows — as precise, calm network diagrams on a bright canvas whose colours are a fixed legal code (blue structure, red adversary, green defended, amber degraded), so a decision-maker reads the situation at a glance and trusts the discipline behind it |
| Sources | Authored to a user brief, 2026-08-23: cybersecurity subject matter, investor/executive delivery, lit-room laptop legibility as a hard requirement, light overall canvas. Direction refined in conversation from an initial dark-console concept to this light editorial form. User-authored density doctrine: high conceptual density per page, authored schematic leads with commentary beside it, one idea per page, pages sequence into sections |

## II. Communication Method

- **Preferred Mode**: pyramid
- **Argument Flow**: Conclusion first: each page leads with the "so what" for the decision-maker, then supports it with the drawn structure and evidence. Sections descend the pyramid — situation, complication, resolution, ask — and each page's diagram is the load-bearing proof of that page's one claim. Anticipate the sceptical question each page raises and answer it on the page or the next.
- **Page Message Discipline**: One claim per page, stated in the title as the conclusion ("250 partners cover 0.03% of companies"), never as a topic ("Partner coverage"). The diagram proves the claim structurally; the commentary quantifies, attributes, and states the implication. If the diagram doesn't prove the title, one of them is wrong.
- **Claim Discipline**: Threat claims are attributed — whose report, which year. Capability claims distinguish shipped, built, and planned. Numbers carry sources; projections are visually distinct from measurements. The adversary is drawn factually, never theatrically: no skulls, hoodies, or fear imagery — severity is carried by the colour law and the data.

## III. Page Role Vocabulary

| Role | Communication Job | Evidence Obligation | Composition Tendency |
|---|---|---|---|
| Situation map | Establish the structural reality | Every node and edge represents a real actor, asset, or flow | Network diagram leading the page; commentary rail beside it |
| Threat overlay | Show adversary action against structure | Attributed threat behaviour, not dramatization | Red elements over the base structure; base stays visible |
| Defence overlay | Show the protective mechanism | Distinguish shipped, built, planned | Green/blue elements registered to the same base structure |
| Gap exhibit | Make an absence visible | The gap is real and quantified | Emptiness given deliberate space — a dashed void, an unconnected region |
| Escalation path | Show how a state degrades or improves | Each step causally justified | Left-to-right or radial staged flow with colour shifting along the law |
| Evidence figure | Quantify the claim | Real data, honest axes, source line | Small precise chart integrated beside or inside the diagram |
| Decision frame | Put the choice in front of the audience | Costs and outcomes stated for each branch | Sparse page: the claim, the branches, the numbers |
| Section threshold | Move down the pyramid | States what this section resolves | Typographic page with one thin structural motif |

## IV. Evidence & Data Expression

- **Argument Trace**: Title claims, diagram proves, commentary quantifies and attributes. Every red element traces to attributed threat evidence; every green element to a named capability or control.
- **Charts**: Precise and unadorned: thin axes, direct labels, the key figure enlarged as a pull-stat where the decision hinges on it. Colour in charts obeys the same semantic law — a red series is adversary activity, not a styling choice. One relationship per chart.
- **Tables**: Used for capability and option comparisons: hairline rules, monospace figures, states marked with the semantic colours as small squares or ticks rather than filled rows. Plain-language headers.
- **Sources**: Attribution at point of use (report, agency, year) in small annotation type; a consolidated source line at the page base. Uncertainty stated numerically where it exists (ranges, confidence), never hidden.
- **Native Editability**: Diagrams, overlays, labels, and figures stay natively editable vector and text; the network substrate is authored geometry, not a raster texture, so structure can be revised without redrawing.

## V. Visual System Defaults

- **Preferred Visual Style**: custom
- **Visual Style References**: editorial, swiss-minimal
- **Visual Style Behavior**: A bright, disciplined briefing surface: swiss-minimal contributes the rigorous modular grid, aggressive whitespace, exact geometry, and near-zero ornament; editorial contributes the typographic hierarchy — kicker, claim-headline, standfirst — and hairline-rule structure that makes dense pages scannable. Onto that base this style fixes its own language: network-graph linework (nodes, edges, perimeter rings) drawn thin and exact; layered-perimeter motifs for defence-in-depth; a faint hexagonal or graph substrate at very low opacity anchoring diagram zones; monospace micro-annotations for technical identifiers. Everything is flat, calm, and high-contrast; authority comes from precision, not glow.
- **Composition**: The structural diagram leads the page with the commentary rail beside it; the claim-headline spans the top. Overlays register to a stable base map so recurring structure is recognized, not re-read, across pages. Whitespace is preserved deliberately — a dense diagram earns a quiet margin.
- **Density**: High conceptual density, laptop-legible: one diagram may hold many nodes, but hierarchy (weight, size, colour law) makes the claim's path obvious in three seconds. Never two competing diagrams on a page.
- **Decoration**: None. Hairline rules, the faint substrate, and the diagrams themselves are the visual interest. No shadows, no gradient panels, no decorative icons, no cyber clichés (binary rain, glowing padlocks, hooded figures).
- **Color Behavior**: A fixed semantic law over a near-monochrome base: ink linework on a bright field; electric blue for structure and defensive infrastructure; red exclusively for adversary presence, action, or compromise; green for defended, mitigated, or verified states; amber for degraded or at-risk states. A hue never moonlights — if something isn't a threat, it is never red. Tints of a hue keep its meaning at lower intensity.
- **Typography Character**: A neo-grotesque sans in two weights carries titles and body; claim-headlines large and left-flush. Monospace for every technical identifier — CVEs, standards, protocol names, node labels — echoing how practitioners actually read them. Kickers and diagram labels in small caps-style sans with wide tracking. Hierarchy through size and weight, never through added colours.

### Fallback Color Scheme

| Role | HEX | Purpose |
|---|---|---|
| Canvas | #FAFBFC | Bright cool-white field |
| Ink | #16212B | Text and base linework |
| Structure blue | #0B6CF0 | Infrastructure, defensive systems, neutral flows |
| Adversary red | #D7263D | Threat actors, attacks, compromise — exclusively |
| Defended green | #1F9D66 | Mitigated, protected, verified states |
| Warning amber | #E8A33D | Degraded, at-risk, pending states |
| Substrate grey | #E4E9EF | Faint hex/graph substrate and gridlines |

### Fallback Typography

| Role | Primary | Fallback Tail | Character |
|---|---|---|---|
| Claim headline | Segoe UI Semibold | Arial, Helvetica, sans-serif | Large, left-flush, conclusion voice |
| Body & commentary | Segoe UI | Arial, Helvetica, sans-serif | Neutral, highly legible |
| Kicker & diagram labels | Arial | Helvetica, sans-serif | Small caps-style, wide tracking |
| Technical identifiers | Consolas | Courier New, monospace | CVEs, standards, node labels, figures |

## VI. Image & Icon Direction

- **Preferred Image Rendering**: custom
- **Image Rendering References**: vector-illustration, editorial
- **Image Rendering Behavior**: Flat precision-vector rendering: clean geometric forms with thin uniform outlines and flat fills, no gradients or texture (from vector-illustration), composed with editorial restraint and deliberate negative space (from editorial), and bound by the deck's semantic colour law — generated imagery uses blue/red/green/amber only in their legal meanings. Mood is analytical and calm; the image should look like it was drafted by the same hand as the page's diagrams.
- **Image Usage**: Authored diagrams carry the deck; generated imagery serves only as structural illustration (topologies, layered systems, abstract network forms) where authoring would be slower. Product screenshots appear as evidence, framed and captioned. No atmospheric or stock cyber imagery.
- **Image Treatment**: Screenshots get a hairline keyline, a caption stating what is shown, and enough scale to be read or an honest "illustrative only" note. Generated illustrations sit inside the grid, never full-bleed, and never contain synthetic text.
- **Icon Treatment**: A single thin-line icon family at uniform stroke for recurring entity types (server, user, agency, sensor), inked in the base colour and recoloured only by the semantic law. Fixed meaning deck-wide, introduced with a label on first use.

## VII. Review Focus
<!-- visual-review-trigger: explicit-user-only -->
> Apply this section only after the user explicitly activates visual review. It never triggers that stage.

- The colour law holds absolutely: nothing non-adversarial is red; no hue decorates.
- Every page title is a conclusion the page's diagram actually proves.
- Threat claims are attributed with source and year at point of use.
- Recurring structure keeps stable positions across pages so overlays are recognized, not re-read.
- Shipped, built, and planned capabilities are visually distinguishable.
- No cyber clichés: no skulls, hoodies, padlocks, binary rain, or glow effects.
- Diagrams and monospace annotations are legible on a laptop in a lit room; the substrate stays faint.
