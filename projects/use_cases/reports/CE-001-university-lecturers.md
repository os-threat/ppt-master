# CE-001: University and college lecturers

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 3 -> 60% |

## Audience

Cybersecurity education. The persona is a cybersecurity lecturer at a university or college. The student is CE-002. The university or college, as an organisation, is the enterprise use case ENT-001.

## Persona

University or college lecturer. Wants to teach with open-source tools students can open themselves. You confirmed academics prefer open-source tools because they are free and can be customised, and that they love cybersecurity standards and projects. You confirmed OS Threat is the only open-source tool that integrates these 22 standards and standards projects:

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

Works on a Mac, Linux, or Windows laptop. Students use the same kind of install. The lecturer is a person. The course, the faculty, and the fee are the institution's.

## Problem

A class that covers several standards usually means several projects: one install for a navigator, another for a playbook editor, another for a hunt library. Students cannot follow that easily. A lab hour is spent on setup. The lecturer needs one open-source app that already holds the standards, so the class can use them and each student can open the same app.

Out of scope: a university enrolment forecast, a published course price, a SANS certification, software-update protection, and mobile-device management. The student who has no money is CE-002. The organisation that wants fee-paying students is ENT-001.

## How OS Threat is used

The lab is the same 22 standards and projects you listed for the information-sharing member.

| # | What the student opens | Where it sits |
| --- | --- | --- |
| 1–7 | OASIS STIX 2.1, OCA Kestrel extensions, OCA CACAO extensions, and the MITRE ATT&CK, ATLAS, D3FEND, and Malware MBC extensions | On the STIX incident or sighting in OS-Triage |
| 8–11 | Attack Navigator, ATLAS Navigator, D3FEND CAD, and the OS Threat Malware MBC Navigator | Iframes. The person copies the objects they want. The MBC navigator is OS Threat's, because MITRE never made one |
| 12–16 | D3FEND knowledge graph, CTID Attack Workbench, CTID Attack Flow, MITRE Caldera, and CACAO Roaster | Apps in a tab on the platform. Attack Workbench is your confirmation. The profile places Attack Flow Builder as an iframe in OS-Triage |
| 17–20 | CACAO SOARCA, Kestrel in Jupyter, STIX-Shifter, and TAXII | Services. SOARCA, Kestrel, and STIX-Shifter are platform services. TAXII sends the OS-Triage record |
| 21 | OASIS OpenC2 | Integrated in the CACAO services. SOARCA executes CACAO, including OpenC2 |
| 22 | NIST OSCAL | An app in a tab. Confirmed by the user. The profiles name CISA CSET as the NIST posture questionnaire, scored ID.RA, and do not name OSCAL |

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The lab is a pile of separate projects | Each standard is taught from its own upstream tool | One open-source app holds the 22 standards and projects above. You said no other open-source tool integrates them all | OS-Triage for the record, the iframes, and TAXII. Platform for the tabs, Kestrel, CACAO Roaster, SOARCA, STIX-Shifter, Caldera, and OpenC2 | The 22-item list and "only open-source tool" are Confirmed by the user. Profile homes: `OS-Triage.md`, dialects and iframes; `OS-Threat-platform.md`, shell, Kestrel, CACAO, Caldera, D3FEND tab | The lecturer can point at several standards in one install |
| Students cannot reach the lab | The tools sit on a staff machine, or each one has its own setup | The same app installs on Mac, Linux, or Windows. It is open source and no cost. The platform can be customised with scripts in Java, Python, Go, or JS | Platform for the install and the scripts. Company line for open source and no cost | `OS-Threat-Pty-Ltd.md`, install targets and license. `OS-Threat-platform.md`, low-code API flows. That students should be able to access the tools easily is Confirmed by the user | A student can open the same app the lecturer used in class |
| A demonstration dies at the iframe | The navigator and the write-up are different tools | The lecturer, or the student, copies selected objects from an iframe into the incident or sighting. That copy is their own step | OS-Triage | `OS-Triage.md`, Iframes | The class can see the chosen objects on one record |

## Workflow

