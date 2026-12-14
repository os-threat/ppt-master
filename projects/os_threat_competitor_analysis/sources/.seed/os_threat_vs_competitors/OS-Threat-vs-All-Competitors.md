# OS Threat vs all competitors

Comparison of the month-12 OS Threat portfolio with every competitor in `sources/.seed/`, including Filigran. The Filigran portfolio is also written up on its own in [OS-Threat-vs-Filigran.md](OS-Threat-vs-Filigran.md). A **yes** means the page lists the capability. An empty cell means it does not. There is no 0–5 score.

OS Threat is the union of [OS-Triage](OS-Triage.md), [OS-Scan](OS-Scan.md), [OS-Alert](OS-Alert.md), and the [platform](OS-Threat-platform.md). Company identity is in [OS-Threat-Pty-Ltd.md](OS-Threat-Pty-Ltd.md): OS Threat Pty Ltd, Sydney, 5 staff, pre-funding.

Filigran in these tables is the union of OpenCTI, OpenBAS, and OpenERM. The other companies are Intel 471, GateWatcher, NetWitness, Ontic, and Flashpoint. The other products are Maltego Graph, Intel 471 Attack Surface Protection, GateWatcher CTI, Flashpoint Ignite, Ontic Converged Security Operations Console, Intel 471 TITAN, and NetWitness Orchestrator.

These extracts are CyberExchange Pro pages. Sections can be missing. Flashpoint Ignite has no feature list and no NIST section. Flashpoint's vendor page has no NIST section. The Maltego company file in `.seed` is empty. GateWatcher, NetWitness, and Ontic list company NIST categories with the product column blank, so the company row is wider than the one product page we have.

## Company NIST spread

| Category | OS Threat | Filigran | Intel 471 | GateWatcher | NetWitness | Ontic |
| --- | --- | --- | --- | --- | --- | --- |
| DE.AE Adverse Event Analysis | yes | yes | yes | yes | yes | yes |
| DE.CM Continuous Monitoring | yes | yes | yes | yes | yes | yes |
| ID.AM Asset Management | yes |  | yes | yes | yes |  |
| ID.IM Improvement |  | yes |  |  |  |  |
| ID.RA Risk Assessment | yes | yes | yes | yes |  | yes |
| PR.AT Awareness and Training |  | yes |  |  |  |  |
| PR.IR Technology Infrastructure Resilience |  |  |  | yes | yes |  |
| PR.PS Platform Security |  |  |  |  | yes |  |
| RS.AN Incident Analysis | yes | yes |  | yes |  |  |
| RS.CO Incident Response Reporting and Communication | yes | yes |  |  |  |  |
| RS.MA Incident Management | yes | yes |  | yes | yes |  |
| RS.MI Incident Mitigation | yes | yes |  |  | yes |  |
| **Listed categories** | **8** | **9** | **4** | **7** | **7** | **3** |

Intel 471 names products beside its four categories: Attack Surface Protection carries `DE.CM`, `ID.AM`, and `ID.RA`; TITAN carries `DE.AE` and `ID.RA`; other Intel 471 products (credential, malware, vulnerability, and geopolitical intelligence) fill the same four and do not add a fifth. Those other products are not in the `00_` or `01_` set.

GateWatcher and NetWitness, at company level, list `PR.IR`. NetWitness also lists `PR.PS`. Neither company's product page names which product those categories belong to, so they are not treated as features of GateWatcher CTI or NetWitness Orchestrator below.

Filigran alone lists `ID.IM` and `PR.AT`, from OpenBAS. OS Threat alone, among the companies that list asset discovery on a named product, shares `ID.AM` with Intel 471, GateWatcher, and NetWitness. Filigran does not list `ID.AM`. OS Threat and Filigran both list `RS.CO`. None of the other companies do.

## Product NIST spread

Filigran here is the same three-product union as in the company table. The other columns are single products.

| Category | OS Threat | Filigran | Maltego | Attack Surface Protection | GateWatcher CTI | Flashpoint Ignite | Converged SOC | TITAN | NetWitness Orchestrator |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DE.AE | yes | yes | yes |  | yes |  | yes | yes | yes |
| DE.CM | yes | yes |  | yes |  |  | yes |  |  |
| ID.AM | yes |  |  | yes |  |  |  |  |  |
| ID.IM |  | yes |  |  |  |  |  |  |  |
| ID.RA | yes | yes | yes | yes | yes |  | yes | yes |  |
| PR.AT |  | yes |  |  |  |  |  |  |  |
| RS.AN | yes | yes |  |  |  |  |  |  |  |
| RS.CO | yes | yes |  |  |  |  |  |  |  |
| RS.MA | yes | yes |  |  |  |  |  |  | yes |
| RS.MI | yes | yes |  |  |  |  |  |  | yes |
| **Listed categories** | **8** | **9** | **2** | **3** | **2** | **0** | **3** | **2** | **3** |

