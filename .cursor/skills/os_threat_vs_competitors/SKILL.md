---
name: os-threat-vs-competitors
description: >-
  Expert index of how the open-source OS Threat month-12 portfolio compares
  with Filigran (OpenCTI, OpenBAS, OpenERM), with OpenCTI's commercially
  licensed rivals, and with niche competitors such as Maltego and Intel 471
  Attack Surface Protection. Use when asked who lists a NIST CSF category,
  whether a feature is shared or one-sided, or how OS Threat compares with
  Filigran or another named competitor. Read this index first. Open the named
  section in references/ before stating a fact, and cite that section.
---

# OS Threat vs competitors

Answer from `references/` only. This skill compares listed scope. It does not describe how an OS Threat feature works. For the product that owns a capability, read `.cursor/skills/os_threat_profile/SKILL.md`.

OS Threat and Filigran are the two open-source portfolios in this set. Filigran is OpenCTI, OpenBAS, and OpenERM. The other products are commercially licensed. The extracts do not print a license field. Cite a price only where a section states one.

## How to answer

1. Read this file and pick the section that owns the fact.
2. Open that section in `references/` before stating the fact. Quote its marking. Do not answer from this index alone.
3. Cite every fact with the citation form below. A yes, an empty cell, a count, and a limit each need their own citation.
4. An empty cell means the page does not list the capability. It is not a score, and it is not proof the vendor cannot do the work. There is no 0–5 scale.
5. Missing sections stay missing. Flashpoint Ignite has no feature list and no NIST section. Flashpoint's vendor page has no NIST section. The Maltego company file in the seed is empty. Do not fill those blanks.
6. If the three files disagree, cite both and say which section says which. Do not collapse them into one number.
7. If a comparison is not in these files, say so. Do not import a capability from memory or from a vendor page that is not cited here.

`public_url` is not assigned. Do not invent a hyperlink. When a public GitHub URL is supplied later, put it on that file's row in the source register and append `URL: <public_url>` to citations of that file.

## Citation

```text
<document title>, <section heading>, <table or paragraph>.
```

Name the row when the fact is one cell. Example: `OS Threat vs Filigran, "NIST categories by company", ID.AM row.`

## Source register

| Document title | File | What it is for | public_url |
| --- | --- | --- | --- |
| OS Threat vs Filigran | `references/OS-Threat-vs-Filigran.md` | Filigran portfolio and the feature-by-feature table | not assigned |
| NIST CSF coverage | `references/OS-Threat-NIST-coverage.md` | Category grids: companies, direct products, OpenCTI rivals | not assigned |
| OS Threat vs all competitors | `references/OS-Threat-vs-All-Competitors.md` | Jobs against commercial rivals and niche products | not assigned |

Provenance, from the opening of each file: month-12 OS Threat portfolio against CyberExchange extracts. A yes means the product or company page lists the capability. OS Threat's yes-cells are the union of OS-Triage, OS-Scan, OS-Alert, and the platform. Filigran's yes-cells are the union of OpenCTI, OpenBAS, and OpenERM. The profile links inside those files name the OS Threat profile documents. Those profiles are not in this folder.

## Who is compared

| Role | Who | License in this skill | Open |
| --- | --- | --- | --- |
| Open-source portfolio | OS Threat Pty Ltd. Sydney, 5 staff, pre-funding | Open source | Company identity is cited from `OS Threat vs all competitors`, opening |
| Other open-source vendor | Filigran. About 290 staff, the XTM suite. OpenCTI, OpenBAS, OpenERM | Open source | `OS Threat vs Filigran`, opening and "What each portfolio is for" |
| OpenCTI's commercial rivals | GateWatcher CTI, Flashpoint Ignite, Ontic Converged SOC, Intel 471 TITAN, NetWitness Orchestrator | Commercial | `OS Threat vs all competitors`, "Threat intelligence" |
| Niche | Maltego Graph for the investigation graph. Intel 471 Attack Surface Protection for scanning | Commercial | `OS Threat vs all competitors`, "OSINT and the investigation graph" and "Attack-surface scanning" |

Company NIST columns also include Intel 471, GateWatcher, NetWitness, and Ontic. Flashpoint has no company NIST section.

What each Filigran product is for, from `OS Threat vs Filigran`, "What each portfolio is for": OpenCTI stores threat intelligence. OpenBAS runs breach-and-attack exercises and lists Caldera as an integration. OpenBAS is not an OSINT scanner. OpenERM evaluates risk from that intelligence.

## Counts that must stay intact

Cite `NIST CSF coverage`, "What this grid can and cannot settle", for the verdict, and the company table in that file for the cells.

