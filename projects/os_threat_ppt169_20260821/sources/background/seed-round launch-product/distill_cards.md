# Incident Management — slide cards

Source: `Why OS-Threat Incident Management is Next Level v8.pptx` (26 slides).

Machine intake: `Why OS-Threat Incident Management is Next Level v8.md`, `_files/`, `.conversion_profile.json`.

Most slides are **static** (no `p:timing`). Sequence is slide-to-slide, not click-build. Only slides 3 and 20 have object animation. “COMPANY CONFIDENTIAL” is a recurring stamp, omitted from claims.

---

## Slide 1 — title

**Claim.** OS-Triage incident management is the game-changer because STIX dialects add together, and open-source apps/communities attach to that whole.

**Left schematic.** Title-art picture.

**Right commentary.**

- Why OS-Triage Incident Management Is the Absolute Gamechanger
- Understanding how the different STIX dialects add together
- So the whole is greater than the sum of the parts
- How adding other open-source apps and communities will revolutionise OS-Triage incident management

**How they work together.** Title slide: picture is atmosphere; text is the three-part thesis for the rest of the deck.

**Build sequence.** None.

**URLs.** None.

**Speaker notes.** None.

**Flags.** Title slide.

---

## Slide 2 — why STIX

**Claim.** STIX is the shareable language, and its extension mechanism is why dialects can stack — OpenCTI today only carries vanilla STIX + ATT&CK, not incidents.

**Left schematic.** Empty.

**Right commentary.**

