# First 4 Slides

rules: Yiou must use the science-editorial style, which produced these four slides, e.g. projects\os_threat_ppt169_20260821\sources\distilled_theme_examples\science-editorial\slide-09.svg 

produce 

## 1. Title

OS Threat
Using Open-Source to Engage a Country's "Herd Defence"

OUR GOAL: OS-Threat aims to build bridges between the Government and Company’s using Cybersecurity Standards, so they can share reports, sightings, resources, intelligence and collaborate on problems, at speed, creating a step-change in Cyber Threat Readiness, engaging Herd Defences.

## 2. Slide 1 (refined final) -> SITUATION: Countries Cannot Defend Companies Against Bad Actors Because of Vendor Silos

**Rendered artifacts:** `sources/first_4_slides/slide-01.svg` and `sources/first_4_slides/slide-01.png`  
**Style:** science-editorial  
**Refinement sources:** `sources/.seed/02_Refinement_of_Slide_1.md`, then `sources/.seed/02B_Refinement_of_Slide_1.md` (plus locked grill decisions)

**Title / standfirst (unchanged):**
- Kicker: `SITUATION`
- Title: Countries cannot defend companies against bad actors because of vendor silos
- Subtitle: ASD can only share with < 500 out of the > 1 million Australian businesses employing staff

### 2.1 Eight-section layout

The slide is divided into **8 numbered sections** (title + footer + 6 content bands). Below the title, the remaining page (above the footer) is split into **vertical thirds**, then each third is split left/right:

| # | Section | Placement |
|---|---|---|
| 1 | Title | Top, full width |
| 2 | Government bar charts | Top 1/3, left |
| 3 | ASD services to government only | Top 1/3, right |
| 4 | Business bar charts | Middle 1/3, left |
| 5 | ASD services to both business and government | Middle 1/3, right |
| 6 | Exploded View (pancake stack) | Bottom 1/3, **left** |
| 7 | Five Line Summary of the Situation | Bottom 1/3, **right** |
| 8 | Sources footer | Bottom, full width |

Left column group title (spans §2 + §4 conceptually): **THE ENTITIES ASD IS RESPONSIBLE FOR PROTECTING** — large, obvious, matching the right column group title size.  
Right column group title (spans §3 + §5): **ASD SERVICES DELIVERED IN 2024/2025** — same size as the left group title.

### 2.2 Key ideas the slide must communicate

- Every country has a body like ASD responsible for internet and cybersecurity.
- ASD has markedly lifted government posture — < 1,000 entities on one shared Microsoft Azure/Sentinel cloud.
- > 1 million employing businesses run across many vendor silos that keep products closed and data private.
- There is not even a common machine-readable incident report for compromised companies.
- So every country stays deeply limited in the help it can give its companies.

Magnitude language that must stay verbally distinct in labels:
- \> 1 million businesses using different vendors
- < 1,000 government entities on the same cloud
- ASD has done well with government, but can only produce tiny impacts with business

### 2.3 §2 Government bar charts (top-left)

**Group subtitle:** `GOVERNMENT · < 1,000 ENTITIES, ALL ON MICROSOFT Azure/Sentinel`

Bars (counts from **source A**), shown in the **final** coloured state using maturity mix from **source B** (L0 immature 10% pale red / L1 68% light blue / L2 22% mid blue; of 5 maturity levels), applied uniformly across all government bars:

```text
* Federal depts:           16
* State & territory:       85–90
* Local councils:          537
```

Keep the maturity legend and the note: *All government combined (~640) is less than 1/5th of the 200+ employee firms alone.*

**On-slide source markers (footer-style circles):** circled **A** at the **left edge of the left section**, vertically mid the government bar labels (marks the label/scale column); circled **B** just left of the maturity colour-legend swatches.

**Animation note (for later PPTX):** first reveal can show these bars grey with labels only; then colour using source B.

### 2.4 §4 Business bar charts (middle-left)

**Group subtitle:** `BUSINESSES · > 1 MILLION EMPLOYING FIRMS, MANY VENDOR SILOS`

Counts from **source C**. Keep 5–19 / 20–199 / 200+ bar lengths as previously refined (66% scale). The **1–4 employees** bar is **much longer** than 5–19: start stays at the bar column; the right end extends toward the page centreline (label `693,558` still left of x=636). Two vertical jagged breaks sit near that right end, **past** the right edge of the 5–19 bar.

