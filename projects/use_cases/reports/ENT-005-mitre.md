# ENT-005: MITRE

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 3 -> 60% | Level 3 -> 60% |

## Audience

Enterprises. The persona is the small group of key people at MITRE who use, support, and fund the MITRE frameworks, and who do that work with MITRE's resources. A person associated with a standard, who is not this group, is CP-013.

## Persona

Key people who already maintain or teach the frameworks from inside MITRE. You said MITRE would probably use OS Threat internally, because one app holds ten MITRE standards and no other tool supports ten. The Malware MBC navigator is OS Threat's, because MITRE never made one. You also confirmed OS Threat is the only open-source tool that integrates the wider set of 22 standards and standards projects listed in ENT-003. The ten MITRE items sit inside that 22.

They work on a Mac, Linux, or Windows laptop. This is expected internal use. The profiles record no MITRE customer. Pricing is not published in the sources.

## Problem

MITRE's frameworks are published as separate projects. The people who support them can point at Attack Navigator, ATLAS, D3FEND, Attack Flow, and Caldera, and still have no MBC navigator from MITRE, and no single install that holds the frameworks together. Support and funding stay split across repositories. The key people need one app they can run with MITRE's own resources, including the MBC navigator MITRE never shipped.

Out of scope: a recorded MITRE deployment, a claim that every MITRE programme will switch, and the OASIS organisation, which is ENT-006. An enterprise that merely funds MITRE from outside is ENT-003.

## How OS Threat is used

The ten MITRE standards you named are ATT&CK in STIX, Attack Navigator, D3FEND, ATLAS in STIX, ATLAS Navigator, Malware MBC in STIX, the OS Threat Malware MBC Navigator, CTID Attack Workbench, CTID Attack Flow in STIX, and the CTID Attack Flow iframe. In the list of 22 they appear as items 4–15, with D3FEND also as the knowledge-graph tab and the CAD iframe. Attack Workbench is a platform service in a tab with a UI. The profiles do not name Attack Workbench. The profile calls the Attack Flow iframe Attack Flow Builder and also has Attack Flow on the incident. Caldera is a platform service you listed as an app in a tab.

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| Each framework has its own project | The key people maintain navigators and catalogues separately | One app holds the ten MITRE standards, inside the 22. You said no other tool supports ten MITRE standards | OS-Triage for the STIX objects and the iframes. Platform for the D3FEND knowledge graph, Attack Workbench, and Caldera | Confirmed by the user for the ten names, the missing MBC navigator, and the ten-standard claim. Profile homes: `OS-Triage.md`, Iframes; `OS-Threat-platform.md`, D3FEND tab and Caldera | The key people can open the frameworks in one install |
| MBC has no MITRE navigator | Behaviours and methods stay in the catalogue | The OS Threat MBC navigator is a fork of Attack Navigator, modified for MBC objectives, behaviours, and methods. You said MITRE never made one. Copying those objects onto the incident is a manual step | OS-Triage | `OS-Triage.md`, Malware MBC Navigator. "They never made one" is Confirmed by the user | MBC objects can be copied onto a record |
| Internal use has nowhere to sit | Staff use the public sites and their own notes | The same open-source app installs on Mac, Linux, or Windows, on machines MITRE already runs. You said MITRE would probably use it internally | Platform install. Company license line | `OS-Threat-Pty-Ltd.md`. Internal use is Confirmed by the user | The people who support the frameworks can use them on MITRE's own install |

The other items in the 22, including the OASIS services, are in the same app. This use case is the MITRE frameworks those key people support. No license fee. Hosting, implementation, maintenance, and support can still cost money.

## Workflow

The key people support the frameworks with MITRE's resources. They run the one app internally. They copy the framework objects they need onto a record, including MBC from the navigator MITRE never made.

```mermaid
flowchart TD
  support["Key people at MITRE support the frameworks, using MITRE's resources"]
  support --> internal["They run the one app on MITRE's own machines"]
  internal --> frameworks["The ten MITRE standards are in that install, including the OS Threat MBC navigator"]
  frameworks --> record["They copy the objects they need onto an incident or sighting"]
```

## Alternatives

MITRE can keep publishing each framework as its own project and leave integration to other people.

OpenCTI lists Attack Navigator and a STIX store. It lists one iframe. It does not list the MBC navigator, ATLAS Navigator, Attack Flow Builder, or D3FEND's own tools (`OS Threat vs Filigran`, "Features"). OpenCTI can connect to MITRE D3FEND and does not use its tools directly.

## When an alternative is the better fit

A single public framework site is the better fit when the task is to publish that one framework, and internal integration is someone else's job.

Filigran lists 9 NIST CSF categories and OS Threat lists 8, and is about 290 staff against 5 (`OS Threat vs Filigran`, "Reading the counts"; opening). A programme that needs a vendor of that scale has a reason to look there. Pricing is not published in the sources.

## When OS Threat is the better fit

You confirmed that MITRE would probably use this internally, that no other tool supports the ten MITRE standards, and that the MBC navigator exists here because MITRE never made one. The same app is the one you called the only open-source integration of the 22 (`OS-Threat-Pty-Ltd.md`).

77% of surveyed professionals want vendors to support more open standards (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 6, Figure 1, OCP-001). The authors propose that large customers push vendors past lip service to MITRE work (same report, p. 19, OCP-070, authors' proposed action). That is the demand these key people already serve. It is not a survey of MITRE staff.

## Implementation

OS-Triage persists in TypeDB. The five incident iframes are Attack Navigator, ATLAS Navigator, the MBC navigator, Attack Flow Builder, and D3FEND CAD. The D3FEND knowledge base and navigator are a platform tab. Attack Workbench is a platform tab because you said so. Caldera is a platform service. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster.

No profile sentence records a MITRE agreement or an internal MITRE deployment.

## Benefits

The key people can check three things:

- Which of the ten MITRE standards the internal install opens.
- Whether an MBC object on a record came from the OS Threat navigator.
- That the same install also holds the rest of the 22, for the OASIS and NIST pieces they need beside the frameworks.

No internal-adoption figure is stated in the sources. "Probably" is your expectation.

## Sources

- `OS-Triage.md`: ATT&CK, ATLAS, D3FEND, MBC, Attack Flow, and the iframes. The MBC navigator is a fork of Attack Navigator.
- `OS-Threat-platform.md`: D3FEND knowledge base and navigator, Caldera, a tab per service that has a UI.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding. No customer list.
- `OS Threat vs Filigran`, "Features", iframe row and D3FEND CAD row. "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, p. 6, Figure 1; OCP-070, p. 19, authors' proposed action.
- Confirmed by the user: the key people at MITRE, using MITRE's resources; probable internal use; ten MITRE standards and no other tool supports ten; the MBC navigator exists because MITRE never made one; Attack Workbench is a tab with a UI; the 22-item list.

## Open questions

Attack Workbench is not named in the profiles. Your placement is a platform tab with a UI.

"Probably" is not a recorded MITRE deployment.
