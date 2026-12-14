---
name: os-threat-profile
description: >-
  Expert briefing on OS Threat Pty Ltd from the month-12 product profiles:
  the company as the union of OS-Triage, OS-Scan, OS-Alert, and the Electron
  platform with its open-source third-party apps. Use when asked what OS
  Threat is, which product owns a capability, how the native apps and
  third-party services connect, or which NIST CSF categories are listed.
  Read this index first. Open a file in references/ only for the product
  that owns the claim.
---

# OS Threat profile

Answer from `references/` only. The company is the union of three native applications and the platform. The platform hosts the native apps and the open-source third-party apps. A capability belongs to exactly one of those homes.

This is the month-12 launch, grounded in the current prototype. It is not a drawing of today's prototype, and it is not a claim about features that are only hoped for.

## How to answer

1. Read this file. Pick the home from the index.
2. Open that one file in `references/` before stating a mechanism, a standard, or a handoff.
3. State the home in the answer. Do not describe a platform service as if OS-Triage, OS-Scan, or OS-Alert performed it.
4. If the references do not say it, say it is not in the profiles. Do not invent an integration, a certification, a customer, a price, or a NIST category.
5. Where a profile records two figures, keep both. Do not collapse them into one number.

Cite the profile file. There is no public URL in this skill.

| Home | File |
| --- | --- |
| Company rollup | `references/OS-Threat-Pty-Ltd.md` |
| Native incident and sighting | `references/OS-Triage.md` |
| Native scanning and OSINT | `references/OS-Scan.md` |
| Native OCSF summary alerts | `references/OS-Alert.md` |
| Electron shell and third-party apps | `references/OS-Threat-platform.md` |

## Company

OS Threat Pty Ltd, Sydney. Five staff. Pre-funding. No funding total, revenue, or customer list is in the profiles.

Open source, no cost. Agent native and knowledge graph driven. Installs on Mac, Linux, and Windows. Data sits in an encrypted cloud on AWS or GCP, or in an encrypted local cluster. Encrypted storage is described as low-cost cloud or cluster.

The company line is 3 native apps, 9 third-party apps, and 5 third-party iframes in one platform. The platform profile also says the shell runs more than 30 third-party services and apps. Both counts are recorded. The named third-party functions are the nine rows below. The five iframes belong to OS-Triage, not to the platform catalogue.

OS Threat can query and ingest SIEM data from any of the 190 vendors who support OCSF: https://github.com/ocsf/.github/blob/main/profile/Contributors.md

The three native apps are built in the CMS and Flow APIs, persist in TypeDB, and appear as tabs. The platform carries data between them by API.

## Union of capabilities

| Part | What it is | NIST CSF categories |
| --- | --- | --- |
| OS-Triage | Native STIX incident and sighting. Report to ASD, GCHQ, or CISA. Share with the intel community | DE.AE, RS.AN, RS.CO, RS.MA |
| OS-Scan | DSL sequences of CLI apps, OSINT APIs, and Caldera, written into one context graph | ID.AM, DE.CM, ID.RA, DE.AE |
| OS-Alert | OCSF summary alerts queried from a SIEM. A summary starts the next job | DE.AE |
| Platform | Electron service manager. Native apps and open-source third-party apps in one installable runtime | DE.AE, DE.CM, ID.RA, RS.MA, RS.MI |

Company union, eight categories: DE.AE, DE.CM, ID.AM, ID.RA, RS.AN, RS.CO, RS.MA, RS.MI.

Not claimed: ID.IM, PR.AT, and software-update or mobile-device management. PR.IR and PR.PS appear on some competitor pages and are not listed here. ID.AM is OS-Scan only. RS.MI is the platform only, and it is empty on OS-Alert on purpose.

## Where a claim lives

| If the question is about | Open |
| --- | --- |
| The incident, a sighting, STIX dialects, the five iframes, TAXII to ASD, CISA, or GCHQ, TAXII/MISP intel sharing | `references/OS-Triage.md` |
| The DSL, CLI tools, OSINT APIs, the context graph, attack-surface scanning, calling Caldera | `references/OS-Scan.md` |
| OCSF summaries, querying a SIEM, starting an incident, hunt, playbook, or scan | `references/OS-Alert.md` |
| The Electron shell, sandboxes, Kestrel, CACAO, Caldera as a service, CSET, the malware bench, D3FEND knowledge base | `references/OS-Threat-platform.md` |
| Staff, licensing, install targets, the eight-category union, which product owns a feature | `references/OS-Threat-Pty-Ltd.md` |

## OS-Triage

Agent-native, knowledge graph driven CMS composer. One sighting or one STIX 2.1 incident holds threat intelligence plus the higher dialects. The sighting box says eight dialects, about 140 concepts. The columns name ten frameworks. Keep both figures.

Frameworks named on the incident: OASIS STIX 2.1, MITRE ATT&CK (Enterprise, Mobile, ICS), MITRE ATLAS, MITRE D3FEND, MITRE Malware MBC, OASIS OCA Kestrel observables, OASIS OCA Indicators of Behaviour, MITRE CTID Attack Flow, the US DoD STIX incident extension, and the OS Threat STIX evidence extension.

A STIX incident includes events, impacts, tasks, and evidence. Evidence supports analysis of competing hypotheses. Persistence is TypeDB.

Five iframes are embedded in this UI. The user copies objects into the record:

| Iframe | What is copied |
| --- | --- |
| Attack Navigator | ATT&CK tactics and techniques |
| ATLAS Navigator | AI tactics, techniques, and mitigations |
| Malware MBC Navigator | Malware objectives, behaviours, and methods. OS Threat's fork of Attack Navigator |
| Attack Flow Builder | Adversary actions, conditions, operators, and assets |
| D3FEND CAD | The attack-defence graph |

Only the D3FEND CAD graph is in this UI. The D3FEND navigator and knowledge base are a platform tab.

TAXII sends the record to ASD, CISA, and GCHQ. TAXII/MISP shares it with the intel community. An OCSF summary from OS-Alert can open the incident. Kestrel observables can be copied onto it. An indicator of behaviour can drive a CACAO playbook that SOARCA runs.

OS-Triage does not collect OSINT, scan an attack surface, query the SIEM, run malware, or emulate an adversary.

## OS-Scan

A semantic upgrade of SpiderFoot. SpiderFoot is the ancestor, not a competitor product. Agent-driven, using OS Threat's changes to the memory architecture of current LLM hacking tools: https://www.artex.sh/how-it-works#architecture

A DSL defines a sequence. Steps are CLI apps with their options, OSINT APIs, and Caldera tests. Outputs become later inputs. Semantic subgraphs collect in a temporary context and rules add them into one context graph on a shared ontology. The catalogue grows by adding another open-source CLI. The context graph is not the STIX incident. It can inform an incident through the platform API.

Caldera the service belongs to the platform. This profile owns the scan step that calls Caldera's API.

Attack-surface coverage is scanning and exposure reporting only. No software-update protection and no mobile-device management. OS-Scan does not store the incident, query OCSF alerts, or execute CACAO playbooks.

## OS-Alert

Agent-native, knowledge graph-driven. It queries a SIEM for critical alerts and keeps the OCSF summary. The SIEM keeps the event detail. It is not a SIEM.

From a summary it can start, and only start:

| Handoff | Where the work then runs |
| --- | --- |
| OS-Triage incident | OS-Triage |
| Kestrel hunt | Platform Kestrel |
| CACAO playbook | Starting is the handoff. SOARCA runs it |
| Existing OS Scan workflow | OS-Scan |

RS.MI is empty here on purpose. Mitigation stays on the platform.

## Platform and open-source third-party apps

The platform profile calls it a 3-level, low-code integration platform and the world's best open-source cybersecurity integration platform. Less of the product is written from scratch.

| Layer | Contents |
| --- | --- |
| Electron shell | Mac, Linux, or Windows. A tab per service that has a UI. Headless services keep a port and no tab |
| Content management system | Bootstrap, charts, maps, forms, custom iframes, event handling |
| Low-code API flows | Flow-block palette, plus custom scripts in Java, Python, Go, or JS |
| Service sandbox manager | Run a GitHub repo in a dedicated sandbox, with defined APIs |

Native apps are built in the CMS and Flow APIs and persist in TypeDB. Services call each other through localhost APIs.

Named third-party functions. Each has one home on the platform:

| Function | Application | What it does here |
| --- | --- | --- |
| Hunt across SIEMs | OCA Kestrel and STIX-Shifter | One hunt language. The source deck says 35 systems, including OCSF and OpenTelemetry. Hunts run in Jupyter. Observables can be copied to an OS-Triage incident |
| Design playbooks | CACAO Roaster | Design, edit, sign, and verify OASIS CACAO playbooks |
| Run playbooks | CACAO SOARCA | Execute CACAO through an API, including OpenC2. Server, no UI of its own. Paired with Roaster |
| Adversary emulation | MITRE Caldera | ATT&CK tests, plugins, and agents. Platform service. OS-Scan calls its API |
| Security posture | CISA CSET | NIST posture questionnaire for IT and ICS. Scored ID.RA. Produces the posture report from its own standards |
| Defence knowledge | MITRE D3FEND | Knowledge base and navigator, own tab. Not the CAD graph |
| Static malware analysis | capa | Static analysis to ATT&CK and MBC. Can display CAPE JSON and take Ghidra output |
| Dynamic malware analysis | CAPE v2 | Sandbox execution, behaviour, and artefacts. Reviewed in capa |
| Reverse engineering | NSA Ghidra | Reverse-engineering suite inside a sandbox that hosts VirtualBox. The deck says it has published advisories and must run isolated. Output can feed capa and MBC |

The slide groups Kestrel, STIX-Shifter, Jupyter, CACAO Roaster, CACAO SOARCA with OpenC2, and Caldera as runtimes. It groups CSET, the D3FEND knowledge base, capa, CAPE v2, and Ghidra as the analysis bench.

The platform does not, by hosting these tools, do software-update protection or mobile-device management. The five OS-Triage iframes are not separate platform products.

## Handoffs

- OS-Alert starts an incident, a Kestrel hunt, a CACAO playbook, or an existing OS Scan workflow.
- OS-Scan calls Caldera. The context graph can inform an incident by API. It does not replace the incident.
- OS-Triage holds Kestrel observables and can drive a SOARCA playbook from an indicator of behaviour.
- capa reads CAPE output and Ghidra output into one malware review.

## Do not claim

- ID.IM, PR.AT, PR.IR, PR.PS, software-update protection, or mobile-device management.
- That OS-Alert is a SIEM, or that it keeps raw events.
- That OS-Scan updates software or manages mobile devices.
- That the D3FEND navigator is inside the OS-Triage incident UI.
- That Caldera's testing categories belong to OS-Scan. The service is the platform. The scan step is OS-Scan.
- A second copy of any feature. The company table assigns one home.
- Funding, revenue, customers, or a certification the profiles do not state.