**On-slide source marker:** circled **C** at the **left edge of the left section**, vertically mid the business bar labels (marks the label/scale column), same circle style as A/B/D.

```text
* 1–4 employees:           693,558   ← long jagged truncated bar (extends toward centreline)
* 5–19 employees:          232,200
* 20–199 employees:        68,214
* 200+ employees:          5,189
```

**Final colour state** (when Exploded View is shown; colours from **source D** rule):
1. **Stand Alone Silo** — pale negative red (same as L0, `#E8B4B4`) for 1–4, 5–19, 20–199, and the non-CTIS remainder of 200+.
2. **Collaborate with ASD** — exactly the CTIS service-card colours: light purple fill `#ede9fe` + thin purple stroke `#7c3aed` on the **450 CTIS** slice inside the 200+ bar (keep the whole bar’s black outline). Minimum visible width (~12px).

Under the business bars, show a two-swatch legend matching the maturity-legend style: red = `STAND ALONE SILO`; light-purple fill + purple stroke = `COLLABORATE WITH ASD` (**no “450”** in the legend text). Place the legend in the **right half of the left column**.

A **short purple** open arrow (`#7c3aed`) points **only** to the CTIS-good slice of the 200+ bar. Its **base starts on the §4/§6 divider** (does not overlap the Exploded View title). Purple label **`450 CTIS`** sits **immediately left of the arrow shaft** (mid-height) as the arrow’s callout — not beside the 5,189 count.

**Animation note (for later PPTX):** first reveal can show business bars grey; colour the two-group rule when the Exploded View appears.

### 2.5 §3 ASD services to government only (top-right)

**Section title:** `ASD Services to Government Only, all on Microsoft Azure/Sentinel`

Four rounded rectangles, stroke width **half** of the earlier version (1.25 instead of 2.5), colours unchanged. Card width is **80%** of the prior full-column width (inset **10% on each side**), still centred in the right column:

1. Malware analysis sandbox service  
2. Phishing Red Team simulations  
3. Vulnerability Scanning Service  
4. External Attack Surface Management: Assetnote  

### 2.6 §5 ASD services to both business and government (middle-right)

**Section title:** `ASD Services to Both Business and Government`

Four rounded rectangles, same half stroke width (1.25) and the same **80% centred width** as §3, in this **top→bottom** order (D → C → B → A). **CTIS and Critical Infrastructure Uplift colours are swapped** so the CTIS / Collaborate-with-ASD state is purple, not orange-near-red:

| Order | Service card | Fill / stroke |
|---|---|---|
| D | Cyber Maturity Measurement Program | yellow `#fef9c3` / `#ca8a04` |
| C | Critical Infrastructure Uplift Program | orange `#ffedd5` / `#ea580c` |
| B | Cyber Threat Intelligence Sharing (STIX/TAXII) | purple `#ede9fe` / `#7c3aed` |
| A | Cyber Hygiene Scanning Program | green `#dcfce7` / `#65a30d` |

```mermaid
flowchart TD
    classDef govOnlyStyle fill:#dbeafe,stroke:#64748b,stroke-width:2px,color:#1a1a1a,rx:15,ry:15
    classDef combined4Style fill:#fef9c3,stroke:#ca8a04,stroke-width:2px,color:#1a1a1a,rx:15,ry:15
    classDef combined3Style fill:#ffedd5,stroke:#ea580c,stroke-width:2px,color:#1a1a1a,rx:15,ry:15
    classDef combined2Style fill:#ede9fe,stroke:#7c3aed,stroke-width:2px,color:#1a1a1a,rx:15,ry:15
    classDef combined1Style fill:#dcfce7,stroke:#65a30d,stroke-width:2px,color:#1a1a1a,rx:15,ry:15
    classDef dividerStyle fill:#fff,stroke:#fff,color:#666

    E[Malware analysis sandbox service]:::govOnlyStyle
    F[Phishing Red Team simulations]:::govOnlyStyle
    G[Vulnerability Scanning Service]:::govOnlyStyle
    H[External Attack Surface Management: Assetnote]:::govOnlyStyle
    DIV["──────────────────────────────"]:::dividerStyle
    D[Cyber Maturity Measurement Program]:::combined4Style
    C[Critical Infrastructure Uplift Program]:::combined3Style
    B[Cyber Threat Intelligence Sharing (STIX/TAXII)]:::combined2Style
    A[Cyber Hygiene Scanning Program]:::combined1Style

    E --- F --- G --- H --- DIV --- D --- C --- B --- A
    linkStyle default stroke-width:0px
```

