# CP-013: Standards-group participants

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 5 -> 100% | Level 5 -> 100% |

## Audience

Cybersecurity professionals. The persona is a person who works at MITRE, at OASIS, or with one of their cybersecurity standards or projects. The organisation is not the persona. The member, employee, associate, or expert in an enterprise is.

## Persona

Lives with a standard or standards project, for example:


1. OASIS Stix v2.1
2. OASIS OCA Kestrel - Stix extensions
3. OASIS OCA CACAO - Stix extensions
4. Mitre ATT&CK - Stix extensions
5. Mitre Atlas - Stix extensions
6. Mitre D3FEND - Stix extensions
7. Mitre Malware MBC - Stix extensions
8. Mitre Attack Navigator - iFrame for the framework
9. Mitre Atlas Navigator - iFrame for the framework
10. Mitre D3FEND CAD Attack-Defence Graph - iFrame for the framework
11. Mitre Malware MBC Navigator - iFrame for the framework
12. Mitre D3FEND Knowledge Graph - App in a tab
13. Mitre CTiD Attack Workbench - App in a tab
14. Mitre CTiD Attack Flow - App in a tab
15. Mitre Caldera - App in a tab
16. OASIS OCA CACAO Roaster - App in a tab
17. OASIS CACAO SOARCA - Service without a tab
18. OASIS OCA Kestrel - Python Library in Jupyter Notebook
19. OASIS OCA Stix-Shifter - Service without a tab
20. OASIS TAXII - Service without a tab
21. OASIS OpenC2 - Integrated in CACAO services
22. NIST OSCAL - App in a tab



You confirmed OS Threat is the only tool that integrates all of these standards and projects into one platform, and that it is the platform of choice for this persona.

Works on a Mac, Linux, or Windows laptop. This is expected interest. The profiles record no MITRE or OASIS customer.

## Problem

A standard that exists only as a document is hard to defend. The person wants to see the standard used: objects selected, a record that can hold them, and the neighbouring standards in the same app. MBC has lacked wide support. MITRE never made a navigator, so the navigator that carries malware objectives, behaviours, and methods is OS Threat's. For OASIS, the gap is an app that holds their standards and tools together. For MITRE, the gap is an app that holds the ten standards below.

Out of scope for this use case: a claim that the competitor pages have surveyed every product in the world, a recorded deployment inside MITRE or OASIS, software-update protection, and mobile-device management. The organisation-level enterprise readers for MITRE and for OASIS are a different category.

## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| OASIS standards sit in separate projects | Each standard has its own tool, and a demonstration has to be assembled by hand | One app holds seven OASIS pieces: OASIS STIX, OASIS TAXII, OASIS CACAO, OASIS OCA CACAO Roaster, OASIS OpenC2, OASIS OCA Kestrel, and OASIS Indicators of Behaviour. You said no other app does this. STIX is the incident and the sighting. TAXII sends that record. Roaster designs, signs, and verifies CACAO playbooks. SOARCA runs CACAO, including OpenC2. An indicator of behaviour on the incident can drive that playbook. Kestrel observables are copied onto the incident | OS-Triage for STIX, TAXII, and Indicators of Behaviour; platform for Kestrel, CACAO Roaster, and CACAO SOARCA | `OS-Triage.md`, Dialects on the incident; National reporting; Intel sharing; Integrations. `OS-Threat-platform.md`, Design playbooks and Run playbooks. The seven names, OASIS on TAXII and on OpenC2, OASIS OCA on CACAO Roaster, one app, and no other app, are Confirmed by the user. The profile column for the behaviour indicator is OASIS OCA Indicators of Behaviour, and the STIX column is OASIS STIX 2.1 | The person can point at all seven in the one app |
| MITRE standards sit in separate projects | ATT&CK, ATLAS, D3FEND, MBC, and Attack Flow each have their own interface, and MBC has had no navigator from MITRE | One app holds ten MITRE standards: MITRE ATT&CK in STIX, MITRE Attack Navigator, MITRE D3FEND, MITRE ATLAS in STIX, MITRE ATLAS Navigator, MITRE Malware MBC in STIX, the OS Threat Malware MBC Navigator, MITRE CTID Attack Workbench, MITRE CTID Attack Flow in STIX, and the MITRE CTID Attack Flow iframe. You said no other tool supports ten MITRE standards. The user copies selected objects from an iframe into the incident or sighting. The profile calls the Attack Flow iframe Attack Flow Builder. D3FEND is one of the ten: the CAD graph is an iframe, and the knowledge base and navigator are a platform tab. The MBC navigator is OS Threat's fork of Attack Navigator, modified for MBC objectives, behaviours, and methods. You said MITRE never made one | OS-Triage for ATT&CK, ATLAS, MBC, and Attack Flow on the incident, and for the Attack Navigator, ATLAS Navigator, MBC Navigator, Attack Flow Builder, and D3FEND CAD iframes. Platform for the D3FEND knowledge base and navigator, and for Attack Workbench | `OS-Triage.md`, Dialects on the incident; Iframes. `OS-Threat-platform.md`, Electron shell, a tab per service that has a UI; Defence knowledge. The ten names, the OS Threat MBC navigator because MITRE never made one, no other tool supporting ten MITRE standards, and Attack Workbench as a platform service in a tab with a UI, are Confirmed by the user. The profiles do not name Attack Workbench | The person can point at all ten in the one app |
| A standards person cannot show the standard in use | The demonstration is a slide or a spec extract | The same laptop install holds the record, the iframes, and the OASIS runtimes above. Copying from an iframe into the record is the person's own step | OS-Triage and the platform, as in the rows above | Confirmed by the user: people in or associated with standards groups would be very excited by OS Threat | They can show a working record, and they can use the same install in their own environment |

