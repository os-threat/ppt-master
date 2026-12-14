---
style_id: science-editorial
kind: style
summary: Magazine-grade explanatory-graphic method in the Scientific American tradition — thin varied linework, open arrowheads, numbered callouts, and colour only where it carries meaning.
keywords: [editorial, explainer, infographic, callout, magazine]
---

# Science Editorial — Style Specification

> **Installed from**: `skills/ppt-master/templates/styles/science-editorial/` (library)

> Method and design defaults only. No project communication contract, brand identity, page structure, or SVG prototypes.
> Display context: "Scientific American–inspired". The name honours a tradition of science-magazine information graphics; it claims no affiliation.

## I. Style Overview

| Property | Value |
|---|---|
| Style Name | Science Editorial |
| Best Fit | Making complex research, technology, or systems legible to intelligent non-specialists: explanatory features, policy and investor education, technology briefings, public-facing science and engineering stories |
| Reusable Intent | Each page works like a magazine explanatory spread: one authored information graphic teaches the page's single concept through numbered callouts and leader lines, with editorial text supplying narrative depth, so a lay reader leaves genuinely understanding the mechanism |
| Sources | Research into the Scientific American illustration tradition, 2026-08-23: The Open Notebook "Tip Sheet: Designing Science Graphics" (Jen Christiansen, 2023); Scientific American SA Visual essays "Data Visualization Advice for Scientists" and "Visualizing Science: Illustration and Beyond"; ACM "Graphical style towards high quality illustrations" (documenting thin varied line weights, uniform open arrowheads, Helvetica-caps labelling, colour only for essential meaning). User-authored density doctrine: high conceptual density per page, authored schematic leads with commentary beside it, one idea per page, pages sequence into sections |

## II. Communication Method

- **Preferred Mode**: instructional
- **Argument Flow**: The feature-article arc applied to a deck: a kicker situates the section, each page's headline states one finding or mechanism in plain language, the explanatory graphic proves it visually, and the standfirst-and-body text places it in the larger arc. Pages build from the familiar to the novel; a later graphic may reuse and extend an earlier one so understanding accumulates.
- **Page Message Discipline**: One concept per page, stated in the headline as a plain-language sentence rather than a topic noun. The information graphic is built on research and exists to convey that concept — numbered callouts walk the reader through it in order. Editorial text deepens the concept; it never introduces a second one.
- **Claim Discipline**: Distinguish established fact, reported claim, and the deck's own argument — attribute reported claims to their source at the point of use. Every number visible in a graphic has a source line. Simplify by omission, never by distortion; where the graphic deliberately simplifies, the caption says so. Analogies are marked as analogies.

## III. Page Role Vocabulary

| Role | Communication Job | Evidence Obligation | Composition Tendency |
|---|---|---|---|
| Explanatory graphic | Teach the page's mechanism visually | Built on verifiable structure; every labelled element real | The page's dominant element; callout numbers define the reading order |
| Numbered callout | Walk the reader through the graphic in sequence | Each callout states one true step or part | Small numbered markers on the graphic with leader lines; matching numbered notes nearby |
| Kicker | Situate the page in its section | Consistent with the actual section structure | Small caps line above the headline |
| Headline | State the concept as a finding | A defensible plain-language sentence | Largest text; serif; reads as a claim, not a label |
| Standfirst | Bridge headline to detail | Summarizes honestly what the page shows | One to two sentences under the headline, larger than body |
| Editorial body | Supply narrative depth and consequence | Attributed claims; no orphan numbers | Text column beside the graphic; short paragraphs |
| Data figure | Present measured evidence | Real data, honest axes, direct labels, source line | Small chart in the graphic's visual language, integrated not boxed |
| Caption & source line | Anchor honesty | Names simplifications, sources, and dates | Small quiet type at the graphic's base |
| Section opener | Open a chapter of the argument | States what the section will establish | Typographic page: kicker, section headline, standfirst; no dense graphic |

## IV. Evidence & Data Expression

- **Argument Trace**: Headline states, graphic shows, body attributes. A reader should be able to trace every quantitative statement to a figure on the page and every figure to a named source.
- **Charts**: Publication-grade figures: thin precise axes, direct labelling on the mark (no legend lookups), annotation of the takeaway in plain words, gridlines faded behind data, one relationship per chart. The chart shares the graphic's line and colour language rather than arriving in default-tool dress.
- **Tables**: Rare; used only for small, genuinely comparative matrices with plain-language headers, hairline rules, and one highlighted row or column when the comparison has a winner.
- **Sources**: A source line at the graphic's base names origin and date; in-body attribution names who claims what. Estimates and projections are visually distinguished from measurements (tint, dash, or explicit label).
- **Native Editability**: Graphics, callouts, labels, and figures stay natively editable vector and text so numbers and labels can be corrected without redrawing. Photography and reproduced research figures keep original fidelity with translated labels alongside.

