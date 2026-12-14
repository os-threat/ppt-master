# CP-006: Computer security incident response teams

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 3 -> 60% |

## Audience

Cybersecurity professionals. The persona is a member of a computer security incident response team. The team may support more than one company.

## Persona

CSIRT member. Handles incidents for companies the team supports. Works on a Mac, Linux, or Windows laptop, including when the team already has other tools. You confirmed this install is a strong fit for a CSIRT.

Before an incident starts, OS-Triage already holds the assets, people, and STIX objects that define that company's environment. During the incident, links people, assets, identities, emails, user accounts, and other objects that belong in the record. Also records tasks, events, impacts, and the provenance of the evidence, such as SIEM, hunt, or framework. OS-Triage can register one or more companies. Each has assets and people. Each has its own incidents.

The employer is the CSIRT. Each company owns its own environment and its own incidents.

## Problem

A CSIRT that serves more than one company starts an incident by hunting for the right people, assets, and accounts in whatever system last documented them. Linking an email, a user account, or an asset into the write-up is manual. Tasks, events, impacts, and the source of each piece of evidence sit in the same notes. A later reader cannot see whether a fact came from the SIEM, a hunt, or a framework. A tool that knows only one company forces a separate install, or a mix-up, when the next call is for someone else. Other tools the team already runs do not remove that setup cost.


## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The environment is assembled after the incident starts | The responder looks up assets and people while the incident is already open | The assets, people, and STIX objects that define one company are already loaded on the laptop before the incident starts | OS-Triage | Confirmed by the user. The composer has views for the user and the company (`OS-Triage.md`, What it is). The profile does not describe preloading | The responder can see that the environment was present before the first event was added |
| People and accounts are typed in by hand | Names, emails, and account identifiers are copied out of another system | The responder links people, assets, identities, emails, and user accounts that are part of the incident. STIX 2.1 on the incident holds SCOs, SDOs, and relationship objects | OS-Triage | `OS-Triage.md`, OASIS STIX 2.1. The named kinds, and that linking them is easy because they are already loaded, are Confirmed by the user | The incident shows which identity, email, user account, person, or asset was linked |
| Tasks, events, impacts, and evidence have no recorded source | The write-up lists what happened and does not say whether a fact came from the SIEM, a hunt, or a framework | The incident records tasks, events, and impacts, and the provenance of the evidence used on it. Examples of that provenance are the SIEM, a hunt, and a framework | OS-Triage | `OS-Triage.md`, Native STIX incident; Evidence model; US DoD STIX incident extension; OS Threat STIX evidence extension. The composer views include tasks, impacts, and events. That this recording is unique, and the provenance examples, are Confirmed by the user | The responder can see the task, event, or impact, and where the evidence came from |
| The next company is a different dataset | Another company means another toolkit or a shared list | The laptop holds more than one company. Each has its own assets, people, and incidents | OS-Triage | Confirmed by the user. The composer names "the company" on an incident. It does not describe a second company | The responder can open one company's incident without that record listing the other company's assets or people |

OS-Triage can send the finished incident to ASD, CISA, or GCHQ over TAXII, or share it with the intel community over TAXII or MISP. That send is available. It is not the reason for this use case. The reason is the environment already being on the laptop, for each company the team supports.

## Workflow

The load happens before the incident. The responder then works one company's incident and links objects that were already there. On that same incident they record tasks, events, impacts, and where the evidence came from. Recording a SIEM or a hunt as provenance does not mean OS-Triage queried the SIEM or ran the hunt. Another company's environment stays separate. Other tools the CSIRT already uses can remain in use. They are not drawn here, because this use case does not depend on replacing them.

```mermaid
flowchart TD
  ready["Before any incident, each company's assets, people, and STIX objects are already on the laptop"]
  ready --> open["An incident starts for one of those companies"]
  open --> link["Link the people, assets, identities, emails, and user accounts that are part of it"]
  link --> facts["Record tasks, events, impacts, and the provenance of the evidence"]
  facts --> record["That company's incident stays with that company's environment"]
  ready --> other["Another company keeps its own assets, people, and incidents"]
```

## Alternatives