The sighting box is labelled eight dialects, about 140 concepts. The columns name ten frameworks and extensions. Both figures stay. Those ten columns mix OASIS, MITRE, the US DoD extension, and the OS Threat evidence extension. They are a different count from the ten MITRE standards in the table above.

The seven OASIS names above are your list for this persona. SOARCA is the platform service that runs OASIS CACAO, including OASIS OpenC2. SOARCA is outside that list of seven. MITRE Caldera is a platform service. Caldera is outside the list of ten MITRE standards.

The malware bench on the platform can read analysis out as ATT&CK and MBC. That readout is a platform function. The copy of MBC objectives, behaviours, and methods into the record is the OS Threat MBC navigator.

## Workflow

The person is looking for their standard in use. OASIS interest is the seven OASIS standards and tools in one app. MITRE interest is the ten MITRE standards in that same app, including the OS Threat MBC navigator. Copying from an iframe is manual. They need not open every iframe.

```mermaid
flowchart TD
  person["Person at MITRE, at OASIS, or associated with a cybersecurity standard"]
  person --> look["Look for their own standard in actual use"]
  look --> oasis["One app holds OASIS STIX, TAXII, CACAO, OCA CACAO Roaster, OpenC2, OCA Kestrel, and Indicators of Behaviour"]
  look --> mitre["One app holds ten MITRE standards, including the OS Threat MBC Navigator, because MITRE never made one"]
  oasis --> record["Selected objects are copied into the incident or sighting. The copy is manual"]
  mitre --> record
  record --> own["The same laptop install is available in their own environment"]
```

## Alternatives

The person can keep each standard in its own project and demonstrate it from that project.

Filigran lists a STIX threat-intelligence store and one third-party iframe, Attack Navigator. The iframe cell marks OS Threat as 5 and names Attack Navigator, ATLAS Navigator, Malware MBC Navigator, and Attack Flow Builder (`OS Threat vs Filigran`, "Features", third-party iframes row). The same table marks STIX dialects as 8 for OS-Triage and 2 for OpenCTI, which describes standard STIX and ATT&CK. The CACAO row is yes for the OS Threat platform; OpenCTI lists automation and case management, not CACAO. The malware-analysis row is yes for ATT&CK and MBC readout on the OS Threat side, and no on the Filigran side, which uses VirusTotal and ATT&CK objects. The D3FEND CAD row is yes for OS Threat; OpenCTI can connect to MITRE D3FEND and does not use its tools directly (`OS Threat vs Filigran`, "Features", those rows). An empty cell means the page does not list the capability.

Later prose in that file says four iframes and names the four in the cell. The profile names five, adding D3FEND CAD. Both wordings stay.

## When an alternative is the better fit

