# ENT-002: SANS Institute

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 3 -> 60% |

## Audience

Enterprises. The persona is the organisation, the SANS Institute. The SANS lecturer and the SANS student stay in the education use cases.

## Persona

The organisation: the SANS Institute. Does professional training and seeks certifications for its students. You said it is likely they can offer a certification across all of the standards, and that OS Threat will then be the only tool they need to teach and certify in. You confirmed OS Threat is the only open-source tool that integrates these 22 standards and standards projects:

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

The Institute decides the syllabus and the certificate. Lecturers teach. Students practice. The profiles record no SANS customer and describe no certificate. Pricing is not published in the sources.

## Problem

A certification across many standards is hard to teach and hard to examine when every standard has its own tool. The training organisation then maintains a stack of labs. The certificate describes a set of tools rather than a set of standards. The Institute needs one open-source app that already holds the standards, so a certification can cover that set and the class can use the same app.

Out of scope: writing exam items, a pass mark, proctoring, a university degree, and an enrolment forecast. The app does not award the certificate. The lecturer is CE-003 and the student is CE-004. This report speaks as the organisation.

## How OS Threat is used

The standards in view are the 22 you listed. OS-Triage holds the STIX incident, the extensions, the iframes, and TAXII. The platform holds the tabs and the services: D3FEND knowledge graph, Attack Workbench, Attack Flow, Caldera, CACAO Roaster, NIST OSCAL, plus SOARCA, Kestrel, STIX-Shifter, and OpenC2 inside CACAO. Attack Workbench and NIST OSCAL are your confirmations. The profiles do not name them. The profile's NIST posture app is CISA CSET, scored ID.RA.

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| A certificate across the standards needs many labs | Each standard is a separate project, install, and support line | One open-source app holds the 22. You said no other open-source tool integrates them all, and that this would be the only tool needed to teach and certify in them | OS-Triage and the platform | The 22-item list and both "only" claims are Confirmed by the user. Homes: `OS-Triage.md`, `OS-Threat-platform.md` | The Institute can point at one lab for the whole set |
| Students and lecturers use different tools | The instructor demo and the student lab diverge | The same app installs on Mac, Linux, or Windows, with no license fee, for the lecturer and the student | Platform install. Company license line | `OS-Threat-Pty-Ltd.md` | The teaching tool and the practice tool can be the same app |
| The certificate has nowhere to show the work | Exam evidence is a screenshot from whichever tool last ran | A candidate can produce an incident or sighting, with iframe objects copied in by hand, plus a playbook from Roaster run by SOARCA | OS-Triage for the record. Platform for Roaster and SOARCA | `OS-Triage.md`, incident and iframes. `OS-Threat-platform.md`, CACAO. That a certification across the standards is likely is Confirmed by the user | The Institute can ask for a record from the same app it teaches |

The certificate remains the Institute's document. OS Threat contains no exam engine. Open source. No license fee. Hosting, implementation, maintenance, and support can still cost a training organisation money.

## Workflow

The Institute wants certifications for its students. A certification across the standards needs one place those standards are used. One app holds them. You said it is likely they can certify across the set, with this as the tool they teach and certify in.

```mermaid
flowchart TD
  seek["SANS seeks certifications for its students"]
  seek --> span["A certification across the standards needs one place those standards are used"]
  span --> oneApp["One open-source app holds the standards"]
  oneApp --> likely["The Institute can teach and certify in that app"]
```

## Alternatives

The Institute can keep certifying against the labs it already runs.

Filigran is the other open-source portfolio in the comparison. OpenCTI lists a STIX store and Attack Navigator. OpenBAS lists exercise feedback, team skill building, and post-exercise improvement, which OS Threat's page marks as a future opportunity (`OS Threat vs Filigran`, "Features"). A certification whose outcome is that training loop has the loop on the Filigran page. Filigran does not list the 22-item set.

## When an alternative is the better fit

An existing SANS certification is the better fit when the syllabus, the lab, and the exam are already written, and changing them would break a credential practitioners already hold. Nothing in these sources describes that current catalogue.

OpenBAS is the better fit when the credential is team skill and post-exercise improvement. Filigran lists 9 NIST CSF categories and OS Threat lists 8, with about 290 staff against 5 (`OS Threat vs Filigran`, "Reading the counts"; opening). A buyer at that scale may want the larger organisation. Cost is a top-three purchase consideration for 46% of surveyed professionals, and openness for 16% (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 8, Figure 3, OCP-008). Pricing for a SANS-wide deployment is not published in the sources.

## When OS Threat is the better fit

You confirmed that the Institute seeks certifications, that a certification across all of these standards is likely, and that OS Threat would then be the only tool needed to teach and certify in them. The app is open source and no cost, and the same install serves the lecturer and the student (`OS-Threat-Pty-Ltd.md`).

77% of surveyed professionals want vendors to support more open standards, and 83% say future interoperability depends on industry standards (same report, p. 6, Figure 1, OCP-001 and OCP-002). A professional certification built on those standards matches that preference. The survey does not mention SANS.

## Implementation

The Institute would run the app on class machines and on student laptops, or on an encrypted local cluster, or on an encrypted cloud on AWS or GCP. OS-Triage persists in TypeDB. Iframe copy is manual. The certificate, the exam items, and the pass mark stay outside the product.

No profile sentence records a SANS agreement, a credential schema, or a proctoring integration.

## Benefits

The Institute can check three things:

- One app opens the standards the certification would cover.
- Lecturers and students can use that same app.
- A candidate can bring back an incident or sighting from that app, while the certificate itself remains the Institute's.

No pass rate, course count, or revenue figure is stated in the sources. "Likely" is not a launched certificate.

## Sources

- `OS-Triage.md` and `OS-Threat-platform.md`: homes for the 22-item list.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, data location, 5 staff, pre-funding. No customer list.
- `OS Threat vs Filigran`, "Features" and "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001 and OCP-002, p. 6, Figure 1; OCP-008, p. 8, Figure 3.
- Confirmed by the user: SANS does professional training and seeks certifications; it is likely they can offer a certification across all of the standards; OS Threat will then be the only tool they need to teach and certify in; it is the only open-source tool that integrates them all; the 22-item list.

## Open questions

The certification is your likelihood, not a certificate named in the profiles or in the competitor pages.

NIST OSCAL is item 22 on your list and is not named in the profiles. The profile's NIST questionnaire is CISA CSET.
