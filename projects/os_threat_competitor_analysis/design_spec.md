<!-- ppt-master-schema: design-spec/v1 -->
# OS Threat vs Competitors - Design Spec

## I. Project Information

| Item | Value |
| --- | --- |
| Project Name | os_threat_competitor_analysis |
| Canvas Format | PPT 16:9 (1280 × 720) |
| Page Count | 16 |
| Primary Language | en |
| Target Audience | Competitive briefing for the OS Threat month-12 funded launch |
| Communication Intent | Compare the month-12 platform with Filigran and the other profiled products, categories first and features second |
| Desired Audience Outcome | A reader can place OS Threat against each product on NIST CSF categories and on the features the category grid does not show |
| Core Message / Ask / Action | Eight NIST categories beat every single product in the set, and they do not beat Filigran's nine; the incident dialects, five iframes, and the OS-Scan context graph sit outside that count |
| Delivery Context | Briefing deck |
| Artifact Afterlife | Leave-behind |
| Reading Mode | balanced |
| Content Strategy | Brief the month-12 product from the seed profiles. Score NIST CSF 2.0 at category level as listed or not listed. Do not add categories or features the extracts do not list. |
| Design Style | Science Editorial |
| AI Image Acquisition Path | not applicable |
| Generation Mode | continuous |
| Spec Refinement | disabled |
| Speaker Notes | disabled — the confirmed outline was visual-only and did not request notes |
| Custom Animations | disabled — the confirmed outline did not request object or page motion |
| Narration Audio | disabled — the confirmed outline did not request narration |
| Created Date | 2026-12-11 |

- **Template Application**: Science Editorial supplies the explanatory method, palette, and typography. Pages stay flat. No brand, layout, or deck workspace is installed.

## II. Canvas Specification

| Property | Value |
| --- | --- |
| Format | PPT 16:9 |
| Dimensions | 1280 × 720 |
| viewBox | `0 0 1280 720` |
| Margins | 44px safe margin |
| Content Area | Inside the margin, headline band above a hairline, graphic on the left, numbered notes on the right |

## III. Visual Theme

### Theme Style

- **Mode**: custom
- **Mode References**: instructional
- **Mode Behavior**: One claim per page, a left graphic, and numbered notes on the right. The sequence teaches the comparison.
- **Visual style**: custom
- **Visual Style References**: editorial, data-journalism
- **Visual Style Behavior**: Kicker, serif headline, italic standfirst, hairline rules, and a source line. Thin linework and one open arrowhead. Colour appears only where a listing or a claim changes meaning.
- **Theme**: Science-magazine explainer for a competitive briefing
- **Tone**: Direct, sourced, and sparing with colour

### Color Scheme

| Role | HEX | Purpose |
| --- | --- | --- |
| Background | #FFFFFF | Page ground |
| Secondary background | #F4F1EA | Quiet field behind the notes column |
| Primary | #1A1A1A | Ink, rules, and body |
| Accent | #C8102E | Kickers and the structural callout mark |
| Secondary accent | #2C6E9F | OS Threat marks and categories both sides list |
| Highlight | #E8A33D | A category or claim only one side lists |
| Body text | #1A1A1A | Prose |
| Muted | #8A8F98 | Sources, quiet labels, and not-listed marks |

## IV. Typography System

### Font Plan

| Role | Character (Reference) | Primary | English if non-English | Fallback tail |
| --- | --- | --- | --- | --- |
| Title | editorial serif | Georgia | Georgia | Times New Roman, serif |
| Body | neutral sans | Segoe UI | Segoe UI | Arial, Helvetica, sans-serif |

- **Title stack**: Georgia, Times New Roman, serif
- **Body stack**: Segoe UI, Arial, Helvetica, sans-serif

### Font Size Hierarchy

| Purpose | Anchor Size (px) |
| --- | ---: |
| Body | 15 |
| Title | 28 |
| Subtitle | 16 |
| Annotation | 12 |

## V. Layout Principles

### Deck-wide Direction