- Filigran lists 9 categories. OS Threat lists 8. OS Threat is not broader than Filigran.
- Seven are shared: DE.AE, DE.CM, ID.RA, RS.AN, RS.CO, RS.MA, RS.MI.
- OS Threat only: ID.AM. Filigran only: ID.IM and PR.AT.
- Do not say "the same eight, plus one." That sentence is rejected in `OS Threat vs Filigran`, "NIST categories by company".
- Against any one product, OS Threat's 8 is more. OpenCTI 6, OpenBAS 7, OpenERM 1. That is `OS Threat vs Filigran`, "NIST categories by product".
- The grid does not measure dialects, iframes, the OCSF handoff, or the context graph. Those are features, not extra categories.

## Where to open a fact

| Question | Section |
| --- | --- |
| Filigran feature yes or no, and which product | `OS Threat vs Filigran`, "Features" |
| Why a shared NIST category is a different job | `OS Threat vs Filigran`, "How the shared categories differ" |
| Company category grid, including PR.IR and PR.PS | `NIST CSF coverage`, "Company portfolios" |
| One product's category list | `NIST CSF coverage`, "Direct products" |
| OpenCTI rival category counts | `NIST CSF coverage`, "OpenCTI rivals" |
| OSINT, scanning, threat intelligence, alerts, playbooks, malware, posture | `OS Threat vs all competitors`, "Features by job" |
| Which company lists more categories than OS Threat | `OS Threat vs all competitors`, "What the spreads support" |

## Filigran features

All rows are `OS Threat vs Filigran`, "Features". Open that table before answering. A shared category often hides a different feature.

| Feature | OS Threat | Filigran | Limit in the row |
| --- | --- | --- | --- |
| STIX threat-intelligence store | yes, OS-Triage knowledge graph | yes, OpenCTI knowledge hypergraph | Both listed |
| STIX sighting, report to ASD, GCHQ, or CISA | yes, OS-Triage | yes | OpenCTI only does threat-intel sightings |
| STIX incident, report to ASD, GCHQ, or CISA | yes, OS-Triage | no | OpenCTI has a custom incident model, which is not reported |
| STIX dialects | 8, OS-Triage | 2 | OpenCTI describes standard STIX and ATT&CK |
| Third-party iframes | 5 | 1, Attack Navigator | The same cell names four: Attack Navigator, ATLAS Navigator, Malware MBC Navigator, Attack Flow Builder. Later prose in this file and in `NIST CSF coverage`, "What this grid can and cannot settle", says four iframes and names those four. Keep both wordings. Do not add a fifth name |
| Evidence model for analysis of competing hypotheses | yes, OS-Triage | no | They can read it, but not produce it |
| OCSF summary alerts from a SIEM | yes, OS-Alert | no | OpenCTI has a custom alert model, which is not reported |
| Hunt language across 35 SIEMs | yes | no | Kestrel in Jupyter, STIX-Shifter on the platform. OpenCTI has no hunt model |
| SOAR automated playbooks | yes, platform | empty, not no | OpenCTI lists automation and case management, not CACAO |
| Malware analysis read out as ATT&CK and MBC | yes | no | OS Threat cell names capa, CAPE v2, Ghidra, and VirusTotal. Filigran uses VirusTotal and ATT&CK objects |
| OSINT collection into one context graph | yes, OS-Scan | no | The cell spells it "Open CTI" |
| Attack-surface scanning, without software-update protection | yes, OS-Scan | no | Only through an OpenBAS exercise |
| Adversary emulation | yes, Caldera called by OS-Scan | yes, OpenBAS | OpenBAS lists Caldera as an integration |
| Exercise feedback, team skill building, post-exercise improvement | no | yes, OpenBAS | OS Threat cell says this is a future opportunity. This is the text behind PR.AT and ID.IM |
| Named risk product driven by threat intelligence | yes | yes, OpenERM | OS Threat: scan results, Caldera tests, and a CSET posture report, under ID.RA. OpenERM: two features, only ID.RA, described as scheduled for early 2025 |
| NIST posture for critical industries | yes, CISA CSET on the platform | no | The source sentence says OpenCTI does not support critical-enterprise reporting |
| Defence graph for one incident (D3FEND CAD) | yes | no | This row places it on the platform, used against an OS-Triage incident. OpenCTI can connect to MITRE D3FEND, not use its tools directly. For which OS Threat screen owns the CAD iframe, follow the profile skill |

Reading the feature counts, from `OS Threat vs Filigran`, "Reading the counts": the category count favors Filigran by one name, ID.IM, with PR.AT exchanged against ID.AM. On the features in that table, OS Threat lists the incident dialects, the iframes, OCSF alerts, CACAO, the malware bench, OSINT collection, attack-surface scanning, and CSET. Filigran lists the threat-intelligence store, OpenBAS exercises and the training loop, and OpenERM. Simulation exists on both sides. OSINT collection does not appear on the Filigran side.

## Why shared categories differ