These same fill/stroke pairs are reused in the §6 pancake stack. The 200+ CTIS slice and its legend swatch use the **CTIS card pair** (`#ede9fe` / `#7c3aed`), not a solid dark-purple fill.

### 2.7 §6 Exploded View — pancake stack (bottom-left)

**Title:** `Exploded View · ASD Services to Business in 2024/2025` followed by circled **D** (same circle style as A/B/C), because the whole section is source D.  
**No subtitle. No bottom caption inside the section.** Use the full remaining height for the chart.

Four **centrally aligned** horizontal bars that touch like a pancake stack (source **D**), top→bottom:

| Order | Service | Businesses | Colour |
|---|---|---:|---|
| D | Cyber Maturity Measurement | 8 | yellow / `#ca8a04` stroke |
| C | Critical Infrastructure Uplift | 12 | orange / `#ea580c` stroke |
| B | Cyber Threat Intelligence Sharing | 450 | purple / `#7c3aed` stroke |
| A | Cyber Hygiene Scanning | 3,900 | green / `#65a30d` stroke |

Label rules:
- **A (3,900):** nearly full width of the bottom-left third; **title inside** the bar; number in outline colour.
- **B/C/D:** narrower, centred; **service name left-aligned outside** the bar in black; **number outside** in the outline colour.

### 2.8 §7 Five Line Summary of the Situation (bottom-right)

**Title:** `Five Line Summary of the Situation`

1. Every country has a body like ASD responsible for internet and cybersecurity.  
2. ASD has markedly lifted government posture — < 1,000 entities, one shared cloud.  
3. > 1 million businesses run on many vendors who profit from closed products and private data.  
4. There is not even a common machine-readable incident report for compromised companies.  
5. So every country stays deeply limited in the help it can give its companies.

### 2.9 §8 Sources footer

**Heading:** `Sources:` with circled **A / B / C / D** and **full URLs**, commas after each source, across the **full page width** in **exactly two lines** (compact footer height). Line 1 = A + B; line 2 = C + D, with circled **C aligned under circled A** (forced break after B — do not leave C hanging at the end of line 1). Footer body type is **9.5px** (circled letter labels **10px**). Letters remapped to match section prose:

- **A** — government entity counts → https://en.wikipedia.org/wiki/List_of_Australian_Government_entities,  
- **B** — government maturity colouring → https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/the-commonwealth-cyber-security-posture-in-2025?ref=search,  
- **C** — business entity counts → https://www.finder.com.au/credit-cards/business-credit-cards/business-statistics-australia,  
- **D** — ASD business service touchpoints + business bar colouring rule → https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/annual-cyber-threat-report-2024-2025

### 2.10 Locked decisions (grill + later refinements; do not reopen unless asked)

- Footer letters remapped to match section prose (not the original A=Finder ordering).  
- Exploded View left / Five Lines right.  
- Static SVG/PNG shows the **final coloured storytelling state** (gov maturity + business silo/CTIS split + coloured pancake).  
- 200+ count is **5,189**.  
- Keep maturity legend + “~640 < 1/5th…” note; drop old business compression / “1–4 not shown” captions.  
- Pancake labels use short service names.  
- CTIS good slice uses minimum visible width.  
- Keep `(STIX/TAXII)` on the CTIS service card.  
- **CTIS = purple** (`#ede9fe` fill / `#7c3aed` stroke); **Critical Infrastructure Uplift = orange** (`#ea580c`) — service cards, pancake stack, 450 slice, legend swatch, and leader arrow all use the CTIS purple stroke where relevant.  
- Business bars carry a two-state legend under the chart (shifted right): `STAND ALONE SILO` (pale red) and `COLLABORATE WITH ASD` (CTIS fill/stroke; no 450 in legend).  
- Short purple arrow from the §4/§6 divider to the CTIS slice, labeled **`450 CTIS`** to the left of the shaft.  
- On-slide circled sources: **A** and **C** at the left edge of the left section (beside the bar labels); **B** left of maturity legend; **D** at end of Exploded View title.  
- 1–4 employees bar is longer than 5–19, extending toward the centreline; jagged break past the 5–19 bar end.  
- §3 / §5 service cards are centred at **80% width** (10% inset each side).  
- Sources footer is compact: circled A–D, full URLs, commas after each source, **two lines with C under A**, at **9.5px** body / **10px** circled labels.


