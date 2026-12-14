# CP-008: Managed service providers

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 2 -> 40% | Level 1 -> 20% |

## Audience

Cybersecurity professionals. The reader is a second-level responder at a managed service provider. The provider supports more than one customer company. This is the same kind of seat as the CSIRT member in CP-006, not the enterprise firefighter in CP-007.

## Persona

Second-level responder at a managed service provider. Works incidents that customers escalate. You said this seat is basically second-level, and very similar to the CSIRT use case. Before an incident starts, OS-Triage already holds that customer's assets, people, and STIX objects. During the incident, links people, assets, identities, emails, and user accounts, and records tasks, events, impacts, and evidence provenance. The laptop holds more than one customer. Each customer keeps its own assets, people, and incidents.

May also want, or need, to report the incident to a national authority. Works on a Mac, Linux, or Windows laptop.

The provider is the employer. Each customer owns its own environment and its own incidents. ASD, CISA, or GCHQ may receive the report.

## Problem

A second-level responder starts a customer incident without that customer's people, assets, and accounts already to hand. Tasks, events, impacts, and the source of the evidence are written up afterwards. The next customer is a different environment. Mixing the two records is a real risk. When the provider must also tell a national authority, that report is another document, built from the same notes.

## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The customer's environment is assembled after the escalation | The responder looks up assets and people once the incident is already open | That customer's assets, people, and STIX objects are already on the laptop | OS-Triage | Confirmed by the user, by likeness with CP-006. The composer has views for the user and the company (`OS-Triage.md`). The profile does not describe preloading | The responder can see that the environment was present before the first event was added |
| People, accounts, tasks, and evidence sources are typed in by hand | Names, emails, events, and where a fact came from are copied into the write-up | The responder links people, assets, identities, emails, and user accounts, and records tasks, events, impacts, and evidence provenance, such as the SIEM, a hunt, or a framework | OS-Triage | `OS-Triage.md`, STIX 2.1; Native STIX incident; Evidence model. The named links, the provenance examples, and that this recording is unique are Confirmed by the user, as in CP-006 | The incident shows who and what was linked, and where the evidence came from |
| The next customer is a different dataset | Another customer means another toolkit or a shared list | The laptop holds more than one customer. Each has its own assets, people, and incidents | OS-Triage | Confirmed by the user. The composer names "the company" on an incident. It does not describe a second company | The responder can open one customer's incident without the other customer's objects on that record |
| The authority report is a second writing job | The responder rewrites the incident for the government | When they want or need to, OS-Triage sends that incident to ASD, CISA, or GCHQ over TAXII. The same record can be shared with the intel community over TAXII or MISP | OS-Triage | `OS-Triage.md`, National reporting; Intel sharing. That a managed service provider may want or need the government report is Confirmed by the user | The responder can check that the sent record is the incident they already built |

Recording that evidence came from the SIEM or a hunt does not mean OS-Triage queried the SIEM or ran the hunt.

## Workflow

The customer's environment is loaded before the escalation. The responder links the objects that are part of the incident and records tasks, events, impacts, and provenance. Another customer's data stays separate. The government report is a step they take when they want or need it. It uses the incident they have just built.

```mermaid
flowchart TD
  ready["Before the escalation, each customer's assets, people, and STIX objects are already on the laptop"]
  ready --> open["A second-level incident starts for one customer"]
  open --> link["Link people, assets, identities, emails, and user accounts"]
  link --> facts["Record tasks, events, impacts, and the provenance of the evidence"]
  facts --> record["That customer's incident stays with that customer's environment"]
  record --> send["When they want or need to, send the incident to a national authority"]
  ready --> other["Another customer keeps its own assets, people, and incidents"]
```

## Alternatives

The responder can keep a separate record per customer and write the government report by hand.

Filigran lists a STIX threat-intelligence store and a sighting path. Its incident cell is no (`OS Threat vs Filigran`, "Features", incident row). The evidence model is yes for OS-Triage. The Filigran note says they can read it, but not produce it (`OS Threat vs Filigran`, "Features", row "Evidence model for analysis of competing hypotheses"). A STIX incident reported to ASD, GCHQ, or CISA is yes for OS-Triage and no for Filigran. That comparison does not discuss a preloaded customer environment or more than one customer on one install.

## When an alternative is the better fit

A per-customer ticket tool is the better fit when the provider does not need STIX objects, evidence provenance, or a TAXII report to a national authority, and does not need more than one customer's environment on the same laptop.

OpenCTI is the better fit when the work is the threat-intelligence store and a sighting, which that page lists, and a reportable STIX incident is not required. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`).

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. It installs on Mac, Linux, or Windows. You confirmed that a second-level responder at a managed service provider is in the same situation as a CSIRT member, with the added point that they may want or need to report to the government.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). You said this sample covers every professional persona, so these preferences apply to this responder. The survey did not ask about managed service providers.

On the compared pages, a STIX incident that can be sent to a national authority, with an evidence model the page can produce, is listed for OS-Triage and not for Filigran. The preload and the separate customer datasets are the parts you added, carried over because you said this use case is very similar to CP-006.

## Implementation

OS-Triage persists in TypeDB. The composer views include the user, the company, tasks, impacts, and events. A STIX incident includes events, impacts, tasks, and evidence, the US DoD incident extension, and the OS Threat evidence extension. STIX 2.1 on that record includes SCOs, SDOs, relationship objects, and markings. TAXII sends the incident to ASD, CISA, or GCHQ. TAXII or MISP can share it with the intel community.

The preload, the easy linking, more than one customer on the laptop, and evidence provenance are Confirmed by the user. They are not a change to the product profiles. The government report uses the send the profile already describes. Whether a given provider wants or needs that send is their situation, Confirmed by the user as something that may occur.

OS-Triage does not query the customer's SIEM, run malware, or scan the customer's attack surface.

## Benefits

The responder can check four things after an escalation:

- That customer's assets, people, and STIX objects were already on the laptop.
- The incident links the people, assets, identities, emails, and user accounts that are part of it, and records tasks, events, impacts, and where the evidence came from.
- Another customer's assets, people, and incidents are present and are not mixed into this record.
- If they reported it, OS-Triage is the product that sent the incident to ASD, CISA, or GCHQ.

The sources state no time saved, percentage lift, or return.

## Sources

- `OS-Triage.md`: composer views; STIX incident including tasks, events, impacts, and evidence; national reporting; intel sharing.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding.
- `OS Threat vs Filigran`, "Features": incident row; evidence-model row. "Reading the counts".
- CP-006, where you confirmed the multi-company environment, the linking, and the evidence provenance. This use case reuses that confirmation because you said the two are very similar.
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-040, p. 12, Figure 8.
- Confirmed by the user: a managed service provider's responder is second-level and very similar to a CSIRT member; they support more than one customer, each with its own assets, people, and incidents; they may want or need to report the incident to the government; the ISSA preferences apply to this persona; they use OS Threat on a laptop.

## Open questions

The profile does not say that a managed service provider is a user, and it does not say that reporting to a national authority is required of them. This draft treats both as your description of the situation. The send itself is the TAXII path `OS-Triage.md` already records.
