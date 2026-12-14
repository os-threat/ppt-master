# CP-011: Cybersecurity analysts

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 3 -> 60% |

## Audience

Cybersecurity professionals. The persona is a cybersecurity analyst. In range of work this seat is almost the same as the security consultant in CP-009. The analyst dabbles across many OS Threat options rather than living in one of them.

## Persona

May touch malware analysis, a scan, a hunt, a forensic-style write-up, a playbook, a posture questionnaire, or an incident, depending on the week. You said they would love OS Threat because of that breadth, including OS-Scan, the rich descriptions, and many other aspects. The breadth is why they are likely to install it on a laptop and use it. You called that the ultimate goal.

Works on a Mac, Linux, or Windows laptop. This draft does not make them a second-level consultant with several customers. The likeness to CP-009 is the spread of options, not the customer book. The employer owns the work.

## Problem

An analyst whose week moves across those jobs otherwise keeps a different product for each one. OS-Scan is one product. A rich incident description is another. The playbook, the hunt, and the posture questionnaire are others again. The laptop does not hold the set. The analyst dabbles, so a single-purpose tool fits the week poorly.


## How OS Threat is used

The analyst does not run every component every week. They dabble. Any of the options may be the one they open. The homes are the homes already used in the earlier use cases. OS-Scan and the rich STIX descriptions are called out because you named them. The other rows are the "many other aspects."

| Work they may dabble in | Home | Where it was described | What the analyst can check |
| --- | --- | --- | --- |
| A scan sequence, a Caldera step, a context graph of the key steps, and a narrative from that graph | OS-Scan, with Caldera on the platform | CP-002 and CP-003. You named OS-Scan again for this persona | Which steps were key, and that lists such as a full URL set stayed inputs |
| A rich, step-by-step STIX description, exported as a narrative and reportable | OS-Triage | CP-005. The narrative export from STIX is Confirmed by the user. You named these rich descriptions again for this persona | The narrative and any sent record came from the same incident |
| Malware views integrated into a fingerprint on that incident | Platform bench and OS-Triage | CP-001 | Which of capa, CAPE v2, and Ghidra ran, and that the fingerprint is on the record |
| A SIEM summary that starts an incident, a hunt, a playbook, or an existing scan | OS-Alert starts it. The next product does the work | CP-003, CP-007, and CP-010. `OS-Alert.md` | Which summary started which job, and that the SIEM still holds the detail |
| A hunt into the remote SIEM | Platform Kestrel and STIX-Shifter | CP-004. `OS-Threat-platform.md` | One hunt language, and the observables now on the incident |
| A CACAO playbook, D3FEND on the incident, a national report, a CSET posture report | Platform for Roaster, SOARCA, the D3FEND knowledge base, and CSET. OS-Triage for the CAD graph and the TAXII send | CP-007 and CP-010 | Which of those the analyst actually used |
| People, assets, tasks, events, impacts, and evidence provenance, when the work is an incident | OS-Triage | CP-006. Tasks, events, impacts, and evidence are in `OS-Triage.md`. Provenance examples are Confirmed by the user | The incident shows the task or event, and where the evidence came from |
| Inbound TAXII and MISP streams, when the dabbling is a hunt led by intel | Not assigned | CP-004. Confirmed by the user as an assumption, not a product-set change | The intel item that prompted the scan, with the interface still assumed |

You confirmed that this breadth is why a cybersecurity analyst would love OS Threat, install it on a laptop, and use it. That install-and-use outcome is the ultimate goal. The same open-source, standards, and integration-platform preferences applied to every professional persona apply here.

## Workflow

The analyst installs OS Threat because the options are all there. In a given week they open the ones that fit the work. OS-Scan and a rich STIX description are two of those doors. The others are the rest of the set. The diagram is that choice. It is not a required order, and it is not a claim that every analyst uses every door.

```mermaid
flowchart TD
  analyst["Cybersecurity analyst"]
  analyst --> install["Install OS Threat on the laptop and use it, because of the breadth of options"]
  install --> scan["OS-Scan. Sequences, Caldera, the context, the narrative"]
  install --> rich["Rich step-by-step STIX descriptions, exported as a narrative and reportable"]
  install --> other["Many other aspects. Malware bench, SIEM summaries, Kestrel, CACAO, D3FEND, CSET"]
```

## Alternatives

The analyst can keep a separate product for each kind of dabbling.

Each earlier use case names the alternative that fits when only that one job is required. OpenCTI is the better fit when the work is the threat-intelligence store and a sighting. OpenBAS is the better fit when the work is a breach-and-attack exercise and the training loop. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). The feature rows in CP-001 through CP-007 record where OS-Scan's context graph, the reportable STIX incident, the malware bench, OCSF summaries, the hunt language, CACAO, CSET, and D3FEND are listed for OS Threat and not for the Filigran cell. Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`).

## When an alternative is the better fit

A single product the analyst already knows is the better fit when the week is only that one job, and the breadth is not what they came for.

Filigran is the better fit when the week needs the jobs that comparison lists for Filigran, and does not need the OS Threat components whose Filigran cells are no.

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. You confirmed that the breadth, including OS-Scan and the rich descriptions, is why this analyst is likely to install OS Threat on a laptop and use it, and that this install-and-use outcome is the ultimate goal.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). You said this sample covers every professional persona, so these preferences apply here. The survey did not ask about cybersecurity analysts installing a laptop tool, and it is not evidence that one analyst will use every component every week.

## Implementation

The install is the same laptop install as the other professional use cases: Mac, Linux, or Windows. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster. The components keep the homes in the table. OS-Scan does not store the incident. OS-Alert does not become the incident or the playbook engine. OS-Triage does not run the malware or the scan. A playbook start is a handoff. SOARCA runs the playbook. Lists in a scan are inputs. Only key steps are collected into the final context. The rich description is the STIX incident: events, impacts, tasks, evidence, and sequence. The narrative export from that description is Confirmed by the user, as in CP-005.

No new component is added for this persona. The ultimate goal you named is adoption: they install it and they use it, because the options are together.

## Benefits

The analyst can check three things:

- OS Threat is installed on the laptop and they have used it.
- Which doors they opened, including whether one of them was OS-Scan and whether one of them was a rich STIX description.
- Which product performed each step they actually took.

You confirmed that the breadth is what makes that install likely. The sources state no time saved, percentage lift, or return.

## Sources

- CP-001 through CP-010, for the component-specific behaviour. This use case does not restate each workflow. CP-009 is the closest pattern.
- `OS-Scan.md`, `OS-Triage.md`, `OS-Alert.md`, `OS-Threat-platform.md`, and `OS-Threat-Pty-Ltd.md`, as cited in those use cases.
- `OS Threat vs Filigran`, "Reading the counts", for the category count and the staff comparison. Feature cells remain the ones cited in CP-001 through CP-007.
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-040, p. 12, Figure 8.
- Confirmed by the user: this analyst is almost the same as the security consultant in the breadth of options; they dabble, including in OS-Scan, the rich descriptions, and many other aspects; they would love OS Threat for that breadth; the breadth is why they are likely to install it on a laptop and use it, and that is the ultimate goal; the ISSA preferences apply to this persona.

## Open questions

This draft does not give the analyst the consultant's book of several customers. If this seat is also second-level support for many companies, that part of CP-009 still needs to be copied across.

"Likely to install and use" is your goal for this persona. It is not a measured adoption rate.