- **Hierarchy direction**: Kicker, then the claim in the headline, then the graphic, then the numbered notes.
- **Composition tendency**: Explanatory graphic on the left, notes column on the right, source line at the base.
- **Cross-page continuity**: The same kicker treatment, hairline, open arrow, and colour code recur. Blue marks OS Threat or a shared listing. Amber marks a listing only one side has. Red stays structural.
- **Spacing posture**: Anchor pages stay open. Product pages breathe. Comparison pages carry more rows without shrinking the headline.

## VI. Icon Usage Specification

- **Primary bundled library**: none

| Icon Path | Suitable Scenarios |
| --- | --- |

## VIII. Image Resource List

| Filename | Dimensions | Ratio | Purpose | Type | Layout pattern | Crop Policy | Acquire Via | Status | Reference | text_policy | page_role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

## IX. Content Outline

### Part 1: OS Threat

#### Slide 01 - Title

- **Audience move**: Unplaced → knows this is a month-12 competitive briefing scored like the extracts
- **Layout**: Open title page. The claim sits in the headline. Three reading rules sit beneath it as a short stack. No notes column.
- **Title**: OS Threat vs Competitors
- **Core message**: A month-12 briefing, scored the same way as the competitor extracts
- **Content**: Kicker "Competitive briefing". Standfirst: NIST CSF 2.0 categories, listed or not listed, plus the features the grid does not count. Three rules: category level only; one home per claim; month-12 launch, not today's prototype. Source line names the seed profiles, December 2026.
- **Cover impact**: The title is the hook. The three rules tell the reader how every later page is scored.

#### Slide 02 - Company

- **Audience move**: Knows the briefing rules → can name the company and the four claim homes
- **Layout**: Left stack of four homes feeding one company union. Right column carries the company facts and the eight category names.
- **Title**: Five people, one platform, four homes for a claim
- **Core message**: OS Threat Pty Ltd is the union of three native apps and the service platform
- **Content**: Sydney, 5 staff, pre-funding, completely open source and free. Homes: OS-Triage (dialects, evidence, national reporting, five iframes), OS-Scan (DSL, CLI, OSINT APIs, context graph), OS-Alert (OCSF summaries), platform (service runtimes). Company categories: DE.AE, DE.CM, ID.AM, ID.RA, RS.AN, RS.CO, RS.MA, RS.MI.

#### Slide 03 - OS-Triage

- **Audience move**: Knows the company → can describe the incident product and its four categories
- **Layout**: Left: incident object with eight dialect labels and five iframe chips. Right: what the user does, then the category list.
- **Title**: A native STIX incident, not a feed store
- **Core message**: Users file sightings and incidents, then report them to ASD, GCHQ, or CISA
- **Content**: Eight dialects, about 140 concepts: STIX 2.1, ATT&CK, ATLAS, Malware MBC, Kestrel observables, OCA Indicators of Behavior, CTID Attack Flow, US DoD incident core plus an evidence model. Five iframes: Attack Navigator, ATLAS Navigator, Malware MBC Navigator, Attack Flow Builder, and D3FEND CAD. CAD is independent of the D3FEND knowledge base and navigator. Users drag framework objects into a sighting or incident. Categories: DE.AE, RS.AN, RS.CO, RS.MA.

#### Slide 04 - OS-Scan

- **Audience move**: Knows the incident product → can describe the scan and what it refuses
- **Layout**: Left: three inputs (CLI apps, OSINT APIs, Caldera tests) converging on one context graph. Right: the DSL claim, the Caldera API note, and the category list.
- **Title**: One context graph from CLI, OSINT, and Caldera
- **Core message**: DSL workflows run CLI apps, OSINT APIs, and Caldera tests on a shared ontology
- **Content**: Caldera lives on the platform; OS-Scan calls its API. The context graph is not the STIX incident; they meet by API. No MDM or software-update protection. Categories: ID.AM, DE.CM, ID.RA, DE.AE.

#### Slide 05 - OS-Alert

