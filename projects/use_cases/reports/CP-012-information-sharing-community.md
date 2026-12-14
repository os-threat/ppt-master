# CP-012: Information-sharing community

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 5 -> 100% | Level 5 -> 100% |

## Audience

Cybersecurity professionals. The persona is a person who takes part in an information-sharing community. The community is not the persona. The member is.

## Persona

The member's first interest is support for their own protocol or project. You confirmed no other vendor covers these 22 standards and standards projects:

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

Almost every member of one of those initiatives will find OS Threat valuable. It integrates that range of standards and standards projects, including the iframes, apps, and services a list of very large enterprises already use.

Works on a Mac, Linux, or Windows laptop. The employer owns the local work. The community receives the shared record.

## Problem

Working on a standard or standards project is often a challenge. The software support is thin, or the project does one thing on its own. You said no one has integrated all of them into one platform. Standards-based software projects that enterprises already support still need that single platform. OS Threat already does this.

## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The community cannot take a local note | Findings are emailed or pasted into a portal form | The member builds a rich, step-by-step STIX description. A STIX incident holds events, impacts, tasks, evidence, and sequence. A sighting is the other record they can share | OS-Triage | `OS-Triage.md`, Native STIX incident; Sightings. The rich description, as what this member cares about most, is Confirmed by the user | The description on the incident or sighting is the object that will be shared |
| The share has one door, or none | The member uses whichever community tool last accepted a file | The record leaves by TAXII and by MISP. You called these two gateways. The profile's intel-sharing line is TAXII / MISP to the intel community | OS-Triage | `OS-Triage.md`, Intel sharing. That both gateways are what this member wants is Confirmed by the user | The member can see that the same record was shared, and which gateway carried it |
| The description is empty until local work fills it | Each local tool ends in its own export | OS-Scan, OS-Alert, Caldera, CSET, and CACAO Roaster and SOARCA, among other features already described, can be used locally to create the data that feeds the report | OS-Scan; OS-Alert; platform for Caldera, CSET, Roaster, and SOARCA; OS-Triage for the report | A scan's context graph can inform an incident by API (`OS-Scan.md`). A summary can start an incident (`OS-Alert.md`). Caldera is a scan step. Roaster designs a playbook and SOARCA runs it. CSET produces its own posture report (`OS-Threat-platform.md`). That the member uses these to create data for the shared report is Confirmed by the user | The member can name which local product supplied which part of the description |

CSET's own output is the NIST posture report. It does not, by itself, become the STIX record. The member brings what they need from that work into the description. OS-Alert starts an incident. It does not start a sighting. A playbook start is a handoff. SOARCA runs the playbook.

A separate TAXII path sends an incident to ASD, CISA, or GCHQ. That is national reporting. This use case is the community share.

## Workflow

Local features create the material. The rich STIX description is what the community receives. TAXII and MISP are the two ways out. The member may use one local feature or several. They need not use all of them.

```mermaid
flowchart TD
  local["Local work that creates the data"]
  local --> scan["OS-Scan, including a Caldera step"]
  local --> alert["OS-Alert summaries from the SIEM"]
  local --> cacao["CACAO Roaster and SOARCA"]
  local --> cset["CISA CSET posture work"]
  scan --> rich["Rich STIX description on the incident or sighting"]
  alert --> rich
  cacao --> rich
  cset --> rich
  rich --> taxii["TAXII gateway to the information-sharing community"]
  rich --> misp["MISP gateway to the information-sharing community"]
```

## Alternatives

The member can keep sharing files or portal text and leave the local tools where they are.

Filigran lists a sighting path. OpenCTI's incident cell is no: a custom incident model, which is not reported (`OS Threat vs Filigran`, "Features", sighting row and incident row). The profile's intel-sharing line for OS-Triage is TAXII / MISP. That comparison does not itemise a MISP gateway and a TAXII gateway as two named doors. An empty treatment means the page does not list the capability.

## When an alternative is the better fit

A community portal the member already uses is the better fit when the community does not accept a STIX incident or sighting, and does not take TAXII or MISP.

OpenCTI is the better fit when the work is the threat-intelligence store and a sighting, which that page lists, and a rich incident description is not required. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`).

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. You confirmed that a community member is most interested in the rich STIX description and in both the TAXII gateway and the MISP gateway, and that the other features are how they create the data that feeds the report.

Among ISSA members surveyed in late 2021 and early 2022, 77% want vendors to promote and support more open standards, and 83% say future security interoperability depends on industry standards (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 6, Figure 1, OCP-001 and OCP-002). 84% say a product's integration capability is an important procurement criterion (same citation, OCP-003). 19% have explored open standards and architectures, with OpenC2 and IACD named as examples (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 18, Figure 14, OCP-065). You said this sample covers every professional persona, so these preferences apply to this member. The survey did not ask about TAXII or MISP.

The month-12 product can hold the rich description and share it with the intel community over TAXII / MISP. The local tools that fill it are the ones already described.

## Implementation

OS-Triage persists in TypeDB. The incident includes events, impacts, tasks, evidence, and sequence. Sightings are a second record on the same application. Intel sharing sends the record to the intel community over TAXII / MISP. You are treating TAXII and MISP as two gateways. The profile writes that sharing as one line, TAXII / MISP.

OS-Scan's context graph can inform the incident by API and does not replace it. OS-Alert can start the incident from an OCSF summary. Caldera runs as a platform service that OS-Scan calls. Roaster designs the playbook. SOARCA runs it. CSET produces the posture report from its own standards set. Bringing CSET output, or a playbook result, into the STIX description is the member's step. It is Confirmed by the user as the reason they run those tools locally.

The install is Mac, Linux, or Windows, on the member's laptop.

## Benefits

The member can check three things after a share:

- The object the community received was the rich STIX description, on an incident or a sighting.
- Which gateway carried it, TAXII or MISP or both.
- Which local product created the data that went into it, such as OS-Scan, OS-Alert, Caldera, CSET, or CACAO Roaster and SOARCA.

The sources state no time saved, percentage lift, or return.

## Sources

- `OS-Triage.md`: rich incident contents, sightings, intel sharing over TAXII / MISP, national TAXII as the separate path.
- `OS-Scan.md`: context graph informs an incident.
- `OS-Alert.md`: a summary can start an incident.
- `OS-Threat-platform.md`: Caldera, CACAO Roaster, CACAO SOARCA, CISA CSET.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding.
- `OS Threat vs Filigran`, "Features": sighting row and incident row. "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-065, p. 18, Figure 14.
- Confirmed by the user: this member is most interested in rich STIX descriptions and in both the TAXII gateway and the MISP gateway; they may use OS-Scan, OS-Alert, Caldera, CSET, CACAO Roaster and SOARCA, and other local features to create the data that feeds the report; the ISSA preferences apply to this persona.

## Open questions

The profile writes intel sharing as "TAXII / MISP", one line. You called them two gateways. This draft follows your wording and does not split them into two products.

CSET and a finished playbook do not automatically become paragraphs of the STIX description. The member uses them so that data exists to put into the report.