- [STIX](https://oasis-open.github.io/cti-documentation/stix/examples.html) describes cyber threat information so it can be [shared, stored, and analysed consistently](https://oasis-open.github.io/cti-documentation/docs/Introduction_to_Structured_Threat_Information_Expression.pdf)
- Extension mechanism: publish a schema, others can use the new objects
- Supported by most vendors and all governments
- ASD uses [OpenCTI](https://filigran.io/platforms/xtm-suite/) for TI and STIX sharing
- [Only Microsoft integrates cloud alerts to STIX threats](https://www.cyber.gov.au/about-us/view-all-content/news-and-media/join-the-cyber-threat-intelligence-sharing-service-through-sentinel)
- OpenCTI supports [standard STIX](https://oasis-open.github.io/cti-documentation/stix/walkthrough) and [ATT&CK](https://attack.mitre.org/) only — an incident cannot be transmitted
- ASD also uses [ATT&CK Workbench](https://ctid.mitre.org/projects/attck-workbench/) and [D3FEND](https://d3fend.mitre.org/)

**How they work together.** All-prose slide. The left is empty so the argument is the page. Sets up why a *dialect stack* is needed.

**Build sequence.** None.

**URLs.** All seven links above.

**Speaker notes.** None.

**Flags.** “Only Microsoft…” is the deck’s claim.

---

## Slide 3 — no standard incident report

**Claim.** There is no standard incident report: every country, regulator, CERT, and intel body wants a different form; STIX + Incident-Core + ATT&CK (+ OSCAL/VERIS) is the proposed common collection.

**Left schematic.** Centre stack: OASIS STIX 2.1, Incident-Core-Ext, ATT&CK, then OSCAL/NIST and VERIS. Petals: International Intelligence (GCHQ, MI6, ASIO, CIA…), Defence Intelligence (NCF, ADF, US DoD), Country-wide Intelligence.

**Right commentary.** Title **There is No Standard Incident Report Anywhere**. Country columns USA / AUS / UK; Corporate Regulator (SEC, ASIC, FRC); National Group (CISA, ACSC, NCSC, Other?); CyberSecurity vs Governance processes; conversion processes between the stack and each form.

**How they work together.** Same teaching move as Herd Defence slide 34: the centre stack is one collection; the surrounding boxes are today’s incompatible reports. Clicks grow the zoo so the missing standard becomes obvious.

**Build sequence.**

| Step | Trigger | What appears |
|---|---|---|
| 1–3 | Click | STIX, ATT&CK, Incident-Core |
| 4 | Click | Cyber + governance processes, OSCAL, VERIS |
| 5–16 | Click | USA/AUS/UK, regulators, national groups, conversion |
| 17–23 | Click | Intel / defence / country-wide petals |

**URLs.** None.

**Speaker notes.** None.

**Flags.** The one heavily animated slide in this deck.

---

## Slide 4 — section: 8 dialects

**Claim.** Eight STIX dialects, cohered, become one incident description.

**Left schematic.** Title **8 Dialects Will Change the Game in Incident Management** and subtitle “Cohering all of the pieces into a single, powerful description of an Incident.”

**Right commentary.** Confidential stamp only.

**How they work together.** Divider for the dialect series (slides 5–12).

**Build sequence.** None.

**URLs.** None.

**Speaker notes.** None.

**Flags.** Section title. Numbering later collides (two “5.” and two “6.”).

---

## Slide 5 — dialect 1, STIX TI

**Claim.** Vanilla STIX 2.1 is the low-level layer: 18 SCOs, 19 SDOs, 2 SROs, 3 META — mainly static IoCs.

**Left schematic.** Three buckets with example objects and icons:

- SCO: ipv4-addr, email-message, email-addr, artifact
- SRO: relationship, sighting
- SDO: identity, course-of-action, campaign, attack-pattern

**Right commentary.** Title **1. Stix Threat Intelligence – Low Level Concepts**. Object counts; basic concepts for TI reports; primary focus is static IoCs (hashes, IPs). META / data-marking sits on the right.

**How they work together.** Left is a picture dictionary of the four STIX kinds. Right tells you this layer is *low* and *static* — the next dialects add height.

**Build sequence.** None.

**URLs.** None.

**Speaker notes.** None.

**Flags.** Static teaching slide.

---

## Slide 6 — dialect 2, ATT&CK

**Claim.** ATT&CK customises STIX into high-level TTPs (three matrices) and can live in the incident UI as Navigator / Workbench.

**Left schematic.** SDO examples: matrix, tactic, technique, sub-technique, procedure, mitigation, grouping, data-source, data-component, campaign — each with an icon.

**Right commentary.** Title **2. Mitre ATT&CK Objects – High-Level TTP’s**. Three matrices (Enterprise, Mobile, ICA). [ATT&CK](https://attack.mitre.org/) [customises STIX](https://github.com/mitre-attack/attack-stix-data/blob/master/USAGE.md#the-attck-spec). Embed [Attack Navigator](https://mitre-attack.github.io/attack-navigator/). [Workbench](https://ctid.mitre.org/projects/attck-workbench/) + [TAXII server](https://github.com/mitre-attack/attack-workbench-taxii-server) as another tab.

**How they work together.** Left shows the new object nouns. Right says these are *high-level TTPs*, not IoCs, and how they show up in the product.

**Build sequence.** None.

**URLs.** Five ATT&CK / CTID links above.

**Speaker notes.** None.

**Flags.** Source spelling: “Win, Max, Linux” (Mac). Trailing “]” in the Workbench sentence.

---

## Slide 7 — dialect 3, ATLAS

**Claim.** ATLAS reuses the ATT&CK data model for AI TTPs; OS-Triage could send incidents into that evidentiary chain.

**Left schematic.** SDO icons: matrix, tactic, technique, sub-technique, mitigation.

**Right commentary.** Title **3. Mitre’s AI ATLAS Objects – High-Level TTP’s**. [ATLAS](https://atlas.mitre.org/) uses ATT&CK’s model for AI; data as [STIX + Navigator layers](https://github.com/mitre-atlas/atlas-navigator-data); [Atlas Navigator](https://github.com/mitre-atlas/atlas-navigator) with a frequency heatmap; OS-Triage could contribute incidents as evidence.

**How they work together.** Same left-dictionary / right-definition pattern as slide 6, one layer more specialised (AI).

**Build sequence.** None.

**URLs.** Three ATLAS links.

**Speaker notes.** None.

**Flags.** —

---

## Slide 8 — dialect 4, MBC

**Claim.** Malware Behavior Catalog adds Objectives / Behaviours / Methods, mapped to ATT&CK, and is what capa/CAPE emit.

**Left schematic.** SDO icons: malware-behavior, malware-method, malware-objective, plus Malware(ext.).

**Right commentary.** Title **4. Malware MCB Objects – High-Level OBM’s**. [MBC overview video](https://www.youtube.com/watch?v=KY8Ty-0sdVU); catalogue in [STIX 2.1](https://github.com/MBCProject/mbc-stix2.1) and [Markdown](https://github.com/MBCProject/mbc-markdown); analysers convert to MBC — static [capa](https://github.com/mandiant/capa), dynamic [CAPE v2](https://github.com/kevoreilly/CAPEv2) reviewed in [capa web](https://cloud.google.com/blog/topics/threat-intelligence/dynamic-capa-executable-behavior-cape-sandbox/).

**How they work together.** Left names the three MBC nouns. Right ties them to ATT&CK and to the later malware tool-bench slides.

**Build sequence.** None.

**URLs.** MBC / capa / CAPE links above. (capa blog URL in the source uses `topics/threat-intelligence`.)

**Speaker notes.** None.

**Flags.** Deck says “MCB”; project is usually “MBC.”

---

## Slide 9 — dialect 5, Kestrel

**Claim.** Kestrel hunts across 35 STIX-Shifter systems, OCSF alerts, and OpenTelemetry, as composable hunt-flows.

**Left schematic.** SCO icons: oca-software, oca-process, oca-network-traffic / -ext, oca-user-acct, oca-geo, oca-event, oca-asset.

**Right commentary.** Title **5. OCA Kestrel – Hunting in Alert Systems**. [Kestrel language](https://kestrel.readthedocs.io/en/latest/overview/index.html) composes [hunt-flows](https://kestrel.readthedocs.io/en/latest/language/tac.html#hunt-flow) over [STIX-Shifter (35 systems)](https://stix-shifter.readthedocs.io/en/latest/CONNECTORS.html), [OCSF](https://schema.ocsf.io/1.5.0/?extensions=), [OpenTelemetry](https://opentelemetry.io/). Runs in Jupyter; Huntbook format for distribution.

**How they work together.** Left is the OCA observable vocabulary Kestrel talks. Right is “this is hunting, not TI objects.”

**Build sequence.** None.

**URLs.** Five Kestrel / OCSF / OTel links.

**Speaker notes.** None.

**Flags.** Numbered “5.” — later Attack Flow is also “5.”

---

## Slide 10 — dialect 6, IoB

**Claim.** Indicators of Behavior sit between ephemeral IoCs and abstract TTPs, and can drive CACAO playbooks.

**Left schematic.** Mixed SDO/SCO: oca-behavior, oca-playbook, oca-detector, oca-finding, oca-course-of-action-playbook-ext, oca-high-value-tool, oca-detection, oca-ttp-tagging.

**Right commentary.** Title **6. OCA IoB – Midway Between IoC’s and TTP’s**. [IoCs vs TTPs](https://opencybersecurityalliance.org/introducing-the-indicators-of-behavior-iob-sub-project/). IoB: dynamic patterns, proactive, contextual, machine-readable, can drive CACAO — all pointed at the [TIPS 2025 workshop PDF](https://github.com/opencybersecurityalliance/oca-iob/blob/main/Presentations/TIPS_2025_IOB_WORKSHOP/IOB%20Workshop%20TIPS.pdf).

**How they work together.** Left is the IoB object palette. Right is the “midway” argument that justifies adding this dialect.

**Build sequence.** None.

**URLs.** IoB intro + workshop PDF.

**Speaker notes.** None.

**Flags.** Numbered “6.” — DoD incident slide is also “6.” Source spelling: pattens.

---

## Slide 11 — dialect 5 (again), Attack Flow

**Claim.** Attack Flow turns individual TTPs into a sequence that reaches the adversary’s goal.

**Left schematic.** SDO icons: attack-flow, attack-action, attack-asset, attack-condition, attack-operator. Note on-slide: **Icons still to be done**.

**Right commentary.** Title **5. CTiD Attack-Flow – Strategic Flow of TTP’s**. [Overview](https://center-for-threat-informed-defense.github.io/attack-flow/overview/): from single behaviours to sequences. [Project](https://ctid.mitre.org/projects/attack-flow/). [Builder UI example](https://center-for-threat-informed-defense.github.io/attack-flow/ui/?src=..%2fcorpus%2fCISA%20AA22-138B%20VMWare%20Workspace%20%28TA2%29.afb).

**How they work together.** Left is the five flow nouns. Right is why sequence matters more than a bag of TTPs.

**Build sequence.** None.

**URLs.** Three Attack Flow links.

**Speaker notes.** None.

**Flags.** Numbering collision with Kestrel (“5.”). Incomplete icons called out in the source.

---

## Slide 12 — dialect 6 (again), DoD incident + evidence

**Claim.** US DoD Incident-Core is orthogonal: events, tasks, impacts, sequence — and OS-Threat added an Evidence model so an incident can carry any other dialect.

**Left schematic.** DoD SDOs: incident, event, task, impact, sequence; plus sighting-context / -framework / -hunt / -alert / -enrichment. Separate **OS-Threat Evidence Model** icons.

**Right commentary.** Title **6. US DoD – Incident Mgmt. – Orthogonal to All**. [DC3](https://github.com/dod-cyber-crime-center) [Incident-Core](https://github.com/dod-cyber-crime-center/cti-stix-common-objects/blob/main/extension-definition-specifications/incident-core/Incident%20Extension%20Suite.adoc) documents event/task/impact sequences. [OS-Threat fork](https://github.com/os-threat/cti-stix-common-objects/blob/main/extension-definition-specifications/incident-core/Incident%20Extension%20Suite.adoc) adds Evidence (ACH), behaviours, and Attack Flow. An incident can include CACAO, D3FEND, etc.

**How they work together.** Left shows the incident nouns plus the evidence add-on. Right says this layer is the *spine* the other dialects hang on.

**Build sequence.** None.

**URLs.** DC3 + both Incident-Core spec URLs.

**Speaker notes.** None.

**Flags.** Numbering collision with IoB (“6.”).

---

## Slide 13 — stacked dialects = ~140 concepts

**Claim.** Together the dialects are a multi-level STIX incident (~140 concepts) from raw IoCs up to strategy.

**Left schematic.** Vertical stack (low → high abstraction): STIX TI, ATT&CK TTPs, MBC OBMs, ATLAS, Kestrel, IoB, Attack Flow, US DoD Incident Management. Banner: **World’s Most Powerful Stix Incident Description** / **Stix 2.1 - Multi-Level, Incident Description** / **~140 Concepts**.

**Right commentary.** Matching labels on a **Level of Abstraction** axis: Raw IoCs → Indicators of Compromise → TTPs → malware OBM → attack flowchart → hunting in OCSF/OTel → playbooks on dynamic patterns → AI TTPs → Strategy.

**How they work together.** This is the payoff of slides 5–12: left names the dialects, right names the abstraction each one owns. Read bottom-to-top.

**Build sequence.** None.

**URLs.** None.

**Speaker notes.** None.

**Flags.** Static summary slide.

---

## Slide 14 — section: third-party apps

**Claim.** Next: integrate CACAO Roaster, SOARCA, D3FEND, and Caldera.

**Left schematic.** App names as the section title.

**Right commentary.** **Integrating 3rd-Party Open Source Applications**.

**How they work together.** Divider.

**Build sequence.** None.

**URLs.** None.

**Speaker notes.** None.

**Flags.** Section title.

---

## Slide 15 — CACAO Roaster

**Claim.** Roaster is the open-source designer/signer for CACAO playbooks and already talks to SOARCA.

**Left schematic.** Two product screenshots.

**Right commentary.** Title **OCA CACAO Roaster – Design workflows**. [Project](https://opencybersecurityalliance.org/cacao-roaster/); [web app repo](https://github.com/opencybersecurityalliance/cacao-roaster); [integrates with SOARCA](https://opencybersecurityalliance.org/announcing-cacao-roaster-v1-3-0/).

**How they work together.** Screenshots are the UI proof; text is the integration claim.

**Build sequence.** None.

**URLs.** Three Roaster links.

**Speaker notes.** None.

**Flags.** —

---

## Slide 16 — SOARCA

**Claim.** SOARCA is the headless CACAO + OpenC2 orchestration server that Roaster drives.

**Left schematic.** One architecture/product image.

**Right commentary.** Title **SOARCA CACAO – Orchestration Server**. [Concepts](https://cossas.github.io/SOARCA/docs/concepts/) (OpenC2 via APIs); [TNO write-up](https://www.tno.nl/en/newsroom/insights/2024/10/cybersecurity-soarca/); [Roaster + SOARCA demo](https://cossas.github.io/SOARCA/blog/2024/05/14/automating-security-responses-introducing-conditional-logic-support-in-soarca-demo/); “SOARCA is a server and has no UI.”

**How they work together.** Left shows the server. Right explains why Roaster exists (this thing has no UI).

**Build sequence.** None.

**URLs.** Three SOARCA links.

**Speaker notes.** None.

**Flags.** —

---

## Slide 17 — D3FEND CAD

**Claim.** D3FEND is the defence ontology; a CAD graph of a specific incident can be an iframe tab in the incident UI.

**Left schematic.** Two D3FEND/CAD screenshots.

**Right commentary.** Title **D3FEND - Cyber Attack-Defence (CAD) tool**. [1.0 launch](https://www.mitre.org/news-insights/news-release/mitre-launches-d3fend-10-milestone-cybersecurity-ontology); [catalogue vs ATT&CK](https://d3fend.mitre.org/); [CAD](https://d3fend.mitre.org/cad/) is an iframe / CMS tab.

**How they work together.** Screenshots are the graph UI. Text says it is a tab, not a separate product.

**Build sequence.** None.

**URLs.** Three D3FEND links.

**Speaker notes.** None.

**Flags.** —

---

## Slide 18 — Caldera

**Claim.** Caldera automates ATT&CK adversary emulation (17 plugins, agents) and can run as an OS-Threat app tab.

**Left schematic.** Two Caldera UI screenshots.

**Right commentary.** Title **Mitre Caldera - Automated Adversary Emulation**. [Site](https://caldera.mitre.org/); [plugin library](https://caldera.readthedocs.io/en/latest/Plugin-library.html); [install](https://github.com/mitre/caldera); [UI demo video](https://www.youtube.com/watch?v=W7fi0RVYiJE); can run in an OS-Threat tab.

**How they work together.** Screenshots show the emulation UI. Text is “this is how we test the TTPs the incident is talking about.”

**Build sequence.** None.

**URLs.** Four Caldera links.

**Speaker notes.** None.

**Flags.** —

---

## Slide 19 — section: CSET

**Claim.** Next: CISA CSET for critical-enterprise security posture (NIST controls).

**Left schematic.** Empty.

**Right commentary.** **Integrating Security Posture of Critical Enterprises — CISA CSET** / NIST Security Controls for Governance of Cybersecurity.

**How they work together.** Divider.

**Build sequence.** None.

**URLs.** None.

**Speaker notes.** None.

**Flags.** Section title.

---

## Slide 20 — CSET

**Claim.** CSET is a repeatable desktop self-evaluation of ICS/IT posture against recognised standards.

**Left schematic.** CSET screenshot.

**Right commentary.** Title **CISA CSET- Security Posture of Critical Enterprises**. [CISA CSET](https://www.cisa.gov/resources-tools/services/cyber-security-evaluation-tool-cset): systematic evaluation; desktop wizard for ICS and IT; [video](https://www.youtube.com/watch?v=B3xAh4iSRO0) on using government/industry standards.

**How they work together.** Screenshot is the wizard. Text is the governance hook (NIST/CISA), orthogonal to the STIX dialects.

**Build sequence.** Present in the file as one timed slide (26 appear effects in the earlier inventory). Treat as a screenshot-plus-bullets reveal, not a concept stack. Replay if the screenshot is built in pieces.

**URLs.** CISA CSET + YouTube.

**Speaker notes.** None.

**Flags.** Only non-slide-3 animation in this deck.

---

## Slide 21 — section: malware tool-bench

**Claim.** Next: capa + CAPE v2 + Ghidra as an open-source malware tool-bench.

**Left schematic.** Empty.

**Right commentary.** Section title and the three tool names.

**How they work together.** Divider.

**Build sequence.** None.

**URLs.** None.

**Speaker notes.** None.

**Flags.** Section title.

---

## Slide 22 — capa (static)

**Claim.** capa is rule-based static (and CAPE-json) analysis that emits ATT&CK + MBC, and can take Ghidra input.

**Left schematic.** Two capa UI screenshots.

**Right commentary.** Title **Capa- Static Analysis of Malware**. [Library](https://github.com/mandiant/capa) / [docs](https://mandiant.github.io/capa/): ATT&CK + MCB; [rules](https://github.com/mandiant/capa-rules/tree/master); [explorer web](https://github.com/mandiant/capa/tree/master?tab=readme-ov-file#capa-explorer-web); [CAPE json](https://cloud.google.com/blog/topics/threat-intelligence/dynamic-capa-executable-behavior-cape-sandbox); [Ghidra input](https://cloud.google.com/blog/topics/threat-intelligence/capa-harnesses-ghidra/); [Ghidra](https://github.com/NationalSecurityAgency/ghidra) with [vulnerability warning](https://github.com/NationalSecurityAgency/ghidra/security/advisories) (“Max?”). Extra: [capa-the-basics](https://cyberuniversity.tech/ctf/thm/capa-the-basics).

**How they work together.** Screenshots are the explorer. Text is the pipeline: binary → capa rules → ATT&CK/MBC objects that belong in the incident.

**Build sequence.** None.

**URLs.** All capa / Ghidra / tutorial links above.

**Speaker notes.** None.

**Flags.** On-slide note that Ghidra has vulns.

---

## Slide 23 — CAPE v2 (dynamic)

**Claim.** CAPE is the isolated dynamic sandbox; its artefacts feed capa.

**Left schematic.** Two CAPE screenshots.

**Right commentary.** Title **CAPE v2- Dynamic Analysis of Malware**. [Repo](https://github.com/kevoreilly/CAPEv2); [online example](https://capesandbox.com/analysis/) + [install docs](https://capev2.readthedocs.io/en/latest/installation/index.html); [capemon](https://github.com/kevoreilly/capemon); output analysed in [capa web](https://cloud.google.com/blog/topics/threat-intelligence/dynamic-capa-executable-behavior-cape-sandbox).

**How they work together.** Left is the sandbox UI. Right is “this is the dynamic half of slide 22.”

**Build sequence.** None.

**URLs.** Five CAPE links.

**Speaker notes.** None.

**Flags.** —

---

## Slide 24 — Ghidra (RE)

**Claim.** Ghidra is the NSA RE tool; isolate it, and it can feed capa / MBC.

**Left schematic.** One Ghidra screenshot.

**Right commentary.** Title **GHIDRA- Reverse Engineering of Malware**. [Ghidra](https://github.com/NationalSecurityAgency/ghidra) has the major RE features despite a clunky Eclipse UI; integrates with capa to produce MBC OBMs; treat it as an NSA gateway — isolate in a sandbox that hosts VirtualBox. [Advisories](https://github.com/NationalSecurityAgency/ghidra/security/advisories).

**How they work together.** Screenshot is the RE view. Text is the isolation warning plus the MBC export path.

**Build sequence.** None.

**URLs.** Ghidra repo + advisories.

**Speaker notes.** None.

**Flags.** Isolation guidance is operational, not a standard.

---

## Slide 25 — section: launch platform

**Claim.** Section break: OS-Triage launch platform — “the world’s best Swiss Army knife for cybersecurity pros.”

**Left schematic.** Empty.

**Right commentary.** Title + tagline.

**How they work together.** Divider / closer setup.

**Build sequence.** None.

**URLs.** None.

**Speaker notes.** None.

**Flags.** Marketing tagline.

---

## Slide 26 — launch constellation

**Claim.** On launch, OS-Triage is the spine (DoD incident) plus the dialect stack, playbook execution, malware tool-bench, Caldera tests, D3FEND, and CSET.

**Left schematic.** Execution/defence/test column: CACAO Playbook Execution, OASIS STIX 2.1, OASIS CACAO, D3FEND, Caldera; plus the eight dialect boxes from slide 13 (ATLAS, STIX TI, IoB, Kestrel, Attack Flow, MBC, ATT&CK, DoD Incident).

**Right commentary.** Title **World Leading Capability on Launch**. Matching labels: Definition & Execution of Playbooks; Raw IoCs; Actions; Defence; Attack Tests; AI TTPs; IoCs; playbooks on dynamic patterns; hunting; attack flowchart; TTPs; malware tool-bench (static / dynamic / RE); Strategy; CISA CSET self-evaluation. Product shots for capa/CAPE/Ghidra/CSET.

**How they work together.** This is slide 13 plus the third-party apps. Left is the capability list; right is the same list as outcomes (what the analyst can *do*). Read as a map, not a sequence.

**Build sequence.** None.

**URLs.** None on this closer (logos/screenshots only).

**Speaker notes.** None.

**Flags.** Closing architecture slide; replay as one static map.