The OS Threat portfolio lists more categories than every single product in the set. It lists one fewer than Filigran's three products together. The unmatched names are `ID.AM` on the OS Threat side and `ID.IM` plus `PR.AT` on the Filigran side. The closest category overlap with a non-Filigran product is Attack Surface Protection (`ID.AM`, `DE.CM`, `ID.RA`) and, more loosely, Maltego (`DE.AE`, `ID.RA`).

## Features by job

### OSINT and the investigation graph

| Feature | OS Threat | Filigran | Maltego | Attack Surface Protection | TITAN | Flashpoint Ignite | GateWatcher CTI | Converged SOC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OSINT or dark-web collection described | yes | OpenCTI ingests intelligence feeds | yes | yes | yes | yes, in the product paragraph | yes | yes |
| Visual graph of entities | yes, context graph | yes, OpenCTI knowledge graph | yes, the main product |  |  |  |  | maps of events |
| Transforms or equivalent "pull the next fact" step | yes, DSL steps into one ontology |  | yes, Transforms |  | pivot across reports and entities |  |  |  |
| Open-source CLI apps, with their options, added without a new product | yes |  |  |  |  |  |  |  |
| One shared ontology so each tool's output joins the same graph | yes |  |  |  |  |  |  |  |

Maltego is the OSINT graph competitor. Its extract is investigation: entities, transforms, surface/deep/dark web, a data marketplace, and two named integrations (PassiveTotal and Farsight DNSDB). It does not describe a catalogue of open-source CLI tools.

Attack Surface Protection describes OSINT as enrichment of an attack-surface scan: SHODAN, Have I Been Pwned, VirusTotal, and "over 200 OSINT sources," plus Intel 471's own malware and vulnerability intelligence. That is scan enrichment, not a general CLI workbench.

TITAN, Flashpoint Ignite, GateWatcher CTI, and Ontic's console describe curated or real-time intelligence collection (forums, dark web, OSINT, geo). They are feed and analyst products. They are not the OS-Scan workflow.

Filigran's OpenCTI stores threat intelligence that has already been collected. OpenBAS is not an OSINT product. It is breach-and-attack simulation, and its page lists Caldera as an integration. OS-Scan's Caldera step is that same class of test. The CLI, API, and context-graph steps are the OSINT work none of the Filigran extracts describe.

### Attack-surface scanning

| Feature | OS Threat | Filigran | Intel 471's ASP | 
| --- | --- | --- | --- |
| Discover Internal Assets | yes | no  | no |  
| Discover internet-facing assets | yes | yes | yes |  
| Continuous discovery | yes, scan sequences | no | yes |  
| Automated Pen-Testing | yes | yes | no |  
| Prioritize exposures with threat intelligence | yes, context graph  | no | yes |  
| Software-update or MDM protection | no | no | yes |  
| NIST categories for this job | ID.AM, DE.CM, ID.RA |  | ID.AM, DE.CM, ID.RA |  

The category overlap with Intel 471's Attack Surface Protection is exact: the same three. The feature difference is the workflow. OS-Scan runs arbitrary CLI apps and OSINT APIs, including their options, and writes every result into one ontology. Attack Surface Protection describes Intel 471's own discovery, CTI, and a fixed set of enrichment APIs. Filigran lists none of this, which is why `ID.AM` is empty on the Filigran row.

The OS Threat brief states that software-update protection is currently out of scope. 

### Threat intelligence

OpenCTI is Filigran's threat-intelligence product. GateWatcher CTI, TITAN, Flashpoint Ignite, Ontic's console, and NetWitness Orchestrator are the products OpenCTI's page lists as similar.

| Feature | OS-Triage plus platform | Filigran OpenCTI | GateWatcher CTI | TITAN | Flashpoint Ignite | Converged SOC | NetWitness Orchestrator |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Curated threat intelligence and reporting | yes, as the base STIX dialect | yes | yes | yes | yes, in the product paragraph and the price table | yes, OSINT and event intelligence | yes, enrichment |
| STIX knowledge graph or STIX feed | yes | yes | yes, a STIX feed, and "use of the OpenCTI standard" | structured data, not described as STIX |  |  |  |
| Indicator library or IOC operations | yes, inside the incident dialects | yes, inside the knowledge graph | yes, a stated library of millions of indicators | yes, IOC dashboards | yes, in the CTI price tier |  |  |
| Native incident and sighting for a national authority | yes | incident categories are listed. The OS Threat deck says an incident itself is outside the STIX set OpenCTI shares |  |  |  |  | incident workflow, not described as STIX |
| Attack Flow Builder and the other three iframes | yes |  |  |  |  |  |  |