The class needs a lab. The lecturer teaches from one install. Students install the same app. Copying from an iframe stays a manual step. A class need not open all 22.

```mermaid
flowchart TD
  classNeed["A class needs a lab the students can open themselves"]
  classNeed --> teach["Lecturer teaches from the one open-source install"]
  teach --> students["Students install the same app on their own laptops"]
  students --> same["The class uses the same standards on the same kind of record"]
  same --> copyStep["Copying objects from an iframe into the record is the person's own step"]
```

## Alternatives

The lecturer can keep teaching each standard from its own project.

Filigran is the other open-source portfolio in the comparison. It lists a STIX store and one iframe, Attack Navigator. It lists automation and case management, not CACAO. It does not list the MBC readout, the D3FEND CAD tools, or this 22-item set (`OS Threat vs Filigran`, "Features"). OpenBAS does list exercise feedback, team skill building, and post-exercise improvement, which the OS Threat page marks as a future opportunity.

## When an alternative is the better fit

A single upstream project is the better fit when the class only needs that project, such as Attack Navigator or a STIX store. OpenCTI lists both, and it is open source.

OpenBAS is the better fit when the course is the exercise loop: team skill, feedback, and post-exercise improvement. OS Threat's page does not list that loop.

Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran is about 290 staff. OS Threat is 5 staff and pre-funding. A faculty that needs a vendor of that scale has a reason to stay there. Pricing for a university lab is not published in the sources.

Among ISSA members surveyed in late 2021 and early 2022, cost is a top-three purchase consideration for 46%, and openness for 16% (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 8, Figure 3, OCP-008). A faculty buying for a lab can still rank cost and an existing contract ahead of an open-source install. You said this sample covers professional personas. It does not measure university students.

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money.

You confirmed that educators love these standards and projects, that a lecturer wants one integrated open-source lab students can access easily, and that OS Threat is the only open-source tool that integrates them all. Inside the named competitor set, Filigran does not list this combination. 77% of the surveyed professionals want vendors to support more open standards, and 83% say future interoperability depends on industry standards (same report, p. 6, Figure 1, OCP-001 and OCP-002).

## Implementation

OS-Triage persists in TypeDB. The incident holds the extensions. Sightings are a second record. Iframe copy is manual. The MBC navigator is OS Threat's fork of Attack Navigator. D3FEND CAD is the incident iframe. The D3FEND knowledge graph is a platform tab. Attack Workbench is a platform service in a tab with a UI. Roaster designs CACAO playbooks. SOARCA runs them, including OpenC2. Kestrel hunts run in Jupyter. TAXII sends the record. Caldera is a platform service you listed as an app in a tab. NIST OSCAL is on your list of 22. The profiles do not name it.

The install is Mac, Linux, or Windows. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster. No profile sentence describes a campus site licence or a course catalogue.

## Benefits

The lecturer can check three things after a class:

- Which of the 22 standards or projects the class actually opened.
- That a student opened them in the same open-source app, on their own laptop.
- That objects copied from an iframe are on the incident or sighting.

No enrolment lift, time saved, or return is stated in the sources.

## Sources

- `OS-Triage.md`: dialects, iframes, manual copy, TAXII, MBC navigator.
- `OS-Threat-platform.md`: shell with a tab per service that has a UI, Kestrel, CACAO Roaster, SOARCA including OpenC2, Caldera, D3FEND knowledge base, custom scripts.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, Mac, Linux, Windows, 5 staff, pre-funding.
- `OS Threat vs Filigran`, "Features" and "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001 and OCP-002, p. 6, Figure 1; OCP-008, p. 8, Figure 3.
- Confirmed by the user: the 22-item list; educators love these standards; the lecturer wants one integrated open-source lab that students can access easily; OS Threat is the only open-source tool that integrates them all. Attack Workbench, NIST OSCAL, Caldera as an app in a tab, and OpenC2 inside the CACAO services are part of that list.

## Open questions

NIST OSCAL is item 22 on your list. The profiles name CISA CSET, not OSCAL.

You said OS Threat is the only open-source tool that integrates them all. The written comparison covers a named set, and that set does not list the 22 together.
