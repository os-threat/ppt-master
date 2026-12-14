# CE-004: SANS Institute students

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 3 -> 60% |

## Audience

Cybersecurity education. The persona is a SANS student. The SANS lecturer is CE-003. The SANS Institute, as an organisation, is the enterprise use case ENT-002.

## Persona

SANS student, in professional training. You said SANS seeks certifications for its students, and that SANS differs from a university. The university student's "no money" point is CE-002. This persona practices the way working experts practice, and prepares for the certification the Institute seeks across the standards.

Uses OS Threat on a Mac, Linux, or Windows laptop, in class and after class. You said OS Threat is the only open-source tool that integrates the standards, and the only tool needed to teach and certify in them. The profiles describe no SANS certificate. Pricing for OS Threat is not published in the sources.

## Problem

A practitioner can sit through a class that shows many standards and still have nothing to practice on afterwards. Each standard has its own project. The lab image stays in the classroom. They need the same open-source app the lecturer used, on their own laptop, so they can repeat the work and continue while they aim at the Institute's certification.

Out of scope: granting the certificate, a pass mark, a university student's lack of money, and a job outcome. The app does not issue a SANS certificate.

## How OS Threat is used

Practice uses the 22 standards and projects you listed. The incident and its extensions are in OS-Triage. The iframes are there too, and copying objects is the student's own step. The tabs and the headless services are on the platform. OpenC2 runs inside the CACAO services. NIST OSCAL is a tab on your list. The profiles name CISA CSET, not OSCAL.

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| Practice ends when the class ends | The lab image stays on the training network | The same open-source app installs on the student's laptop, with no license fee | Platform install. Company license line | `OS-Threat-Pty-Ltd.md`. That the tools have to be easy for the student to access is Confirmed by the user | The student can practice after the class |
| The class showed many tools and left no single record | Notes and screenshots from each project | The student builds an incident or sighting that holds the standards the class covered, and opens the related tabs and services | OS-Triage and the platform | `OS-Triage.md`. `OS-Threat-platform.md`. The 22-item list is Confirmed by the user | The student can point at one record that matches the class |
| The certification is a pile of separate syllabi | Each standard would need its own practice tool | You said one tool is enough to teach and certify across the standards. The student practices in that tool. The Institute still owns the certificate | The app is the practice environment. The certificate is not an OS Threat feature | Confirmed by the user: SANS seeks certifications, and it is likely they can offer one across all of the standards, with OS Threat as the only tool needed to teach and certify in | The student can see that their practice tool and the standards in the certification are the same set |

No license fee. Hosting, implementation, maintenance, and support can still cost money if the student uses a cloud cluster. A local encrypted cluster stays on their machine.

## Workflow

The practitioner is in professional training. The class uses one app. After class the same app is still on their laptop. The certification they are practicing toward is the Institute's.

```mermaid
flowchart TD
  enrol["Practitioner attends professional training"]
  enrol --> classLab["The class uses one app for the standards"]
  classLab --> after["The same open-source app stays on the student's laptop"]
  after --> aim["Practice is aimed at the certification the Institute seeks"]
```

## Alternatives

The student can practice in whatever lab SANS already provides, and stop when the course ends.

OpenCTI is open source and lists a STIX store and Attack Navigator (`OS Threat vs Filigran`, "Features"). That is enough practice when the course only covers those. OpenBAS lists the exercise-feedback loop, which OS Threat's page marks as a future opportunity. A student whose course is that loop has it on the Filigran page.

## When an alternative is the better fit

The official course lab is the better fit when the assessment is marked only inside that lab, or when the syllabus names a different tool. OS Threat does not describe exam conditions or a proctored image.

One upstream project is the better fit when the course module is only that project. Filigran lists 9 NIST CSF categories to OS Threat's 8 and is a much larger open-source organisation (`OS Threat vs Filigran`, "Reading the counts"; opening). A published SANS tuition figure is not in these sources.

The ISSA cost and openness figures are from cybersecurity professionals, which is the population this student is joining. They are not a measure of SANS students in particular. Cost is a top-three consideration for 46%, openness for 16% (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 8, Figure 3, OCP-008).

## When OS Threat is the better fit

You confirmed that this student is in professional training aimed at a certification across the standards, and that one open-source tool covers that set. They can use it in class and keep it afterwards, with no license fee (`OS-Threat-Pty-Ltd.md`).

77% of surveyed professionals want more open standards, and 83% say interoperability depends on them (same report, p. 6, Figure 1, OCP-001 and OCP-002). That is the professional standard of practice this student is trying to match.

## Implementation

The student installs the app on Mac, Linux, or Windows. OS-Triage holds the incident in TypeDB. Iframe copy is manual. Kestrel runs in Jupyter. Roaster and SOARCA handle CACAO, including OpenC2. The Institute's certificate is outside the app.

No profile sentence issues a credential, records a SANS identification number, or stores an exam result.

## Benefits

The student can check three things:

- The app on their laptop is the one the class used.
- Which of the 22 standards or projects they practiced after class.
- That any certificate they are aiming at is the Institute's, while the practice environment is this app.

No pass rate is stated in the sources.

## Sources

- `OS-Triage.md` and `OS-Threat-platform.md`: homes for the 22-item list.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, laptop install, encrypted local cluster or encrypted cloud.
- `OS Threat vs Filigran`, "Features" and "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001 and OCP-002, p. 6, Figure 1; OCP-008, p. 8, Figure 3.
- Confirmed by the user: SANS students are in professional training aimed at certifications; it is likely the Institute can certify across all of the standards; OS Threat is the only tool needed to teach and certify in them, and the only open-source tool that integrates them; the 22-item list. The university student's "no money" point is not this persona.

## Open questions

The certification is likely, in your words. It is not shown as a current SANS offering in these sources.

NIST OSCAL is item 22 on your list and is not named in the profiles.
