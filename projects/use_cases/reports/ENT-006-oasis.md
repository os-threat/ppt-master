# ENT-006: OASIS

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 5 -> 100% | Level 5 -> 100% |

## Audience

Enterprises. The persona is the small group of key people at OASIS who use, support, and fund the OASIS standards, and who do that work with OASIS's resources. A person associated with a standard, who is not this group, is CP-013. MITRE is ENT-005.

## Persona

Key people who already steward OASIS standards from inside OASIS. You said OASIS is very excited because one app holds more of their standards and tools than anyone has before. You later named that set as seven OASIS pieces in one app, and said no other app does this. Those seven sit inside the 22 standards and standards projects you listed. You confirmed OS Threat is the only open-source tool that integrates the 22.

The seven are OASIS STIX, OASIS TAXII, OASIS CACAO, OASIS OCA CACAO Roaster, OASIS OpenC2, OASIS OCA Kestrel, and OASIS Indicators of Behaviour. In the numbered list of 22 they appear as STIX, the Kestrel and CACAO extensions, Roaster, SOARCA, Kestrel in Jupyter, STIX-Shifter, TAXII, and OpenC2.

They work on a Mac, Linux, or Windows laptop. This is expected interest. The profiles record no OASIS customer. Pricing is not published in the sources.

## Problem

OASIS standards are published as separate projects. The people who support them can point at STIX, TAXII, CACAO, OpenC2, and Kestrel, and still have no single install that runs those standards together. Support and funding stay split across committees and repositories. The key people need one app they can run with OASIS's own resources.

Out of scope: a recorded OASIS deployment, a new OASIS standard, and a claim that every OASIS committee will adopt the app. An enterprise that funds OASIS from outside is ENT-003.

## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| Each OASIS standard has its own project | The key people maintain STIX, TAXII, CACAO, OpenC2, and Kestrel separately | One app holds the seven OASIS pieces, inside the 22. You said no other app does this | OS-Triage for STIX, TAXII, and Indicators of Behaviour. Platform for Kestrel, CACAO Roaster, SOARCA, STIX-Shifter, and OpenC2 | Confirmed by the user for the seven names, one app, and no other app. Profile homes: `OS-Triage.md`, dialects and TAXII; `OS-Threat-platform.md`, Kestrel, Roaster, SOARCA including OpenC2 | The key people can open the OASIS standards in one install |
| A playbook and the record stay apart | CACAO is edited in one project and the incident is written in another | Roaster designs, signs, and verifies CACAO playbooks. SOARCA runs them, including OpenC2. An indicator of behaviour on the incident can drive that playbook. Kestrel observables are copied onto the incident | Platform for Roaster, SOARCA, and Kestrel. OS-Triage for the indicator and the observables | `OS-Triage.md`, Integrations. `OS-Threat-platform.md`, Design playbooks and Run playbooks | The people who support CACAO and Kestrel can see them on one record |
| Internal use has nowhere to sit | Staff use the specification and a separate reference implementation | The same open-source app installs on Mac, Linux, or Windows. You said OASIS is very excited about this tool | Platform install. Company license line | `OS-Threat-Pty-Ltd.md`. OASIS excitement is Confirmed by the user | The people who support the standards can use them on OASIS's own install |

SOARCA is the service that runs CACAO, including OpenC2. In the list of 22 it is its own line, a service without a tab. The profile column for the behaviour indicator is OASIS OCA Indicators of Behaviour, and the STIX column is OASIS STIX 2.1. No license fee. Hosting, implementation, maintenance, and support can still cost money.

## Workflow

The key people support the OASIS standards with OASIS's resources. They run the one app. A record can hold STIX, an indicator of behaviour, and Kestrel observables, and a playbook can be designed and run from the same install.

```mermaid
flowchart TD
  support["Key people at OASIS support the standards, using OASIS's resources"]
  support --> oneApp["They run the one app on OASIS's own machines"]
  oneApp --> seven["The seven OASIS pieces are in that install"]
  seven --> record["A record can hold STIX, the behaviour indicator, and Kestrel observables"]
  record --> playbook["Roaster designs the CACAO playbook and SOARCA runs it, including OpenC2"]
```

## Alternatives

OASIS can keep each standard in its own project and leave integration to implementers.

OpenCTI lists a STIX store. The CACAO row on the comparison page is empty in the sense that OpenCTI lists automation and case management, not CACAO (`OS Threat vs Filigran`, "Features", SOAR row). The page does not list this seven-piece set.

## When an alternative is the better fit

A single reference implementation is the better fit when the task is to publish that one standard, and a combined install is an implementer's job.

Filigran lists 9 NIST CSF categories and OS Threat lists 8, and is about 290 staff against 5 (`OS Threat vs Filigran`, "Reading the counts"; opening). Pricing is not published in the sources. The written comparison is a named set. Your statement that no other app holds the seven is the uniqueness claim for this use case.

## When OS Threat is the better fit

You confirmed that OASIS is very excited, that one app holds the seven OASIS pieces, that no other app does this, and that the same open-source tool integrates the 22. The key people can run that install with OASIS's resources (`OS-Threat-Pty-Ltd.md`).

77% of surveyed professionals want more open standards, and 83% say future interoperability depends on industry standards (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 6, Figure 1, OCP-001 and OCP-002). The authors propose that large customers push vendors past lip service to OASIS work (same report, p. 19, OCP-070, authors' proposed action). That is the demand these key people already serve. It is not a survey of OASIS staff.

## Implementation

OS-Triage persists in TypeDB. TAXII sends the record to ASD, CISA, and GCHQ, and TAXII / MISP shares it with the intel community. You are counting TAXII as OASIS TAXII. Kestrel runs in Jupyter. Roaster designs the playbook. SOARCA runs it, including OpenC2, and has no tab of its own. STIX-Shifter is the platform service you listed as a service without a tab. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster.

No profile sentence records an OASIS agreement or an internal OASIS deployment.

## Benefits

The key people can check three things:

- Which of the seven OASIS pieces the install opens.
- A record that holds STIX together with a Kestrel observable or an indicator of behaviour.
- A CACAO playbook designed in Roaster and run by SOARCA, including OpenC2.

No committee vote or adoption figure is stated in the sources. Excitement is your report of OASIS's reaction, not a measured rate.

## Sources

- `OS-Triage.md`: OASIS STIX 2.1, OASIS OCA Kestrel observables, OASIS OCA Indicators of Behaviour, TAXII.
- `OS-Threat-platform.md`: OASIS CACAO in Roaster, SOARCA including OpenC2, Kestrel and STIX-Shifter.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding. No customer list.
- `OS Threat vs Filigran`, "Features", STIX row and CACAO row. "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001 and OCP-002, p. 6, Figure 1; OCP-070, p. 19, authors' proposed action.
- Confirmed by the user: the key people at OASIS, using OASIS's resources; OASIS is very excited; the seven OASIS pieces in one app and no other app does this; the 22-item list and the only-open-source claim.

## Open questions

The profile writes intel sharing as TAXII / MISP and does not, in that line, label TAXII as OASIS. Your list does.

"No other app" is your confirmation. The competitor pages cover a named set, and that set does not list the seven together.