The responder can keep a spreadsheet or a CMDB per company and write the incident in a separate tool.

Filigran lists a STIX threat-intelligence store and a sighting path. Its incident cell is no (`OS Threat vs Filigran`, "Features", incident row). The evidence model is yes for OS-Triage. The Filigran note says they can read it, but not produce it (`OS Threat vs Filigran`, "Features", row "Evidence model for analysis of competing hypotheses"). That comparison does not discuss a preloaded company environment, more than one company on one install, or evidence provenance such as SIEM, hunt, or framework. An empty treatment means the page does not list the capability.

## When an alternative is the better fit

The existing ticketing tool is the better fit when the CSIRT does not need STIX objects for people, assets, identities, emails, and accounts on the incident, does not need tasks, events, impacts, and evidence provenance on that record, and does not need more than one company's environment on the same laptop.

OpenCTI is the better fit when the work is the threat-intelligence store and a sighting, which that page lists, and a per-company incident environment is not required. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`).

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. It installs on Mac, Linux, or Windows. You confirmed that a CSIRT will want it on a laptop even when the team already has other tools, because each company's environment can already be loaded and more than one company can be supported.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). You said this sample covers every professional persona, so these preferences apply to this responder. The survey did not ask about CSIRT case setup.

The month-12 incident record holds tasks, events, impacts, and evidence, and the composer has views for those tasks, impacts, and events. The preload, the easy linking, the separate company datasets, and the provenance of each piece of evidence are the parts you added for this use case. You said the recording of tasks, events, impacts, and that provenance is unique to OS Threat.

## Implementation

OS-Triage persists in TypeDB. The composer is the incident screen. Its views include the user and the company, plus attack flow, behaviours, sightings, tasks, impacts, and events. STIX 2.1 on that record includes SCOs, SDOs, relationship objects, and markings.

You added the operating picture the profile does not spell out. The company's assets, people, and STIX objects are loaded before the incident. Identities, emails, and user accounts are among the objects the responder links. More than one company can be on the laptop, with incidents kept apart. Evidence provenance, with examples such as the SIEM, a hunt, or a framework, is recorded on the incident. Those points are Confirmed by the user. They are not a change to the product profiles. The profile already includes the tasks, events, impacts, and the evidence model.

The other tools a CSIRT already runs stay in place. OS-Triage does not query the SIEM, run malware, or scan an attack surface.

## Benefits

The responder can check four things on a call:

- The company's assets, people, and STIX objects were already on the laptop when the incident was opened.
- The incident links the people, assets, identities, emails, and user accounts that are part of it.
- Each task, event, and impact is on the incident, and the evidence records where it came from, such as the SIEM, a hunt, or a framework.
- A second company's assets, people, and incidents are present and are not mixed into the first record.

You confirmed that this is why a CSIRT would install OS Threat on a laptop even if the team has other tools. The sources state no time saved, percentage lift, or return.

## Sources

- `OS-Triage.md`: composer views for the user, the company, tasks, impacts, and events; STIX 2.1 SCOs, SDOs, and relationship objects; tasks, events, impacts, and the evidence extensions; national reporting and intel sharing.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding.
- `OS Threat vs Filigran`, "Features": incident row; evidence-model row. "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-040, p. 12, Figure 8.
- Confirmed by the user: a company's assets, people, and STIX objects are loaded on the laptop before the incident; linking people, assets, identities, emails, and user accounts is then easy; users can uniquely record tasks, events, impacts, and the provenance of evidence on the STIX incident, for example that it came from the SIEM, from a hunt, or from a framework; one install supports more than one company, each with its own assets, people, and incidents; a CSIRT will want this on a laptop even when other tools are already in use; the ISSA preferences apply to this persona.

## Open questions

The composer names "the company" and "the user" as views on an incident. It does not say that many companies are loaded in advance, or list identities, emails, and user accounts. It does record tasks, events, impacts, and evidence. It does not list provenance values such as SIEM, hunt, or framework. This draft treats the preload, the multi-company split, and those provenance examples as your confirmation. "Uniquely" is also your confirmation. The Filigran evidence note says that page can read the evidence model and does not produce it. That note is not a survey of every other product.