Cite `OS Threat vs Filigran`, "How the shared categories differ".

- **Incident reporting.** RS.AN, RS.CO, and RS.MA are on both OpenCTI and OS-Triage. OpenCTI's extract is a threat-intelligence graph, case handling, and sharing of intelligence. OS-Triage's record is the incident and the sighting, prepared for a national authority. The category names match. The object being shared does not.
- **Alerts, playbooks, and malware.** Listed for OS Threat and not for Filigran. They do not add a NIST category, because Filigran already lists DE.AE, RS.MA, and RS.MI for other work.
- **OSINT.** OpenBAS is the Caldera-class product, not this row. OS-Scan is the OSINT and scanning row. ID.AM is the one category that records the asset-discovery half. The CLI catalogue, the OSINT APIs, and the context graph sit inside DE.AE, DE.CM, and ID.RA, which Filigran lists for other work.
- **Risk.** OpenERM does not add a category beyond ID.RA. Its extract does not say it is built on NIST control documents. The control-questionnaire report in this set is CSET, also under ID.RA. OpenBAS's extra categories are the training loop.

Product category homes, from `OS Threat vs Filigran`, "NIST categories by product": OS-Triage DE.AE, RS.AN, RS.CO, RS.MA. OS-Scan ID.AM, DE.CM, ID.RA, DE.AE. OS-Alert DE.AE only. Platform DE.AE, DE.CM, ID.RA, RS.MA, RS.MI. OS-Alert's mitigation cell is empty on purpose. Starting a playbook is a handoff. RS.MI stays on the platform, where SOARCA runs it. OpenERM lists only ID.RA. ID.IM is on OpenCTI and OpenBAS. PR.AT is on OpenBAS only.

## Commercial companies

Cite `NIST CSF coverage`, "Company portfolios", for every company cell. Listed counts: OS Threat 8, Filigran 9, Intel 471 4, GateWatcher 7, NetWitness 7, Ontic 3.

From `OS Threat vs all competitors`, "Company NIST spread":

- Intel 471 names products beside its four categories. Attack Surface Protection carries DE.CM, ID.AM, and ID.RA. TITAN carries DE.AE and ID.RA. Other Intel 471 products (credential, malware, vulnerability, and geopolitical intelligence) fill the same four and do not add a fifth. Those other products are not in the compared product set.
- GateWatcher and NetWitness list PR.IR at company level. NetWitness also lists PR.PS. Neither product page names which product those categories belong to. Do not treat them as features of GateWatcher CTI or NetWitness Orchestrator.
- Filigran alone lists ID.IM and PR.AT, from OpenBAS.
- OS Threat shares ID.AM with Intel 471, GateWatcher, and NetWitness. Filigran does not list ID.AM.
- OS Threat and Filigran both list RS.CO. None of the other companies do.

PR.IR and PR.PS are not listed for OS Threat. Cite the company table.

## OpenCTI's commercial rivals

Category counts from `NIST CSF coverage`, "OpenCTI rivals". Job detail from `OS Threat vs all competitors`, "Threat intelligence". OpenCTI's page lists these as similar.

| Product | Listed categories | What the extract describes |
| --- | --- | --- |
| OpenCTI | 6: DE.AE, ID.IM, ID.RA, RS.AN, RS.CO, RS.MA | Threat-intelligence store. Repeated so the rival table can be read alone |
| GateWatcher CTI | 2: DE.AE, ID.RA | Closest analogue. STIX feed, IOC library, detection-rule generation for its NDR product AIONIQ, and "use of the OpenCTI standard". Company page lists 7 without naming which product supplies the other five |
| Flashpoint Ignite | 0 | Universal search, alerting, dashboards, and modules for cyber, vulnerability, physical, and national-security intelligence. Priced tiers about $80,000 to $100,000 a year for the intelligence modules. No NIST section, so the grid cannot score it |
| Ontic Converged SOC | 3: DE.AE, DE.CM, ID.RA | Broader than cyber threat intelligence: OSINT, weather, public events, geo risk, maps, and SOPs |
| Intel 471 TITAN | 2: DE.AE, ID.RA | Analyst workspace: curated reports, watchers, pivots, and Intel 471's CU-GIR framework |
| NetWitness Orchestrator | 3: DE.AE, RS.MA, RS.MI | SOAR and incident workflow: phishing triage, hunting, enrichment, and repeatable incident steps. The only non-Filigran product here that lists RS.MA and RS.MI. It does not list RS.CO or RS.AN |

Threat-intelligence feature rows in that same section: curated reporting, STIX graph or feed, indicator or IOC operations, a native incident and sighting for a national authority, and Attack Flow Builder plus the other three iframes. Only OS-Triage plus the platform is marked yes for the native national-authority incident and for those iframes. GateWatcher is yes for a STIX feed and a stated library of millions of indicators. TITAN is structured data, not described as STIX. NetWitness has an incident workflow, not described as STIX.