## 3. Slide 2 (refined) -> PROBLEM

**Rendered artifacts:** `sources/first_4_slides/slide-02.svg` and `sources/first_4_slides/slide-02.png`  
**Style:** science-editorial (inherit Slide 1 chrome)  
**Refinement source:** `sources/.seed/03A_Refining_2_to_4.md` §1

**Title / standfirst:**
- Kicker: `PROBLEM`
- Title: Last year cybercrime reports rose 16% and cost per report rose 50%
- Subtitle: Cybercrime reports, the business losses caused by each crime, and the number of vulnerabilities discovered all moved the wrong way in 2024–25.

### 3.1 Layout

| # | Section | Placement |
|---|---|---|
| 1 | Title | Top, full width |
| 2 | Left content | Top half pull-stats + bottom half horizontal cost bars |
| 3 | Right content | Top CVE yearly bars (source B) + bottom five-line summary |
| 4 | Sources footer | Bottom, full width — A then B |

### 3.2 Left evidence graphic

**Image subheading:** The number of hacks and vulnerabilities are increasing, as is the cost of each cybercrime

**Top half — two info boxes (percentage large black; value small red):**
- Hotline: **+16% YoY** · 42,500 calls answered 2024/25
- Avg. cost per report: **+50% YoY** · $80,850 average 2024/25

**Bottom half — horizontal grouped bars (blue shade series):**  
Keep title and byline. Longest bar = 2/3 of left-column width. Categories Small / Medium / Large; series 2022-23 / 2023-24 / 2024-25. Dollar labels at the end of each bar. No overall-average callout (now in the right info box). Honest non-monotonic series.

| Segment | 2022-23 | 2023-24 | 2024-25 |
|---|---:|---:|---:|
| Small | $45,965 | $49,615 | $56,571 |
| Medium | $97,203 | $62,870 | $97,166 |
| Large | $71,598 | $63,202 | $202,691 |

Circled **A** marks the whole left column (not only the top boxes).

### 3.3 Right column

**Top — vulnerabilities disclosed each year** (vertical bars, red shade ramp, count at the end of each bar):

2015 6,494 · 2016 6,449 · 2017 14,642 · 2018 16,510 · 2019 17,305 · 2020 18,322 · 2021 20,149 · 2022 25,071 · 2023 28,817 · 2024 39,962 · 2025 48,185

Circled **B** marks this chart.

**Bottom — five-line summary of the problem** (unchanged wording). Text box is 50% wider than the first wrap and centred in the right column, so it does not overlay the footer.

### 3.4 Sources

- **A** — left column (hotline, cost, size bars) → https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/annual-cyber-threat-report-2024-2025
- **B** — right CVE yearly series → https://jerrygamblin.com/2026/01/01/2025-cve-data-review/?_sp=c143f8da-770d-4c5b-9f2e-015fd5540904.1788243130875

### 3.5 Locked decisions (grill + 03A; do not reopen unless asked)

- Title unchanged; standfirst as in §3 above (typos in 03A corrected: vulnerabilities / discovered all).
- Pull-stat hierarchy: YoY % large black, absolute value small red.
- Right info box is average cost, not CVE count (CVE series moved to right-top).
- Horizontal blue cost bars; vertical red CVE bars; five-line summary in the right-bottom (50% wider wrap, centred).
- Left column is a 50/50 split (pull-stats / cost bars), with even vertical spacing.
- Footer A + B as above.


## 4. Slide 3 (refined) -> IMPLICATION

**Rendered artifacts:** `sources/first_4_slides/slide-03.svg` and `sources/first_4_slides/slide-03.png`  
**Style:** science-editorial (inherit Slide 1 chrome)  
**Refinement source:** `sources/.seed/03A_Refining_2_to_4.md` §2

**Title / standfirst:**
- Kicker: `IMPLICATION`
- Title: More than two-thirds of cybersecurity professionals want standards, integration, and platforms
- Subtitle: Businesses purchase primarily for integration. Cybersecurity professionals say complexity, hype, and weak standards are holding the stack back.

