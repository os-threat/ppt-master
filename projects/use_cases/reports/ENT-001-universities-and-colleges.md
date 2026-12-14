# ENT-001: Universities and colleges

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 4 -> 80% |

## Audience

Enterprises. The persona is the organisation, a university or college. The lecturer and the student stay in the education use cases.

## Persona

The organisation: a university or college. Wants fee-paying students on popular courses. You confirmed academic educators love cybersecurity standards and projects, because they can write literature on them and publish it, and that OS Threat is the only open-source tool that integrates them all. In your account, a popular course teaches those standards in tools students can open.

You confirmed OS Threat is the only open-source tool that integrates these 22 standards and standards projects:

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

The organisation chooses the lab and the course. Lecturers teach it. Students enrol and pay the institution. Pricing for OS Threat is not published in the sources. The profiles name no university customer.

## Problem

Students choose courses they believe match the work they will meet outside. A course built on one narrow tool is harder to describe as covering the standards employers and experts already use. A course built on many separate projects is hard to run and hard to put in a handbook. The institution needs one open-source lab that holds those standards, so it can offer the course and students can reach it with no license fee of their own.

Out of scope: an enrolment forecast, a tuition price, a ranking, and a SANS certification. The lecturer is CE-001 and the student is CE-002. This report speaks as the organisation.

## How OS Threat is used

The course lab is the 22 standards and projects you listed. STIX extensions sit on the OS-Triage incident. The navigators are iframes. The knowledge graph, Attack Workbench, Attack Flow, Caldera, CACAO Roaster, and NIST OSCAL are tabs. SOARCA, Kestrel, STIX-Shifter, and TAXII are services. OpenC2 is integrated in the CACAO services.

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| A course covers one tool and looks narrow | The handbook names a single product | One open-source app holds the 22 standards and projects. You said it is the only open-source tool that integrates them all | OS-Triage and the platform, as grouped above | The 22-item list and the only-open-source claim are Confirmed by the user. Homes are in `OS-Triage.md` and `OS-Threat-platform.md` | The course can name the standards it actually opens |
| The lab is too heavy to offer | Each standard is a separate install, licence, and support contract | Students install the same app on Mac, Linux, or Windows. The license fee is none. The platform accepts custom scripts, so a faculty can fit a lab exercise | Platform install and scripts. Company license line | `OS-Threat-Pty-Ltd.md`. `OS-Threat-platform.md`, low-code API flows. That the institution wants fee-paying students on popular courses is Confirmed by the user | The institution can offer the course on one app students can access |
| The course cannot show a finished record | Labs end in screenshots from several tools | A class exercise can finish as an incident or sighting, with objects copied from the iframes. The copy is a manual step | OS-Triage | `OS-Triage.md`, Iframes and the native incident | The institution can point at a record the course produced |

Open source. No license fee. Hosting, implementation, maintenance, and support can still cost the institution money.

## Workflow

The institution decides what a course is built on. The lab has to be something students can access. One app holds the standards. The course is offered on that install.

```mermaid
flowchart TD
  want["The institution wants a popular course for fee-paying students"]
  want --> lab["The lab has to be something students can access easily"]
  lab --> oneApp["One open-source app holds the standards the course teaches"]
  oneApp --> offer["The course is offered on that install"]
```

## Alternatives

The institution can keep a commercial cyber range, or teach Filigran's open-source stack.

OpenCTI lists the STIX store and Attack Navigator. OpenBAS lists adversary emulation and the exercise-feedback loop that OS Threat's page marks as a future opportunity (`OS Threat vs Filigran`, "Features"). A degree that is mainly team exercises and post-exercise improvement has that loop on the Filigran page.

## When an alternative is the better fit

An existing campus contract is the better fit when the faculty already runs a range, the assessment is locked to it, and changing lab images would cost more than the license fee saved. Cost is a top-three purchase consideration for 46% of surveyed professionals, and openness for 16% (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 8, Figure 3, OCP-008). That sample is professionals, not university councils. It still shows cost often outranks openness when a buyer chooses.

OpenBAS is the better fit when the course objective is the training loop behind PR.AT and ID.IM. Filigran lists 9 NIST CSF categories and OS Threat lists 8, and Filigran is about 290 staff against OS Threat's 5 (`OS Threat vs Filigran`, "Reading the counts"; opening). Pricing for an institutional deployment is not published in the sources.

## When OS Threat is the better fit

You confirmed that the institution wants fee-paying students on popular courses, and that this open-source app is the one that integrates the standards students and lecturers care about. The handbook can name one install, and the student can open that same install. The license fee is none (`OS-Threat-Pty-Ltd.md`).

77% of surveyed professionals want more support for open standards (same report, p. 6, Figure 1, OCP-001). A course that teaches those standards is aligned with that professional preference. The survey does not measure applications or tuition.

## Implementation

The institution needs a place to run the app: student laptops, or an encrypted local cluster, or an encrypted cloud on AWS or GCP. OS-Triage persists in TypeDB. Lecturers and students copy iframe objects themselves. NIST OSCAL is on your list and is not in the profiles. CISA CSET is the profile's NIST posture questionnaire.

No profile sentence records a university customer, a prospectus line, or an enrolment result.

## Benefits

The institution can check three things:

- The course handbook names standards the lab can actually open.
- Students can install the same open-source app.
- A class exercise can end as an incident or sighting.

No change in applications, fees, or headcount is stated in the sources.

## Sources

- `OS-Triage.md` and `OS-Threat-platform.md`: homes for the 22-item list.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, data location, 5 staff, pre-funding. No customer list.
- `OS Threat vs Filigran`, "Features" and "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, p. 6, Figure 1; OCP-008, p. 8, Figure 3.
- Confirmed by the user: the institution wants to attract fee-paying students to popular courses; educators love these standards; OS Threat is the only open-source tool that integrates them all; the 22-item list.

## Open questions

Nothing in the sources counts fee-paying students or course popularity. Those remain your reason for this persona.

NIST OSCAL is item 22 on your list and is not named in the profiles.
