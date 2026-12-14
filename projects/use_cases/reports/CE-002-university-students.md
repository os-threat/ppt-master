# CE-002: University and college students

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 3 -> 60% |

## Audience

Cybersecurity education. The persona is a student at a university or college. The lecturer is CE-001. The university or college, as an organisation, is the enterprise use case ENT-001.

## Persona

University or college student. You said this student has no money and wants to mimic the experts they meet. Those experts work in the standards and projects the lecturer teaches, and in the same kinds of tools working professionals use. You said OS Threat is the only open-source tool that integrates them all, and that students need to reach those tools easily.

Installs OS Threat on their own Mac, Linux, or Windows laptop. The student is a person. Any course fee is paid to the institution. Pricing for OS Threat in a course is not published in the sources.

## Problem

The experts the student meets already move across STIX, the MITRE navigators, hunts, and playbooks. A commercial stack that does the same work has a license fee this student does not have. Separate free projects still leave the student assembling a lab before they can practice. They need the same open-source app the class uses, on their own laptop, so they can repeat what the expert did.

Out of scope: a job offer, a measured salary, a SANS certification, and a claim that practicing in the app makes the student one of those experts. Software-update protection and mobile-device management are out of scope.

## How OS Threat is used

The practice environment is the 22 standards and projects you listed. The same grouping as for the lecturer applies.

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The expert's tools cost money | The student watches a demo, or uses a lab seat they do not control | One open-source app, no license fee, holds the 22 standards and projects. The student installs it on their own laptop | OS-Triage for the record, the iframes, and TAXII. Platform for the tabs and the headless services | `OS-Threat-Pty-Ltd.md`, open source, no cost, install targets. The 22-item list, "no money", and "mimic the experts" are Confirmed by the user | The student can practice without a license fee |
| The expert's work is scattered | Each standard lives in a different project, so the student copies screenshots | The student opens the same standards on one incident or sighting, and in the tabs and services that sit with it. Copying from an iframe is their own step | OS-Triage and the platform | `OS-Triage.md`, dialects and iframes. `OS-Threat-platform.md`, the services with a UI and the headless services. You said this is the only open-source tool that integrates them all | The student can show the same kind of record an expert would build |
| Practice stops when the lab closes | The campus image is wiped, or the seat is booked out | The app remains on the student's laptop. Data can stay in an encrypted local cluster, or in an encrypted cloud on AWS or GCP | Company install and data location | `OS-Threat-Pty-Ltd.md` | The student can continue after class on their own machine |

Items 1–7 are the STIX extensions on the OS-Triage record. Items 8–11 are the iframes, including the OS Threat MBC navigator. Items 12–16 are the tabs, including Attack Workbench, Caldera, and NIST OSCAL. Items 17–20 are the services without a tab. Item 21, OpenC2, is integrated in the CACAO services. The profiles do not name OSCAL or Attack Workbench. Attack Workbench is a platform tab with a UI because you said so. The profile's NIST posture app is CISA CSET.

Hosting, implementation, maintenance, and support can still cost money. No license fee is the part that matches a student with no money. A cloud cluster can still be billed.

## Workflow

The student meets the standards through an expert or a class. They install the one app. They practice on their own laptop. The iframe copy stays theirs to do.

```mermaid
flowchart TD
  meet["Student meets experts who work in these standards"]
  meet --> ownLaptop["Student installs the one open-source app on their own laptop"]
  ownLaptop --> practice["Student practices the same standards on an incident or sighting"]
  practice --> copyStep["Copying objects from an iframe is the student's own step"]
```

## Alternatives

The student can stay with one free upstream project, or use a lab seat the university controls.

OpenCTI is open source and lists a STIX store and Attack Navigator (`OS Threat vs Filigran`, "Features"). That is a real practice environment when the student only needs those two. It does not list this 22-item set. OpenBAS lists the exercise and training loop that OS Threat's page marks as a future opportunity.

## When an alternative is the better fit

One upstream project is the better fit when the student is following a single tutorial for that project.

A university lab image is the better fit when the assessment has to run on a machine the faculty controls. OS Threat does not describe an exam lock-down or a supervised lab image.

Filigran is about 290 staff and lists 9 NIST CSF categories to OS Threat's 8 (`OS Threat vs Filigran`, "Reading the counts"; opening). A course that already teaches OpenCTI or OpenBAS can keep that stack. The ISSA survey is of cybersecurity professionals, not of students, so its percentages are not this persona's buying figures. Pricing for a student licence is not published in the sources.

## When OS Threat is the better fit

You confirmed that the student has no money and wants to mimic the experts they meet, and that this is the only open-source tool that integrates the standards. The app is open source and no cost, and it installs on the student's own laptop (`OS-Threat-Pty-Ltd.md`). The experts in the professional use cases use that same install: a STIX incident or sighting, the navigators, the hunt, and the playbooks.

77% of surveyed professionals want more open standards, and 83% say interoperability depends on them (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 6, Figure 1, OCP-001 and OCP-002). That is why the experts the student meets care about these standards. It is not a survey of students.

## Implementation

The student installs OS Threat on Mac, Linux, or Windows. The incident is in OS-Triage and persists in TypeDB. Iframe copy is manual. Kestrel runs in Jupyter. Roaster designs a playbook and SOARCA runs it, including OpenC2. A local encrypted cluster avoids a cloud bill. A cloud on AWS or GCP can still cost money.

No profile sentence gives the student a certificate, a grade, or a job.

## Benefits

The student can check three things:

- The app on their laptop is the same open-source app the class used.
- Which of the 22 standards or projects they actually practiced.
- A record they built themselves, including any objects they copied from an iframe.

No grade lift or salary figure is stated in the sources.

## Sources

- `OS-Triage.md` and `OS-Threat-platform.md`: the homes named in CE-001.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, laptop install, encrypted cloud or local cluster.
- `OS Threat vs Filigran`, "Features" and "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001 and OCP-002, p. 6, Figure 1.
- Confirmed by the user: students have no money and want to mimic the experts they meet; OS Threat is the only open-source tool that integrates the standards; the 22-item list.

## Open questions

"No money" is your description of this student. It is not an ISSA finding. The survey did not ask students.

NIST OSCAL remains on your list of 22 and is not named in the profiles.
