# CE-003: SANS Institute lecturers

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 3 -> 60% |

## Audience

Cybersecurity education. The persona is a SANS lecturer. The SANS student is CE-004. The SANS Institute, as an organisation, is the enterprise use case ENT-002. SANS is professional training, distinct from a university degree course.

## Persona

SANS lecturer. Teaches practitioners. SANS seeks certifications for its students. You said it is likely they can offer a certification across all of the standards. In that case OS Threat is the only tool they need to teach and certify in. You confirmed it is the only open-source tool that integrates these 22 standards and standards projects:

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


Teaches from a Mac, Linux, or Windows laptop. The people in the room are practitioners. The certification, if offered, belongs to the Institute. The profiles describe no SANS course and no SANS certificate.

## Problem

A professional class that crosses many standards usually changes tool every hour. Practitioners lose the thread. The lecturer spends the hour on installs. The lecturer needs one open-source app that already holds the standards, so a SANS class can teach them as one lab. The certification decision stays with the Institute.

Out of scope: writing the certification exam, a pass mark, a university degree, and a tuition price. Software-update protection and mobile-device management are out of scope.

## How OS Threat is used

The class lab is the 22 standards and projects you listed. Extensions sit on the OS-Triage incident. Navigators are iframes, and the copy into the record is manual. Tabs cover the D3FEND knowledge graph, Attack Workbench, Attack Flow, Caldera, CACAO Roaster, and NIST OSCAL. SOARCA, Kestrel in Jupyter, STIX-Shifter, and TAXII are services. OpenC2 is integrated in the CACAO services.

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The class changes tool every hour | Each standard is a separate project on the instructor machine | One open-source app holds the 22. You said it is the only open-source tool that integrates them all, and the only tool needed to teach and certify in them | OS-Triage and the platform | The 22-item list and both "only" claims are Confirmed by the user. Homes: `OS-Triage.md`, `OS-Threat-platform.md` | The lecturer can teach several standards from one install |
| Practitioners cannot repeat the exercise | The demo stays on the instructor laptop | The same app installs on Mac, Linux, or Windows, with no license fee | Platform install. Company license line | `OS-Threat-Pty-Ltd.md`. That students should access the tools easily is Confirmed by the user | A practitioner in the class can open the same app |
| The class record and the navigator stay apart | The instructor pastes techniques into a slide | Selected iframe objects are copied onto the incident or sighting. The copy is the lecturer's or the practitioner's own step | OS-Triage | `OS-Triage.md`, Iframes | The class can see a record, not only a navigator |

The certification itself is not a button in the app. You said it is likely the Institute can offer one across these standards. The profiles do not contain that certificate.

## Workflow

A professional class needs one lab. The lecturer teaches from the one install. Practitioners use the same app. The certification stays the Institute's programme.

```mermaid
flowchart TD
  classNeed["A professional class needs one lab for many standards"]
  classNeed --> teach["SANS lecturer teaches from the one open-source install"]
  teach --> room["Practitioners in the class use the same app"]
  room --> institute["The certification stays the Institute's programme"]
```

## Alternatives

The lecturer can keep the current SANS lab, one tool per standard.

OpenCTI is open source and lists a STIX store and Attack Navigator. OpenBAS lists the exercise-feedback and team-skill loop, which OS Threat's page marks as a future opportunity (`OS Threat vs Filigran`, "Features"). A class whose outcome is that loop has it on the Filigran page.

## When an alternative is the better fit

The current SANS lab is the better fit when the course is already written against it, the assessment is locked to it, and the class objective is one upstream project.

OpenBAS is the better fit when the class is team skill and post-exercise improvement. Filigran lists 9 NIST CSF categories to OS Threat's 8 and is about 290 staff against 5 (`OS Threat vs Filigran`, "Reading the counts"; opening). A published SANS course price is not in these sources. Pricing for OS Threat is not published in the sources.

Cost is a top-three consideration for 46% of surveyed professionals, and openness for 16% (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 8, Figure 3, OCP-008). A training provider buying a lab can still prefer an existing contract.

## When OS Threat is the better fit

You confirmed that a SANS lecturer is teaching professional students toward certifications, that the standards belong in one open-source tool, and that this tool is the one that integrates them. The lecturer can run the class from one laptop install, and the practitioners can install the same app (`OS-Threat-Pty-Ltd.md`).

77% of surveyed professionals want more open standards, and 83% say interoperability depends on them (same report, p. 6, Figure 1, OCP-001 and OCP-002). That is the professional audience in the room. It is not a survey of SANS catalogues.

## Implementation

The lecturer's machine and the class machines run Mac, Linux, or Windows. OS-Triage persists in TypeDB. Iframe copy is manual. Roaster designs the playbook. SOARCA runs it, including OpenC2. Kestrel runs in Jupyter. Data can sit in an encrypted local cluster or an encrypted cloud on AWS or GCP.

NIST OSCAL is on your list of 22 and is not named in the profiles. No profile sentence describes a SANS exam, a proctoring setup, or a certificate template.

## Benefits

The lecturer can check three things after a class:

- Which of the 22 the class opened, in the one app.
- That a practitioner in the room could open the same app.
- That the certification, if the Institute offers it, is still the Institute's programme and not a record created by the app on its own.

No pass rate or course-evaluation score is stated in the sources.

## Sources

- `OS-Triage.md` and `OS-Threat-platform.md`: homes for the 22-item list.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding.
- `OS Threat vs Filigran`, "Features" and "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001 and OCP-002, p. 6, Figure 1; OCP-008, p. 8, Figure 3.
- Confirmed by the user: SANS does professional training and seeks certifications; it is likely they can offer a certification across all of the standards; OS Threat would then be the only tool needed to teach and certify in; it is the only open-source tool that integrates them all; the 22-item list.

## Open questions

"Likely" is your word for a future SANS certification. No source here shows that certificate on offer today.

NIST OSCAL is item 22 on your list and is not named in the profiles.