## V. Visual System Defaults

- **Preferred Visual Style**: custom
- **Visual Style References**: editorial, data-journalism
- **Visual Style Behavior**: Magazine explanatory-spread grammar: the editorial catalogue style supplies the typographic scaffold — kicker/headline/standfirst hierarchy, hairline rules, column discipline, serif/sans interplay — while data-journalism supplies the evidence texture: integrated small figures, source lines, pull-stats, and publication-grade density. Onto that scaffold this style fixes the science-illustration conventions from its research sources: thin linework in two or three deliberate weights, a single uniform open arrowhead design across the whole deck, small all-caps sans labels with wide tracking for every graphic label, leader lines that never cross, and shading or colour applied only where it carries essential meaning. The overall field stays light and print-like; the page reads as a considered spread, dense but never crowded.
- **Composition**: The explanatory graphic leads the page with the editorial text column beside it; callout numbers and their notes bind the two. Figures integrate into the graphic's space rather than sitting in boxes. Generous margins and a firm baseline rhythm keep density comfortable.
- **Density**: High information density carried by hierarchy — headline first, graphic second, callouts third, body last. Each element is scannable alone; the three-second read (headline + graphic gestalt) always works.
- **Decoration**: Typographic only: hairline rules, kickers, pull-stats. No panels, shadows, or ornament. The graphic's own linework is the page's visual richness.
- **Color Behavior**: Mostly ink-on-paper monochrome. One editorial accent marks structure (rules, kickers, highlighted callout). Within graphics, a small fixed palette encodes meaning — each hue owns one referent for the whole deck — and shading indicates emphasis or depth only where it informs. No decorative colour fields.
- **Typography Character**: Confident serif headlines and standfirsts against a neutral sans for body and captions; all graphic labels in small caps-style sans with wide tracking, one size, deck-wide. Strong vertical hierarchy with generous leading. Numbers in figures set in the same sans for seamless integration.

### Fallback Color Scheme

| Role | HEX | Purpose |
|---|---|---|
| Paper | #FFFFFF | Page field |
| Ink | #1A1A1A | Text and primary linework |
| Editorial red | #C8102E | Structural accent: kicker, rules, highlighted callout |
| Cool blue | #2C6E9F | Meaning-coded series/state one |
| Warm amber | #E8A33D | Meaning-coded series/state two |
| Quiet grey | #8A8F98 | Secondary linework, gridlines, source lines |

### Fallback Typography

| Role | Primary | Fallback Tail | Character |
|---|---|---|---|
| Headline & standfirst | Georgia | Times New Roman, serif | Confident editorial serif, generous leading |
| Body & captions | Segoe UI | Arial, Helvetica, sans-serif | Neutral, highly legible |
| Graphic labels | Arial | Helvetica, sans-serif | Small all-caps, wide tracking, one size deck-wide |
| Figures & data | Arial | Helvetica, sans-serif | Tabular numerals where available |

## VI. Image & Icon Direction

- **Preferred Image Rendering**: custom
- **Image Rendering References**: editorial, vector-illustration
- **Image Rendering Behavior**: Magazine information-graphic rendering: composed with editorial pacing, restrained colour, and confident negative space (from editorial), executed as clean flat vector forms with uniform thin outlines and no gradients (from vector-illustration) — then constrained by the science-illustration conventions above: two-to-three line weights, the deck's single open arrowhead, and colour only as meaning. The result should look like a printed magazine explainer, not a SaaS illustration.
- **Image Usage**: Authored explanatory graphics carry the deck. Photography earns its place only as evidence — the real instrument, organism, site, or artifact — never as mood. Decorative topical imagery (glowing padlocks, abstract network globes) is out of character.
- **Image Treatment**: Evidence photographs are framed within the grid with a caption and credit; any processing or false colour is stated. Reproduced external figures keep fidelity with translated labels alongside. No full-bleed image pages inside explanatory sections.
- **Icon Treatment**: Icons only as small labelled glyphs inside graphics — thin-line, one weight, matching the graphic's ink. Meaning fixed deck-wide, always introduced with a word. Icon grids never substitute for explanation.

## VII. Review Focus
<!-- visual-review-trigger: explicit-user-only -->
> Apply this section only after the user explicitly activates visual review. It never triggers that stage.

- One open arrowhead design and one graphic-label type size used across the entire deck.
- Callout numbers read in the intended order and every callout's leader line touches its subject; no crossing leaders.
- The headline is a plain-language sentence stating the concept; the three-second read works from headline plus graphic alone.
- Every visible number has a source line; estimates are visually distinct from measurements.
- Colour appears only where it carries meaning, and each hue keeps one referent deck-wide.
- Simplifications are declared in the caption, and analogies are marked as analogies.
- Body text and graphic labels are legible on a laptop in a lit room.
