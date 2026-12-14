# CP-009: Security consultants

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 4 -> 80% |

## Audience

Cybersecurity professionals. The persona is a security consultant. The job is second-level support for more than one customer company. It is the union of the roles in CP-001 through CP-008.

## Persona

Supports several customers, as a CSIRT member or a managed-service responder does. Before an engagement, each customer's assets, people, and STIX objects can already be on the laptop. Each customer has its own incidents. During an incident, can link people, assets, identities, emails, and user accounts, and can record tasks, events, impacts, and evidence provenance.

The range is wider than that seat. One engagement may need any component already described for malware analysis, pen testing, research, threat hunting, forensic reporting, CSIRT case handling, enterprise incident response, or managed-service reporting.

Works on a Mac, Linux, or Windows laptop. The consultancy is the employer. Each customer owns its own environment and its own incidents.

## Problem

A consultant who covers many customers and many kinds of work otherwise carries a different tool for each kind. Malware, a pen test, a hunt, a forensic write-up, a playbook, a posture questionnaire, and the incident for that customer do not share one record. A new customer means assembling that customer's people and assets again. The options exist in separate products. The consultant cannot count on all of them being on the laptop.


## How OS Threat is used

The consultant does not run every component on every engagement. Any of them may be the one the engagement needs. The homes below are the homes already used in the earlier use cases.

| Work the engagement may need | Home | Where it was described | What the consultant can check |
| --- | --- | --- | --- |
| A customer's environment and incident, with people, assets, identities, emails, user accounts, tasks, events, impacts, and evidence provenance | OS-Triage | CP-006 and CP-008. Preload and multi-customer split are Confirmed by the user. Tasks, events, impacts, and evidence are in `OS-Triage.md` | This customer's objects are on this customer's incident, and another customer's are not |
| Malware views integrated into a fingerprint on that incident | Platform bench and OS-Triage | CP-001 | Which of capa, CAPE v2, and Ghidra ran, and that the fingerprint is on the record |
| A scan sequence, a Caldera step, a context graph of the key steps, and a narrative from that graph | OS-Scan, with Caldera on the platform | CP-002 and CP-003 | Which steps were key, and that lists such as a full URL set stayed inputs |
| A SIEM summary that starts an incident, a hunt, a playbook, or an existing scan | OS-Alert starts it. The next product does the work | CP-003 and CP-007. `OS-Alert.md` | Which summary started which job, and that the SIEM still holds the detail |
| A hunt into the remote SIEM | Platform Kestrel and STIX-Shifter. Observables can be copied onto the incident | CP-004. `OS-Threat-platform.md` | One hunt language, and the observables now on the incident |
| A step-by-step STIX description exported as a narrative, and sent | OS-Triage | CP-005. The narrative export from STIX is Confirmed by the user | The narrative and the sent record came from the same incident |
| A CACAO playbook, D3FEND on the incident, a national report, a CSET posture report | Platform for Roaster, SOARCA, the D3FEND knowledge base, and CSET. OS-Triage for the CAD graph and the TAXII send | CP-007 | Which of those four the engagement actually used |
| Inbound TAXII and MISP streams, when the work is a hunt led by intel | Not assigned | CP-004. Confirmed by the user as an assumption, not a product-set change | The intel item that prompted the scan, with the interface still assumed |

You confirmed that a security consultant would be attracted by all of these options. The attraction includes the preferences already applied to every professional persona: open source, standards, and an integration platform.

## Workflow

The consultant picks the customer first. That customer's environment and incidents are the ones in play. From there the engagement uses whichever components it needs. The diagram is that choice. It is not a required order.

```mermaid
flowchart TD
  seat["Security consultant. Second-level. Several customer companies"]
  seat --> customer["Choose the customer. Their assets, people, and incidents are already separate"]
  customer --> any["Use whichever OS Threat components this engagement needs"]
  any --> triage["OS-Triage. The incident, the links, the tasks, the evidence, the report"]
  any --> scan["OS-Scan. Sequences, Caldera, the context, the narrative"]
  any --> alert["OS-Alert. A SIEM summary that starts the next job"]
  any --> bench["Platform. Malware bench, Kestrel, CACAO, D3FEND, CSET"]
```

## Alternatives

The consultant can keep a separate product for each kind of work, and a separate file for each customer.

Each earlier use case names the alternative that fits when only that one job is required. OpenCTI is the better fit when the work is the threat-intelligence store and a sighting. OpenBAS is the better fit when the work is a breach-and-attack exercise and the training loop. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). The feature rows in CP-001 through CP-007 record where the malware bench, the CLI context graph, OCSF summaries, the hunt language, CACAO, CSET, D3FEND, and a reportable STIX incident are listed for OS Threat and not for the Filigran cell. Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`).

## When an alternative is the better fit

A single product the customer already runs is the better fit when the engagement is only that one job, and the consultant does not need the other components or a separate incident per customer on the same laptop.

Filigran is the better fit when the engagement needs the jobs that comparison lists for Filigran, and does not need the OS Threat components whose Filigran cells are no.

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. You confirmed that this consultant, because the job can call on any of the earlier roles, would be attracted by all of the options on one laptop, with each customer's incidents kept apart.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). You said this sample covers every professional persona, so these preferences apply here. The survey did not ask about security consultants, and it is not evidence that one person will use every component on every engagement.

## Implementation

The install is the same laptop install as the other professional use cases: Mac, Linux, or Windows. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster. The components keep the homes in the table. OS-Alert does not become the incident or the playbook engine. OS-Scan does not store the incident. OS-Triage does not run the malware or the scan. A playbook start is a handoff. SOARCA runs the playbook. CSET's output is the NIST posture report from its own standards set, scored ID.RA, not a mandatory compliance claim.

The multi-customer preload, the union of the roles, and the attraction to all of the options are Confirmed by the user. They do not add a component the earlier use cases did not already name.

## Benefits

The consultant can check three things after an engagement:

- Which customer was in play, and that another customer's assets, people, and incidents stayed off that record.
- Which components were actually used, and which product performed each step.
- Whether the result the customer received was an incident, a narrative, a posture report, a sent national report, or more than one of those, each from the component that owns it.

You confirmed that the width of that list is why this consultant would be attracted to OS Threat. The sources state no time saved, percentage lift, or return.

## Sources

- CP-001 through CP-008, for the role-specific behaviour. This use case does not restate each workflow.
- `OS-Triage.md`, `OS-Scan.md`, `OS-Alert.md`, `OS-Threat-platform.md`, and `OS-Threat-Pty-Ltd.md`, as cited in those use cases.
- `OS Threat vs Filigran`, "Reading the counts", for the category count and the staff comparison. Feature cells remain the ones cited in CP-001 through CP-007.
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-040, p. 12, Figure 8.
- Confirmed by the user: the consultant is second-level support for multiple customers, each with assets, people, and incidents; the job may use any previously described OS Threat component; the consultant is the union of the previous roles and would be attracted by all of the options; the ISSA preferences apply to this persona.

## Open questions

"Any" means the engagement may need a given component. It does not mean every engagement uses every component.

The inbound intel interface remains the holding assumption from CP-004. A consultant who hunts from intel is using that assumption, not a new product.