### 4.1 Layout (seed two-panel; deliberate exception to commentary-column doctrine)

Two equal visual panels below the title (centreline x=636), plus sources footer. Title + standfirst supply the narrative glue; no prose commentary column.

| # | Section | Placement |
|---|---|---|
| 1 | Title | Top, full width |
| 2 | Business priorities figure | Left |
| 3 | Professional opinions figure | Right |
| 4 | Sources footer | Bottom, full width |

### 4.2 Icon-pole chart grammar (03A refinement — replaces plain bars)

All three figures use the same visual metaphor: a bar with a **circle of double the bar width sitting on its tip**, a **white icon** inside the circle representing the data series, the **percentage in bold black beyond the circle**, and the short answer description on the other side of the bar. Bars in each figure use shades of **one colour**, light → dark in reading order (lightest still dark enough to carry a white icon). Vertical bars share one bottom baseline; horizontal bars share one left origin.

### 4.3 Left top — How businesses seek to integrate the stack (blue ramp, vertical)

| % | Icon | Answer |
|---:|---|---|
| 46% | network hub | Integrate through the SIEM platform |
| 46% | funnel | Considering consolidating vendors |
| 53% | overlapping circles | Buy for integration with other systems |
| 53% | gear | Buy platforms to integrate security tech |

### 4.4 Left bottom — Purchase considerations, ranked (amber ramp, vertical)

| % | Icon | Answer |
|---:|---|---|
| 46% | dollar | Cost |
| 37% | puzzle | Product integration capabilities |
| 32% | pointer | Ease of use |
| 30% | star | Analyst / third-party ratings |
| 27% | sliders | Ability to customize |

Keep byline: Cost still #1; product integration is #2 — the tension behind the NEED.

### 4.5 Right — Professionals on standards, integration, platforms (teal ramp, horizontal, full height)

| % | Icon | Answer |
|---:|---|---|
| 66% | zigzag (complexity) | Many security products are too complex to use to their full potential |
| 73% | megaphone | Vendors engage in hype over substance |
| 77% | open padlock | Want more support for open standards |
| 83% | plug | Future interoperability depends upon established standards |
| 84% | chain links | A product’s integration capabilities are important |

Percentage right of the tip circle; description below each bar at 15px. Teal so the series reads as constructive professional consensus (supports the NEED), not a warning.

### 4.6 Source

- **A** — applies to **both** left and right sides (circled A on each side) — ESG / ISSA Research Report: Security Process and Technology Trends (Jul 2022)  
  `sources/background/research_on_cybersecurity_professionals/ESG-ISSA-Research-Report-Security-Process-and-Technology-Trends-Jul-2022.pdf`

### 4.7 Locked decisions (grill + 03A; do not reopen unless asked)

- Two equal visual panels (accepted exception to left-schematic / right-commentary doctrine for this evidence slide).
- No plain bar charts: icon-pole grammar as in §4.2 (bar + double-width icon circle + % + description).
- Three colour ramps, meaning-coded: cool blue = how businesses integrate; ochre = why they buy; teal = professionals on standards/integration (constructive, supports the NEED). Each light → dark in reading order.
- Left = two vertical figures spread across the half; right = one horizontal figure filling the column.
- Standfirst: "Businesses purchase primarily for integration. Cybersecurity professionals say complexity, hype, and weak standards are holding the stack back."
- Global professional/buyer survey framing (not an ASD operational claim); source A marks both sides.


## 5. Slide 4 -> NEED: We need open, standards-based bridges between government and every business silo

**Rendered artifacts:** `sources/first_4_slides/slide-04.svg` and `sources/first_4_slides/slide-04.png`  
**Style:** science-editorial (inherit Slide 1 chrome; this is the only Slide 4, not a variant)

**Title / standfirst:**
- Kicker: `NEED`
- Title: We need open, standards-based bridges between government and every business silo
- Subtitle: Authenticated, encrypted links — built on open source and OASIS cybersecurity standards — to share sightings, incidents, resources, intelligence, and playbooks at speed.

The figure band between the header rule and the footer rule is **empty for now**. The PNG crop did not sit cleanly in the 16:9 band; wait for an SVG of the illustration (or paste the PNG later) before filling that space.

Footer: section name "Why Can't Countries Harden their Cybersecurity Defences?" and page number at the bottom right of the slide.

