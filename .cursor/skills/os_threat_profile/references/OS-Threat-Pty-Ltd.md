# OS Threat Pty Ltd

Company rollup for the month-12 launch. Identity is as briefed. The tables add together the four product profiles. Feature prose stays in those profiles.

- **Legal name:** OS Threat Pty Ltd
- **Headquarters:** Sydney, Australia
- **Staff:** 5
- **Stage:** Pre-funding
- **Native apps:** 3
- **Third-party apps:** 9
- **Third-party iframes:** 5

No funding total, revenue, or customer list is stated here. Those figures have not been supplied.

The company is 3 native apps, 9 third-party apps, and 5 third-party iframes in one platform. It is agent native and knowledge graph driven. It installs on Mac, Linux, and Windows. Data can sit in an encrypted, secure cloud on AWS or GCP, or in an encrypted, secure local cluster. The software is open source and no cost. Encrypted data storage is low-cost cloud or cluster.

OS Threat can query and ingest SIEM data from any of the [190 vendors who support OCSF](https://github.com/ocsf/.github/blob/main/profile/Contributors.md).

## Products

| Product | Kind | Profile |
| --- | --- | --- |
| OS-Triage | Native STIX incident and sighting application | [OS-Triage.md](OS-Triage.md) |
| OS-Scan | Native DSL scanning and OSINT application | [OS-Scan.md](OS-Scan.md) |
| OS-Alert | Native OCSF summary-alert application | [OS-Alert.md](OS-Alert.md) |
| OS Threat platform | Electron service manager and third-party applications | [OS-Threat-platform.md](OS-Threat-platform.md) |

The company slide names each part in one line:

| Part | Line on the company slide | NIST CSF categories |
| --- | --- | --- |
| OS-Triage | Next-level STIX incident management and national/community reporting | DE.AE, RS.AN, RS.CO, RS.MA |
| OS-Scan | Scanning workflow DSL. Sequences of CLI apps, OSINT APIs, and Caldera, outputting a single semantic ontology | ID.AM, DE.CM, ID.RA, DE.AE |
| OS-Alert | OCSF alerts, queried in from the SIEM, that start the job | DE.AE |
| Platform | Low-code, API-driven platform integrating native apps and third-party apps in one installable runtime | DE.AE, DE.CM, ID.RA, RS.MA, RS.MI |

OS-Triage, OS-Scan, and OS-Alert are built in the CMS and Flow APIs. The platform hosts them in tabs beside the third-party services and carries data between them by API.

## NIST CSF categories (8)

Union of the categories in the four profiles, in the same form as a competitor vendor page. A product is named only where that profile lists the category. The company slide calls this set the NIST CSF categories aggregated in this company. There are eight. ID.IM is not one of them. Not claimed here: ID.IM, PR.AT, and software-update protection. The side-by-side marking against competitors is in [NIST-coverage.md](NIST-coverage.md).

| NIST CSF Categories | Products |
| --- | --- |
| DE.AE — Adverse Event Analysis | OS-Triage, OS-Scan, OS-Alert, OS Threat platform |
| DE.CM — Continuous Monitoring | OS-Scan, OS Threat platform |
| ID.AM — Asset Management | OS-Scan |
| ID.RA — Risk Assessment | OS-Scan, OS Threat platform |
| RS.AN — Incident Analysis | OS-Triage |
| RS.CO — Incident Response Reporting and Communication | OS-Triage |
| RS.MA — Incident Management | OS-Triage, OS Threat platform |
| RS.MI — Incident Mitigation | OS Threat platform |

`PR.IR` and `PR.PS` also appear on some competitor pages and are not listed for OS Threat. The company slide names ID.IM, PR.AT, and software-update protection as the absences.

## Features

One row per claim. The home profile is the only full description.

| Feature | Home |
| --- | --- |
| Native STIX incident, with the US DoD incident objects and the OS Threat evidence extension | OS-Triage |
| Sightings and incidents. Users copy framework objects from the five iframes into the record | OS-Triage |
| Eight dialects on one incident, about 140 concepts | OS-Triage |
| Attack Flow Builder iframe | OS-Triage |
| Incidents and sightings prepared for ASD, GCHQ, or CISA | OS-Triage |
| DSL scan sequences of CLI apps, OSINT APIs, and Caldera tests | OS-Scan |
| Attack-surface scanning and OSINT collection | OS-Scan |
| Context graph on a shared ontology | OS-Scan |
| Query OCSF summary alerts from a SIEM | OS-Alert |
| Start an incident, a Kestrel hunt, a CACAO playbook, or an OS Scan analysis from a summary alert | OS-Alert |
| Electron shell, service manager, tabs, and per-service ports | OS Threat platform |
| API fabric among native apps and third-party services | OS Threat platform |
| Kestrel and STIX-Shifter hunts across the deck's 35 systems | OS Threat platform |
| CACAO Roaster and SOARCA playbooks | OS Threat platform |
| Caldera adversary-emulation service, called by OS-Scan | OS Threat platform |
| CISA CSET posture reports | OS Threat platform |
| D3FEND CAD attack-defence graph, embedded as an iframe in the OS-Triage UI | OS-Triage |
| D3FEND knowledge base and navigator, a platform service under their own tab | OS Threat platform |
| Open source, no cost | OS Threat Pty Ltd |
| Encrypted cloud on AWS or GCP, or an encrypted local cluster | OS Threat Pty Ltd |
| OCSF ingest from the 190 vendors who support OCSF | OS-Alert |
| capa, CAPE v2, and Ghidra malware bench | OS Threat platform |

## Absence

Software-update protection and mobile-device management are not in the launch product. OS-Scan's attack-surface coverage is scanning only.

The company does not claim a second copy of any feature above. Caldera the service is the platform. The scan step that calls it is OS-Scan. The OCSF query is OS-Alert. The incident is OS-Triage.
