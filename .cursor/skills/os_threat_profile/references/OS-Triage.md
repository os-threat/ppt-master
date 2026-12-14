# OS-Triage

Month-12 launch profile for the native STIX incident application. This describes the product to be launched after twelve months of funding, grounded in the current prototype. It is the comparison source for OS-Triage. It does not restate the third-party services that live in [OS-Threat-platform.md](OS-Threat-platform.md).

- **Vendor:** OS Threat Pty Ltd
- **Kind:** Native application, built in the OS Threat CMS and low-code Flow APIs
- **Horizon:** Month-12 launch
- **Buyer:** Teams who must send incidents and sightings to ASD, GCHQ, or CISA
- **Sources:** `sources/.seed/Why OS-Threat Incident Management is Next Level v9.pptx`; this brief

## What it is

OS-Triage is the world's richest STIX incident management, and the reporting of sightings and incidents. It is agent-native and knowledge graph driven. A STIX incident includes events, impacts, tasks, and evidence.

Users file a sighting or an incident, then send it to a national authority, and/or share it with the intel community. The record is one sighting or incident. The slide labels that record as eight dialects, about 140 concepts. TAXII carries it to ASD, CISA, and GCHQ. TAXII / MISP carries it into intel sharing. The product line under the categories is: report the incident to ASD, GCHQ, or CISA.

An analyst composes one STIX 2.1 incident, or a sighting, and that record can carry threat intelligence together with the higher dialects below. Threat intelligence is in the product. The part that distinguishes it from a threat-intelligence platform is the native incident and sighting, and the range of dialects held on that one object.

The launch claim, to be tested in the market comparison, is that this incident can be sent to a national authority and shared with the intel community. OpenCTI, on the source deck's account, carries standard STIX and MITRE ATT&CK, and an incident itself is not part of that shareable set.

The composer is a CMS screen: breadcrumb `OS-Triage → An Incident → Composer`, with the incident's own views for attack flow, behaviours, sightings, tasks, impacts, events, the user, and the company. Persistence for the native apps is TypeDB. Data moves to other apps through the platform APIs.

## Dialects on the incident

The sighting box is labeled eight dialects, about 140 concepts. The columns above that box name ten frameworks and extensions. The object types belong to OS-Triage. Where a dialect also has a runtime or a navigator, that runtime is named in the other profile and is not described again here.

| Named on the OS-Triage slide | What the incident holds |
| --- | --- |
| OASIS STIX 2.1 | SCOs, SDOs, relationship objects, and markings. The base set used for indicators of compromise |
| MITRE ATT&CK | Enterprise, Mobile, and ICS tactics, techniques, and procedures |
| MITRE ATLAS | AI tactics, techniques, and mitigations |
| MITRE D3FEND | Defensive techniques. Only the D3FEND CAD attack-defence graph is integrated in the OS-Triage UI. The D3FEND navigator and knowledge base are a platform service under their own tab |
| MITRE Malware MBC | Malware objectives, behaviours, and methods. The deck title spells this MCB; the catalogue is MBC |
| OASIS OCA Kestrel observables | The cyber-observable types a hunt can return. Hunts run in Jupyter notebooks, and the observables are copied to the incident. The hunt runtime is the platform's Kestrel service |
| OASIS OCA Indicators of Behaviour | Dynamic patterns between an indicator and a TTP, able to drive a CACAO playbook |
| MITRE CTID Attack Flow | The sequence of actions, conditions, operators, and assets |
| US DoD STIX incident extension | Incident, event, task, impact, and sequence, plus sighting context |
| OS Threat STIX evidence extension | Evidence for analysis of competing hypotheses, with behaviours and attack-flow attached to the incident |

## Iframes

Five third-party iframes are embedded in the UI. Users copy framework objects from those iframes into their record. Users select key framework data from the iframes and copy it to the incident.

| Iframe | Framework | What the user copies in |
| --- | --- | --- |
| Attack Navigator | MITRE ATT&CK | Tactics, techniques, and related ATT&CK objects |
| ATLAS Navigator | MITRE ATLAS | AI tactics, techniques, and mitigations |
| Malware MBC Navigator | Malware Behavior Catalog | Objectives, behaviours, and methods. This navigator is OS Threat's own fork of Attack Navigator, modified to suit MBC objects |
| Attack Flow Builder | CTID Attack Flow | The sequence of adversary actions, conditions, operators, and assets |
| D3FEND CAD | MITRE D3FEND | The attack-defence graph for the engagement |

These five iframes are part of this application. Only the D3FEND CAD attack-defence graph is integrated in the UI. The D3FEND navigator and knowledge base are a platform service under their own tab, specified in the platform profile.

## Features

| Feature | What the product does |
| --- | --- |
| Native STIX incident | Compose and keep an incident as STIX. A STIX incident includes events, impacts, tasks, and evidence, including the US DoD incident extension and the OS Threat evidence extension |
| Sightings | Record a sighting. Users copy framework objects from the five iframes into that record |
| Dialects on one record | Hold the frameworks in the table above on the same incident. The sighting box is labeled eight dialects, about 140 concepts |
| Attack Flow Builder | Author an attack flow in its iframe and keep that flow on the incident |
| D3FEND CAD | Copy the attack-defence graph into the record. The navigator and knowledge base stay on the platform |
| Malware MBC Navigator | OS Threat's fork of Attack Navigator, modified to suit MBC objects |
| Evidence model | Record evidence for analysis of competing hypotheses |
| National reporting | Send the incident to ASD, CISA, and GCHQ over TAXII. The category line reads: report the incident to ASD, GCHQ, or CISA |
| Intel sharing | Share the same record with the intel community over TAXII / MISP |
| Accept a start from OS-Alert | Open an incident that OS-Alert started from an OCSF summary alert |
| Hold hunt results | Kestrel hunts run in Jupyter notebooks. The observables are copied to the incident |

## Integrations

| Other part of OS Threat | Direction |
| --- | --- |
| OS-Alert | An OCSF summary alert can start an incident here |
| Platform Kestrel | A hunt's observables can be held on the incident |
| Platform CACAO | An indicator-of-behavior on the incident can drive a playbook that SOARCA runs |
| Platform D3FEND | The CAD attack-defence graph is an iframe in this UI. The D3FEND navigator and knowledge base remain a platform tab |
| Intel sharing | TAXII / MISP sends the record to the intel community |
| National authorities | TAXII sends the record to ASD, CISA, and GCHQ |
| Five iframes | Attack Navigator, ATLAS Navigator, Malware MBC Navigator, Attack Flow Builder, and D3FEND CAD |

## NIST CSF categories (4)

Listed in the same way as the competitor product pages. A category is listed where this application does the work. Hunts, playbooks, and the CAD graph keep their categories on the platform profile.

- DE.AE — Adverse Event Analysis
- RS.AN — Incident Analysis
- RS.CO — Incident Response Reporting and Communication
- RS.MA — Incident Management

## Absence

OS-Triage does not collect OSINT, scan an attack surface, query the SIEM, run malware, or emulate an adversary. Those are OS-Scan, OS-Alert, and the platform services.

Comparisons that use this profile: [OS Threat vs Filigran](OS-Threat-vs-Filigran.md), [OS Threat vs all competitors](OS-Threat-vs-All-Competitors.md).