### 5.1 Single Page Image -> 4357 x 2500 

Synopsis: ASD needs to harden businesses and government entities against cybercrime through standards-based bridges and open source portal,so that the etnire country can engage cynersecurity Herd Defence over 3 stages

#### 5.1.1 Concept of the Image

- Every country has a body like ASD (Australian Signals Directorate) responsible for internet and cybersecurity, ASD is the guardian of the ~1 million businesses (1–4 employees: 693,558, 5–19 employees: 232,200, 20–199 employees: 68,214, 200+ employees: 5,189) and 640 government entities (Federal depts:16, State & territory:85–90, Local councils:537).
- ASD has been able to harden the ~1,000 government entities, because they are all on the same vendor provider (Microsoft). But even there progress is inconsistent 
- But the ~1 million businesses in Australia are on many different SIEM and MSP vendor providers (e.g. SIEM exemplars, MSP exemplars see below), each vendor/MSP provider with its own custom data format (i.e. a silo), isolated from ASD, only able to share with their vendor/MSP and unable to share data with ASD or anyone else.
- So ASD can only share threat intelligence with 450 businesses, a single element of the services they provide the government entities, and a tiny fraction of total businesses
- If each ASD Shared Services/Protocol Pair can be visualised as a thick hose, with plugs at both ends, enabling exchange of a single type of resource/data/collaboration/advice etween ASD and a software portal used by the business, then we can weave the many ASD Shared Services/Protocol Pairs all together (e.g. ASD Shared Services/Protocol Pairs below.) to build the bridges between ASD and the businesses.
- ASD could build an open source, free portal for every business that has a native plugin so it can exchange data with the top 10 SIEM vendors and the top 10 MSP vendors. The portal then uses the standards to build the bridge to ASD for the top 15,000, most skilled businesses, stage 1, then the top more limited expertise 100,000 businesses, stage 2, finally the rest of the 1 million businesses with very little expertise, stage 3.
- ASD uses the existing government myGovID system to authenticate users, and then business users are able to use the bridge to share sightings, process incidents, scan for vulnerabilities, share resources and playbooks with ASD, and collaborate on problems at speed.
- The system is to be rolled out through the ~1 million business in 3 stages, driven by the skill of the users, which is usually driven by the number of employees in the business, the larger the number of employees, the more skilled the cybersecurity personnel. Initially we focus only on cybersecurity professionals as the end users (most skilled -> top 10,000 - 15,000 businesses), as a second stage we can simplify everything and deliver it to any IT professional (medium skill -> top 200,000 businesses), and at a third stage it could be simplified so the portal can be operated by people with only business expertise (no skill -> the rest of the 1 million). Admittedly many people use MSP's to avoid having skills, and MSP's can use one of these portals for each business


**SIEM exemplars (seed + others):** Microsoft Sentinel, Splunk ES, IBM QRadar, Palo Alto Cortex XSIAM, CrowdStrike Next-Gen SIEM, Rapid7 InsightIDR, SentinelOne Singularity AI SIEM, Elastic Security, Google SecOps (Chronicle), NetWitness, + others.
**MSP exemplars (seed):** Gridware, CyberCX, Macquarie Cloud Services, Thales Cyber Services ANZ, Interactive, Red Piranha, InfoTrust, AUCyber, Rapid7, Arctic Wolf.

**ASD Shared Services/Protocol Channels Visualised as Four High Pressure Hoses OASIS, MITRE, NIST, and ASD, woven Together into a Bridge Connecting ASD and the open source Portal in a Business, where the portal plugs into the business's SIEM, and the bridge connects to the ASD SOC, each with four high pressure hoses, with multiple plugs except for NIST, which only has one plug:**