- **Audience move**: Knows the scan → can see the alert console as a starter, not a SIEM
- **Layout**: Left: one OCSF summary splitting toward incident, hunt, and playbook. Right: the boundary notes and the single category.
- **Title**: Summary alerts that start the next job
- **Core message**: OCSF summaries from the SIEM start an incident, a Kestrel hunt, or a CACAO playbook
- **Content**: Holds summaries, not SIEM detail. Category: DE.AE only. Playbook execution stays on the platform.

#### Slide 06 - Platform

- **Audience move**: Knows the three apps → can see which runtimes they call
- **Layout**: Left: service-manager rail with the third-party names. Right: the integration claim and the five platform categories.
- **Title**: Existing tools, already installed, on one service manager
- **Core message**: Electron hosts third-party runtimes so the native apps can call them
- **Content**: Kestrel and STIX-Shifter (35 systems), Jupyter host, CACAO Roaster, CACAO SOARCA, MITRE Caldera, CISA CSET, MITRE D3FEND knowledge base and navigator in their own tab, capa, CAPE v2, NSA Ghidra in a sandbox that hosts VirtualBox. D3FEND CAD is the fifth OS-Triage iframe, not this tab. Categories: DE.AE, DE.CM, ID.RA, RS.MA, RS.MI.

### Part 2: Direct products

#### Slide 07 - OpenCTI

- **Audience move**: Has the OS Threat shape → can place OpenCTI in the same shape
- **Layout**: Left: feed inputs into a STIX graph, with a stopped arrow at "transmit the incident". Right: six categories and the open-source note.
- **Title**: OpenCTI stores STIX; it does not transmit the incident
- **Core message**: A threat-intel graph of ingested feeds, sharing standard STIX and ATT&CK
- **Content**: Six categories: DE.AE, ID.IM, ID.RA, RS.AN, RS.CO, RS.MA. ID.IM is tagged without a training description in the extract. Delivered as open-source software, plus a hosted enterprise.

#### Slide 08 - OpenBAS

- **Audience move**: Has OpenCTI → can separate adversary emulation from OSINT
- **Layout**: Left: exercise loop (plan, run, train, feedback) with Caldera named as an integration. Right: seven categories, with ID.IM and PR.AT marked as the training pair.
- **Title**: OpenBAS is the Caldera-class product
- **Core message**: Exercise and training, not an OSINT workbench
- **Content**: Seven categories: DE.AE, DE.CM, ID.IM, ID.RA, PR.AT, RS.AN, RS.MI. Community Edition or Filigran-hosted enterprise. The vendor page says OpenAEV where the product file says OpenBAS.

#### Slide 09 - OpenERM

- **Audience move**: Has the two larger Filigran products → sees that OpenERM does not extend the union
- **Layout**: Left: a short product card with a single category chip. Right: the early-2025 note and the CSET comparison, both inside ID.RA.
- **Title**: OpenERM adds no new category
- **Core message**: A two-sentence, TI-driven risk product scheduled for early 2025
- **Content**: ID.RA only. Not described as built on NIST control documents. CSET is OS Threat's NIST posture questionnaire, also scored ID.RA.

#### Slide 10 - Attack Surface Protection

- **Audience move**: Leaves Filigran → can compare the scan neighbour without inventing a patcher
- **Layout**: Left: three category chips shared with the scan job. Right: what the extract says, and the software-update absence on the OS Threat side.
- **Title**: Same three scan categories, no CLI catalogue
- **Core message**: CTI-prioritized remediation, not a patch manager in this extract
- **Content**: DE.CM, ID.AM, ID.RA. The extract does not name MDM. OS-Scan still has no software-update protection; that absence is a user brief, not a scored ASP feature.

#### Slide 11 - Maltego

- **Audience move**: Has the scan neighbour → can place the graph tool
- **Layout**: Left: transforms feeding a graph, with CLI marked not listed. Right: two categories and the licensing facts.
- **Title**: Maltego is a licensed graph, weak on CLIs
- **Core message**: Transforms and a graph, not a DSL of CLI apps
- **Content**: DE.AE, ID.RA. The company develops and licenses software. Vendor page: funding $100M, estimated revenue $57M.

### Part 3: The comparison

#### Slide 12 - Filigran categories