## Niche competitors

**Maltego**, from `OS Threat vs all competitors`, "OSINT and the investigation graph". Categories DE.AE and ID.RA, count 2, from `NIST CSF coverage`, "Direct products". The OSINT graph competitor: entities, transforms, surface/deep/dark web, a data marketplace, and two named integrations, PassiveTotal and Farsight DNSDB. It does not describe a catalogue of open-source CLI tools. It does not list asset management or continuous monitoring. OS-Scan adds CLI coverage and a shared ontology. Cite "What the spreads support" for that sentence.

**Intel 471 Attack Surface Protection**, from `OS Threat vs all competitors`, "Attack-surface scanning". Categories ID.AM, DE.CM, ID.RA. The overlap with OS-Scan is those same three.

| Scanning feature | OS Threat | Filigran | Intel 471 ASP |
| --- | --- | --- | --- |
| Discover internal assets | yes | no | no |
| Discover internet-facing assets | yes | yes | yes |
| Continuous discovery | yes, scan sequences | no | yes |
| Automated pen-testing | yes | yes | no |
| Prioritize exposures with threat intelligence | yes, context graph | no | yes |
| Software-update or MDM protection | no | no | yes |

OS-Scan runs arbitrary CLI apps and OSINT APIs, including their options, and writes every result into one ontology. Attack Surface Protection describes Intel 471's own discovery, CTI, and a fixed enrichment set: SHODAN, Have I Been Pwned, VirusTotal, and "over 200 OSINT sources", plus Intel 471 malware and vulnerability intelligence. That is scan enrichment, not a general CLI workbench. It does not list the CLI catalogue, the incident, or the playbook and malware-analysis bench. The OS Threat brief states that software-update protection is currently out of scope. Filigran lists none of this scanning job, which is why ID.AM is empty on the Filigran row.

## Alerts, playbooks, malware, posture, simulation

Cite `OS Threat vs all competitors`, "Alerts, playbooks, malware, posture, and simulation".

| Feature | OS Threat | Filigran | Other pages |
| --- | --- | --- | --- |
| OCSF summary alerts that start an incident, a hunt, or a playbook | yes, OS-Alert | empty | empty |
| CACAO design and execution | yes, Roaster and SOARCA | OpenCTI lists automation and case management, not CACAO | NetWitness Orchestrator describes orchestration and incident workflow, not CACAO |
| capa, CAPE v2, and Ghidra as one bench, with MBC output | yes | empty | ASP and TITAN describe malware intelligence and IOC feeds, not a reverse-engineering bench |
| CSET-style NIST posture report | yes | empty | empty |
| D3FEND attack-defence graph on an incident | yes | empty | empty |
| Adversary emulation | yes, Caldera called from OS-Scan | yes, OpenBAS, which lists Caldera | empty |
| Exercise feedback and the training loop behind PR.AT and ID.IM | empty | yes, OpenBAS | empty |
| Named risk product | scan findings, Caldera tests, and a CSET report, under ID.RA | yes, OpenERM, only ID.RA | empty |

## What the set supports

Cite `OS Threat vs all competitors`, "What the spreads support".

Filigran is the only portfolio in this set with more listed categories than OS Threat. Every individual product page lists fewer. OpenBAS is the widest single Filigran product, at 7.

- Filigran has the threat-intelligence store, OpenBAS exercises and the training loop, and OpenERM. It does not list OSINT collection, attack-surface scanning, OCSF alerts, CACAO, the malware bench, or the incident iframes.
- Maltego is the graph-and-transform OSINT tool.
- Attack Surface Protection matches OS-Scan's three scanning categories and adds malware and vulnerability intelligence.
- GateWatcher CTI, TITAN, and Flashpoint Ignite compete with the threat-intelligence store, not with OS-Triage's incident or with OS-Scan's scanner.
- Converged SOC is a broader operational picture. Its three categories stay inside detect and identify.
- NetWitness Orchestrator is the response-workflow rival, without the STIX incident dialects or OSINT scanning.
- RS.CO, reporting outward, is listed for OS Threat and for Filigran through OpenCTI. It is not listed for any other company or product in this set. The OS-Triage claim under that shared category is the native incident and sighting for ASD, GCHQ, and CISA.

## Do not claim

- That OS Threat lists more NIST categories than Filigran.
- That a shared category means the same feature.
- That an empty cell is a measured absence, or that a missing Flashpoint NIST section is a score of zero capability.
- That PR.IR or PR.PS belong to GateWatcher CTI or NetWitness Orchestrator.
- That OpenBAS is an OSINT scanner, or that OS-Scan includes software-update or MDM protection.
- A 0–5 score, a customer, a certification, or a price these sections do not print.