A single upstream project is the better fit when the person only needs to show that one project: Attack Navigator alone, a STIX store, or Caldera as an exercise tool. OpenCTI lists the STIX store and Attack Navigator. OpenBAS lists adversary emulation and lists Caldera as an integration, and it lists the exercise-feedback loop that OS Threat's page marks as a future opportunity (`OS Threat vs Filigran`, "Features", adversary emulation row and exercise-feedback row).

Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`). A standards body that needs a vendor of that scale, or a training loop, has a reason to stay with that portfolio. Those pages are a named set. Your statements that no other app holds the seven OASIS pieces, and that no other tool supports ten MITRE standards, are the uniqueness claims for this use case.

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money.

You confirmed that one app holds OASIS STIX, OASIS TAXII, OASIS CACAO, OASIS OCA CACAO Roaster, OASIS OpenC2, OASIS OCA Kestrel, and OASIS Indicators of Behaviour, and that no other app does this. You confirmed that the same app holds ten MITRE standards: ATT&CK in STIX, Attack Navigator, D3FEND, ATLAS in STIX, ATLAS Navigator, Malware MBC in STIX, the OS Threat Malware MBC Navigator, CTID Attack Workbench, CTID Attack Flow in STIX, and the CTID Attack Flow iframe. You said MITRE never made an MBC navigator, and that no other tool supports ten MITRE standards. You also confirmed that OASIS is very excited about the tool, that MITRE would probably use it internally, that MBC has languished without wide support, and that people in or associated with standards groups would be very excited by OS Threat. Inside the named competitor set, OS-Triage lists the incident dialects and the iframes, the platform lists CACAO, and the malware bench lists an ATT&CK and MBC readout. Filigran lists the threat-intelligence store and Attack Navigator. That set does not list the seven OASIS pieces together, and it does not list these ten MITRE standards together.

Among ISSA members surveyed in late 2021 and early 2022, 77% want vendors to promote and support more open standards, and 83% say future security interoperability depends on industry standards (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 6, Figure 1, OCP-001 and OCP-002). The authors' proposed action, which is not a respondent percentage, is that large customers should push vendors past lip service to MITRE, OASIS, and Open Cybersecurity Alliance work (same report, p. 19, OCP-070). The authors' implication is that customers want cooperation in the form of open standards (same report, p. 4 and p. 6, OCP-090, author implication). 19% have explored open standards and architectures, with OpenC2 and IACD named as examples (same report, p. 18, Figure 14, OCP-065). You said this sample covers every professional persona. The survey did not ask MITRE staff or OASIS staff whether they are excited about OS Threat.

## Implementation

OS-Triage persists in TypeDB. The incident includes events, impacts, tasks, and evidence. Sightings are a second record. The user selects framework objects in an iframe and copies them onto the record. The MBC navigator is OS Threat's fork of Attack Navigator, modified for MBC objects. You said MITRE never made an MBC navigator. D3FEND counts once in the ten: the CAD graph is the iframe in the incident UI, and the D3FEND knowledge base and navigator remain a platform tab. The profile name for the Attack Flow iframe is Attack Flow Builder. Attack Workbench is a platform service in a tab with a UI. The profiles do not name that service. You confirmed the tab. Caldera remains a platform service outside the ten. Kestrel hunts run in Jupyter, and the observables are copied onto the incident. Roaster designs the CACAO playbook. SOARCA runs it, including OpenC2. TAXII sends the incident to ASD, CISA, and GCHQ, and TAXII / MISP shares it with the intel community. You are counting TAXII as OASIS TAXII, and OpenC2 as OASIS OpenC2, inside the same app as the other five.

The install is Mac, Linux, or Windows, on the person's laptop. Data sits in an encrypted cloud on AWS or GCP, or in an encrypted local cluster.

No profile sentence records a deployment at MITRE or at OASIS. "Probably" and "very excited" stay your expectation.

## Benefits

The person can check three things:

- Which of the seven OASIS pieces they can point to in the one app: STIX, TAXII, CACAO, OCA CACAO Roaster, OpenC2, OCA Kestrel, and Indicators of Behaviour.
- Which of the ten MITRE standards they can point to in the one app, including whether the OS Threat MBC navigator contributed objectives, behaviours, or methods.
- That the same laptop install is the one they can use in their own environment.

The sources state no time saved, percentage lift, or return. Excitement is not a measured adoption rate.

## Sources

- `OS-Triage.md`: dialects, the five iframes, manual copy, MBC as a fork of Attack Navigator, Kestrel observables, indicators of behaviour, TAXII.
- `OS-Threat-platform.md`: OASIS CACAO in Roaster, SOARCA including OpenC2, D3FEND knowledge base and navigator, MITRE Caldera, the malware bench.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding. No customer list.
- `OS Threat vs Filigran`, "Features": iframe row, dialect row, CACAO row, malware-analysis row, D3FEND CAD row, adversary-emulation row, exercise-feedback row. "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001 and OCP-002, p. 6, Figure 1; OCP-065, p. 18, Figure 14; OCP-070, p. 19, authors' proposed action; OCP-090, p. 4 and p. 6, author implication.
- Confirmed by the user: one app holds the seven OASIS pieces, and no other app does this; one app holds the ten MITRE standards, the MBC navigator is OS Threat's because MITRE never made one, Attack Workbench is a platform service in a tab with a UI, and no other tool supports ten MITRE standards; OASIS is very excited about the tool; MITRE would probably use it internally; MBC has languished without wide support; people in or associated with standards groups would be very excited by OS Threat; the ISSA preferences apply to this persona.

## Open questions

Your ten MITRE names are the list for this use case. Attack Workbench is a platform service in a tab with a UI. That placement is your confirmation. The profiles do not name the service. The profile calls the Attack Flow iframe Attack Flow Builder. D3FEND is one of the ten, with the CAD iframe on the incident and the knowledge base and navigator on a platform tab.

Your seven OASIS names are the list for this use case. The profile's matching columns say OASIS STIX 2.1 and OASIS OCA Indicators of Behaviour. "No other app does this", and "no other tool supports ten MITRE standards", are your confirmations. The competitor pages cover a named set. That set does not list either combination.