- **Audience move**: Has both sides → can see the only category-count gap
- **Layout**: Three columns: shared seven, OS Threat only, Filigran only. Right notes explain why the count is not "the same eight plus one".
- **Title**: Eight categories, against Filigran's nine
- **Core message**: Shared seven, OS Threat only ID.AM, Filigran only ID.IM and PR.AT
- **Content**: Shared: DE.AE, DE.CM, ID.RA, RS.AN, RS.CO, RS.MA, RS.MI. OS Threat only: ID.AM, from OS-Scan. Filigran only: ID.IM and PR.AT, from the OpenBAS training loop. OpenCTI is also tagged ID.IM without supporting training text.
- **Visualization**: A three-group category comparison. Shared names in blue, one-sided names in amber. Qualitative grouping, not a catalog chart.

#### Slide 13 - Filigran features

- **Audience move**: Has the category gap → can see the jobs that share a category and still differ
- **Layout**: Left: five feature rows (incident dialects, OSINT context graph, OCSF alerts, CACAO, malware bench) marked listed for OS Threat. Right: what OpenCTI, OpenBAS, and OpenERM actually do.
- **Title**: Inside the shared categories, the jobs differ
- **Core message**: Incident dialects, the OSINT context graph, alerts, CACAO, and the malware bench are not extra NIST names
- **Content**: OpenCTI ingests feeds into a STIX graph. OpenBAS emulates attacks and lists Caldera as an integration. Neither runs a CLI and OSINT workbench. OpenERM does not extend the Filigran union past ID.RA.

#### Slide 14 - OS Threat vs 6 competitors

- **Audience move**: Has the Filigran result → can place the other companies on the same category axis
- **Layout**: Full-width company category table, then three short notes. File: `14_os_threat_vs_6_competitors.svg`.
- **Title**: Broader Capability than Most on Launch, But Not Quite Equivalent to OpenCTI
- **Core message**: OS Threat lists 8 categories and Filigran lists 9. ID.IM and PR.AT are Filigran only. RS.CO is listed only by OS Threat and Filigran.
- **Content**: Companies in the table: OS Threat 8, Filigran 9, Intel 471 4, GateWatcher 7, NetWitness 7, Ontic 3. Intel 471's four names sit on Attack Surface Protection and TITAN and do not add a fifth. GateWatcher and NetWitness list PR.IR at company level, and NetWitness also lists PR.PS, without assigning those names to a product page. ID.AM is also listed by Intel 471, GateWatcher, and NetWitness.
- **Visualization**: A company category table. A yes mark is listed. A blank cell is not listed. OS Threat marks are blue. Filigran marks are amber.

### Part 4: Judgment

#### Slide 15 - SWOT

- **Audience move**: Has the grids → can hold the open-source judgment without inflating the count
- **Layout**: Four quadrants in a hairline cross. Each quadrant is three short lines.
- **Title**: Free, integrated, and earlier in its life
- **Core message**: Completely open source and free; it hosts tools that already have users, so it is less developed and can move faster
- **Content**: In this extract set only Filigran describes open-source products. Strengths: free and open source, four claim homes, existing tools with existing users. Weaknesses: 5 staff, Sydney, pre-funding, month-12, no ID.IM or PR.AT, no software-update protection. Opportunity: buyers who already run Caldera, Kestrel, or Ghidra. Threat: funded vendors (Filigran funding $114.6M, Ontic $286.7M) and licensed incumbents such as Maltego.

#### Slide 16 - Conclusions

- **Audience move**: Has the SWOT → leaves with the two grids kept distinct
- **Layout**: Three numbered closing lines, full width, no second column. The last line is the feature difference the count cannot see.
- **Title**: Count categories, then read the job
- **Core message**: The NIST grid supports "broader than each product." It does not support "broader than Filigran."
- **Content**: One: eight categories against Filigran's nine. Two: ID.AM on the OS Threat side, ID.IM and PR.AT on the Filigran side. Three: the native incident, the five iframes, and the OS-Scan context graph are the difference the count cannot see.
- **Closing impact**: The page resolves the briefing by separating the category result from the feature result.

## X. Speaker Notes Requirements

- **Generation**: disabled
