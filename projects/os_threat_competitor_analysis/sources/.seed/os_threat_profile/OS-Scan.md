# OS-Scan

Month-12 launch profile for the native scanning and OSINT application. This describes the product to be launched after twelve months of funding, grounded in the current combined scanning, OSINT, and Caldera prototype. It is the comparison source for OS-Scan.

- **Vendor:** OS Threat Pty Ltd
- **Kind:** Native application, built in the OS Threat CMS and low-code Flow APIs
- **Horizon:** Month-12 launch
- **Lineage:** A semantic upgrade of SpiderFoot. SpiderFoot is the ancestor, not a product in the competitor set
- **Sources:** this brief; launch inventory in the OS Threat planning notes

## What it is

Derive a single semantic graph from a sequence of scans by CLI apps, OSINT APIs, and MITRE Caldera. Semantically integrate the output from scans of any CLI app, any OSINT API, or a Caldera test, based on a shared ontology.

The three inputs on the slide are CLI apps with their options, OSINT APIs called in the DSL, and Caldera tests via the platform API. Those inputs meet in one context graph on the shared ontology.

Workflows of scans, defined by a DSL, enable chaining and transformation of outputs into inputs. A workflow also defines which operations to collect semantic subgraphs from, to create the final context. Subgraphs are collected in a temporary context, and added together into the final context by rules.

The process is agent-driven, based on OS Threat's improvements to the [memory architecture of current LLM hacking tools](https://www.artex.sh/how-it-works#architecture).

Each tool's output is converted into that ontology and added to the same context graph, so successive tools accumulate one investigation rather than a folder of unrelated reports. The catalogue aims to cover open-source CLI apps with their options, and adding another CLI app is how the catalogue grows.

Caldera itself runs as a service on the OS Threat platform. OS-Scan calls Caldera's API because that service is in the common platform. This profile owns the scan workflow that includes a Caldera test. The platform profile owns the Caldera service.

The context graph is the output of a scan. It is not the STIX incident. An incident stays in OS-Triage. The two meet by API.

## Features

| Feature | What the product does |
| --- | --- |
| DSL scan sequences | Workflows of scans, defined by a DSL, chain and transform outputs into inputs. They run any CLI app, any OSINT API, and Caldera tests |
| CLI catalogue | CLI apps run with their options. Further CLIs are added without a new product |
| OSINT APIs | OSINT APIs are called in the DSL, as steps in the same workflow |
| Attack-surface scanning | Scan the attack surface and report exposures. Scanning only. No software-update protection |
| Caldera tests from the scan | Caldera tests run via the platform API, as a step in the workflow |
| Semantic subgraphs | The workflow defines which operations to collect semantic subgraphs from. Subgraphs collect in a temporary context and are added into the final context by rules |
| Context graph | One context graph on a shared ontology. It is the single semantic graph for the sequence |
| Agent-driven collection | The process is agent-driven, using OS Threat's improvements to the memory architecture of current LLM hacking tools |
| Atoms of knowledge | Pull entities and relationships in the manner of a Maltego investigation, into the context graph rather than a transform canvas |

## Integrations

| Other part of OS Threat | Direction |
| --- | --- |
| Platform Caldera | OS-Scan calls the Caldera API to run an adversary-emulation test inside a scan sequence |
| Platform service manager | CLI tools and OSINT API connectors run as services behind the workflow |
| OS-Triage | A scan's context graph is a separate output. It can inform an incident through the platform API. It does not replace the incident |

## NIST CSF categories (4)

Listed in the same way as the competitor product pages. Caldera's own testing categories sit on the platform profile, so a Caldera step inside a scan is not listed a second time here.

- ID.AM — Asset Management. This is asset discovery. Filigran does not list ID.AM
- DE.CM — Continuous Monitoring
- ID.RA — Risk Assessment
- DE.AE — Adverse Event Analysis

## Absence

OS-Scan does not update software versions and does not include mobile-device management. The Intel 471 Attack Surface Protection comparison is scanning only. There is no software-update protection.

OS-Scan does not store the STIX incident, query OCSF alerts, or execute CACAO playbooks.

Comparisons that use this profile: [OS Threat vs Filigran](OS-Threat-vs-Filigran.md), [OS Threat vs all competitors](OS-Threat-vs-All-Competitors.md).