OASIS:
- STIX/TAXII - US DoD Incident Reporting (Cybersecurity Incident Reporting Framework)
- OASIS OCA Kestrel - Hunting within 35 different SIEM systems
- OASIS OCA IoB - Indicators of Behaviours (Patterns that kick off automated CACAO responses)
- OASIS CACAO - Cybersecurity Playbook Definitions and Execution Orchestration
- OASIS OpenC2 - Command and Control Language for CACAO Playbooks
MITRE:
- CVE/CPE - Common Vulnerabilities and Exposures / Common Platform Enumeration
- MITRE ATT&CK - Common Tactics and Techniques
- Mitre MBC - Malware Behaviour Characterisation
NIST:
- NIST OSCAL - Description of Security Posture
ASD:
  - Encrypted Services through myGovID Authentication
  - Secure Threaded Discussions
  - Remote Access Tunnel for ASD Assistance, if authorised by the business
  - Anonymised, STIX/TAXII Threat Intelligence Sharing (Multi-Party Computation)
  - Forensic Reports on each Breach by ASD, including tests for that breach to validate your own systems are secure
  - Sharing Open Source Rulesets Based on MITRE ATT&CK Techniques
  - Malware Analysis Sandbox Service
  - Red Team Simulations
  - Vulnerability, Attack Surface Scanning

#### 5.1.2 Representing Image Components

To visually simplify the idea, which is really about SIEM vendors and MSP providesrs, we can leave the Gvoernment entitities out of the illustration, and just show the businesses and the bridge. This is because the main role is to focus on the businesses, although the government may end up using it once it is setup.

There are six things that need to be represented in any illustration of the above concept, assume everything is in an isometric view:

1. ASD: Essentially, a fortress, containing the spies and security specialists, and the tools and technologies to keep the country safe from cybercrime. Imagine ASD up in the upper left of the illustration, and it is a forteress with spies and security guys, looking at a SCO centre, one of them is looking tinto a monitor, looking at the bridge
2. Business Entities and SIEM/MSP Providers: There are 10 SIEM exemplars plus 10 MSP examplars, listed above and there are probably many more SIEM providers when one considers the ~1 million Australian businesses. Each provider will have its own captive flock of large, medium and small businesses, connected in a one-way star topology and its own custom data format (i.e. a silo), isolated from ASD and everything else. Now there are far too many provider-based star networks, and far too many businesses, so we need to show only 3 SIEM providers and 3 MSP providers, and use text to indicate there are actually 10 SIEM providers and 10 MSP providers, and there are probably many more than that. Each of the 6 providers will have its own captive flock of large, medium and small businesses, connected in a one-way star topology and its own custom data format (i.e. a silo), isolated from ASD and everything else.
3. Exemplar Business SOC: There are too many business entities (data silos)  for all of them to be shown, and hence one expects a much scaled-down number of individual illustrations at various different sizes. However, even then most of the shapes will still be too small to view many detail, and hence one requires an Exemplar Business SOC to visually show the results inside a generic Enteprise Security operations centre. Imagine the Business Exemplar down on the bottom right of the image, diagronally across from the ASD, as a SOC Operations room. they have a SIEM connected to all of their instruments, all inside a silo, and there is a PC with portal software on it. The portal software has giant plugs connecting it to the bridge, and a giant custom connector pluggin it into the SIEM
4. Examplar Bridge: Form the examplar bridge between ASD Security Specialists and the portal running in the Exemplar business in detail, with four thick hoses,  woven together, with large, fluid-looking connectors plugging into the open source portal on the Business Exemplar side, and into the security specialist compute in the ASD SOC, so it looks like the ASD SCO guy can see into the exemplar network and do stuff through the bridge
5. Text Box containing the ASD Shared Services/Protocol Channels and the protocols details and a description of the services delivered by each, for each channel, as described above. this provides a textual explanation of the image, and is placed at the bottom left corner of the image. Make sure you also iclude various callout boxes and descriptions in the pciture to outline the above. Make sure the text is sized for a poster, nor a editorial piece, so the fionts are larger and more legible
6. Text box containing the 3 stages, Stage 1: Top 10,000 - 15,000 businesses, Stage 2: Top 200,000 businesses, Stage 3: Rest of the 1 million businesses.

Lets also set colouring to represent the three stages of bridge rollout, over time based on starting with a more complex interface and simplifying over time. Since it is based on skill, the rollout starts first with the largest buinesses with the most skilled cybersecurity professionals, before simplifying it so any IT specialist can use it, before simplyifying finally so everyone can participate. So Stage 1 = largest 100, Stage 2 = next 300, Stage 3 = rest of the smaller shapes. Perhaps use shades of blue to signify each stage, but up to you how you represent this. 

One anticipates that the image will be produced in svg, and that these rollouts can be shown through shading (e.g. assuming everyone gets to L2), and then these can be overlayed into a slide animation

#### 5.1.3 Style of the Image

science-poster