GateWatcher CTI is the closest OpenCTI analogue among the non-Filigran products: a STIX feed, IOC library, and detection-rule generation for its own NDR product, AIONIQ. It lists two categories, `DE.AE` and `ID.RA`. Its company page lists seven, without naming which product supplies the other five.

TITAN is an analyst workspace: curated reports, watchers, pivots, and Intel 471's own CU-GIR framework. Two categories.

Flashpoint Ignite's paragraph describes universal search, alerting, dashboards, and modules for cyber, vulnerability, physical, and national-security intelligence. The priced tiers run about $80,000 to $100,000 a year for the intelligence modules. No NIST categories are listed, so the grid cannot score it.

Ontic's console is broader than cyber threat intelligence: OSINT, weather, public events, geo risk, maps, and SOPs. Three categories, all on the detect/identify side.

NetWitness Orchestrator is SOAR and incident workflow: phishing triage, hunting, enrichment, and repeatable incident steps. It is the only non-Filigran product here that lists `RS.MA` and `RS.MI`. It does not list `RS.CO` or `RS.AN`. OpenCTI lists `RS.AN`, `RS.CO`, and `RS.MA`.

### Alerts, playbooks, malware, posture, and simulation

| Feature | OS Threat | Filigran | Named on the other competitor pages |
| --- | --- | --- | --- |
| OCSF summary alerts that start an incident, a hunt, or a playbook | yes, OS-Alert |  |  |
| CACAO design and execution | yes, Roaster and SOARCA | OpenCTI lists automation and case management, not CACAO | NetWitness Orchestrator describes orchestration and incident workflow, not CACAO |
| capa, CAPE v2, and Ghidra as one bench, with MBC output | yes |  | Attack Surface Protection and TITAN describe malware intelligence and IOC feeds, not a reverse-engineering bench |
| CSET-style NIST posture report | yes |  |  |
| D3FEND attack-defence graph on an incident | yes |  |  |
| Adversary emulation | yes, Caldera, called from OS-Scan | yes, OpenBAS, which lists Caldera as an integration |  |
| Exercise feedback and the training loop behind `PR.AT` and `ID.IM` |  | yes, OpenBAS |  |
| Named risk product driven by threat intelligence | scan findings, Caldera tests, and a CSET report, under `ID.RA` | yes, OpenERM, tagged only `ID.RA` |  |

## What the spreads support

Filigran lists 9 company categories and OS Threat lists 8. That is the only portfolio in this set with more listed categories than OS Threat. GateWatcher and NetWitness list 7, including `PR.IR` and, for NetWitness, `PR.PS`, on vendor pages that do not name the product. Intel 471 lists 4. Ontic lists 3. Flashpoint lists none.

Every individual product page lists fewer categories than the OS Threat portfolio. OpenBAS, the widest single Filigran product, lists 7. OpenCTI lists 6. Attack Surface Protection and NetWitness Orchestrator list 3. Maltego, GateWatcher CTI, and TITAN list 2.

The feature split follows the job:

- **Filigran** has the threat-intelligence store, OpenBAS exercises and the training loop, and OpenERM. It does not list OSINT collection, attack-surface scanning, OCSF alerts, CACAO, the malware bench, or the incident iframes. Detail is in [OS-Threat-vs-Filigran.md](OS-Threat-vs-Filigran.md).
- **Maltego** is the graph-and-transform OSINT tool. OS-Scan adds CLI coverage and a shared ontology. Maltego does not list asset management or continuous monitoring.
- **Attack Surface Protection** matches OS-Scan's three scanning categories and adds Intel 471 malware and vulnerability intelligence. It does not list the CLI catalogue, the incident, or the playbook and malware-analysis bench.
- **GateWatcher CTI, TITAN, and Flashpoint Ignite** compete with the threat-intelligence store, not with OS-Triage's incident or with OS-Scan's scanner. GateWatcher is explicit about STIX and about using the OpenCTI standard.
- **Converged SOC** is a broader operational picture (geo, events, OSINT). Its three categories stay inside detect and identify.
- **NetWitness Orchestrator** is the response-workflow rival: orchestration and incident steps, without the STIX incident dialects or OSINT scanning.

`RS.CO`, reporting outward, is listed for OS Threat and for Filigran through OpenCTI. It is not listed for any other company or product in this set. The OS-Triage claim underneath that shared category is the native incident and sighting for ASD, GCHQ, and CISA.
