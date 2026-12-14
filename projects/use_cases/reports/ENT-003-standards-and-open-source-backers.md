# ENT-003: Enterprises that invest in standards or open source

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 4 -> 80% |

## Audience

Enterprises. The persona is the small group of key people inside the company who already use, support, or fund a standard or an open-source project, and who do that work with the enterprise's resources. The company is who supplies those resources. You named NAB as an example of an enterprise that invests in open-source development. The profiles do not record NAB, or any other company, as a customer.

## Persona

Key people who already sit with OASIS, with MITRE, or with an open-source project the company pays for. Their time, travel, and engineering come from the enterprise. You confirmed OS Threat is the only open-source tool that integrates these 22 standards and standards projects:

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

They install it on a Mac, Linux, or Windows laptop. Pricing is not published in the sources.

## Problem

The company spends people and money on standards and on open source. The results still live in separate projects. The key people can attend the working group, or fund a repository, and still have no single place inside the enterprise where that work is used. Participation that cannot be shown in the company's own tools is hard to keep funding.

Out of scope: a claim that NAB, or any named company, has adopted OS Threat; a price; software-update protection; and mobile-device management. Critical-industry reporting to a national authority is ENT-004. MITRE itself is ENT-005. OASIS itself is ENT-006.

## How OS Threat is used

Items 1–7 sit on the STIX incident or sighting in OS-Triage. Items 8–11 are iframes, and the person copies the objects they want. The Malware MBC navigator is OS Threat's, because MITRE never made one. Items 12–16 and item 22 are tabs on the platform. Attack Workbench and NIST OSCAL are your confirmations. The profiles do not name them. The profile's NIST posture app is CISA CSET, scored ID.RA. Items 17–20 are services. Item 21, OpenC2, is integrated in the CACAO services that SOARCA runs.

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| Funded standards stay outside the company | Each working group has its own tool, and the company's copy is a slide or a fork | One open-source app holds the 22. You said no other open-source tool integrates them | OS-Triage for the record, the iframes, and TAXII. Platform for the tabs and the services | The 22-item list and the only-open-source claim are Confirmed by the user. Homes: `OS-Triage.md`, `OS-Threat-platform.md` | The key people can use, inside the company, the standards they already support |
| The company cannot see what its funding bought | Participation is a name on a roster | The same people run the app on the enterprise's machines and can show a record that uses those standards. Iframe copy is their own step | OS-Triage | `OS-Triage.md`, Iframes. That these key people leverage the enterprise's resources is Confirmed by the user | The enterprise can see the standards in a record its own people produced |
| Open-source work and the company's security work stay apart | The funded project and the security team use different stacks | The app is open source and no cost, and the platform accepts custom scripts in Java, Python, Go, or JS, so the company's engineers can fit it to the work they already fund | Platform | `OS-Threat-Pty-Ltd.md`. `OS-Threat-platform.md`, low-code API flows. NAB as an example of open-source investment is Confirmed by the user | The people who fund the project and the people who use the standard can share one install |

No license fee. Hosting, implementation, maintenance, and support can still cost the enterprise money.

## Workflow

The key people already participate. They bring that participation onto the enterprise's own install. The record is what the company can see. Copying from an iframe stays manual.

```mermaid
flowchart TD
  already["Key people already support a standard or an open-source project, using the enterprise's resources"]
  already --> oneApp["They run the one open-source app on the enterprise's machines"]
  oneApp --> record["They produce a record that uses those standards"]
  record --> show["The enterprise can see the participation in that record"]
```

## Alternatives

The company can keep funding the upstream projects and leave each one in its own repository.

Filigran is the other open-source portfolio in the comparison. OpenCTI lists a STIX store and Attack Navigator. It does not list this 22-item set (`OS Threat vs Filigran`, "Features"). OpenBAS lists the exercise-feedback loop, which OS Threat's page marks as a future opportunity.

## When an alternative is the better fit

A company that only needs a STIX store and Attack Navigator already has that pair on the OpenCTI page, and Filigran is the larger open-source organisation, about 290 staff against OS Threat's 5. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"; opening).

Cost is a top-three purchase consideration for 46% of surveyed professionals, and openness for 16% (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 8, Figure 3, OCP-008). An enterprise can still prefer an existing contract. Pricing for this deployment is not published in the sources.

## When OS Threat is the better fit

You confirmed that the people who matter are the few who already use, support, or fund the standards, with the enterprise's resources, and that this is the only open-source tool that holds the 22. They can run it where the company already works (`OS-Threat-Pty-Ltd.md`).

67% of surveyed professionals define a platform as a multi-vendor open suite integrated through standard APIs (same report, p. 12, Figure 8, OCP-040). The authors' proposed action, which is not a respondent percentage, is that large customers should push vendors past lip service to MITRE, OASIS, and Open Cybersecurity Alliance work (same report, p. 19, OCP-070). 77% want more open standards (same report, p. 6, Figure 1, OCP-001).

## Implementation

The install is Mac, Linux, or Windows. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster. OS-Triage persists in TypeDB. Iframe copy is manual. Roaster designs CACAO playbooks. SOARCA runs them, including OpenC2. Kestrel runs in Jupyter. TAXII sends a record when that is the participation they need to show.

No profile sentence names NAB, a sponsorship, or a working-group seat.

## Benefits

The key people can check three things:

- Which of the 22 the enterprise's own install can open.
- A record they produced with the company's resources.
- That the standard they already support is one of the ones in that record.

No funding total or return is stated in the sources.

## Sources

- `OS-Triage.md` and `OS-Threat-platform.md`: homes for the 22.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding. No customer list.
- `OS Threat vs Filigran`, "Features" and "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, p. 6, Figure 1; OCP-008, p. 8, Figure 3; OCP-040, p. 12, Figure 8; OCP-070, p. 19, authors' proposed action.
- Confirmed by the user: the persona is the small group of key people who already use, support, or fund a standard by leveraging the enterprise's resources; NAB is an example of open-source investment; OS Threat is the only open-source tool that integrates the 22.

## Open questions

NAB is your example of an enterprise that invests in open-source development. It is not a recorded customer.

NIST OSCAL is item 22 and is not named in the profiles. You said there are 3 examples currently and probably more. This draft is the standards-and-open-source line from that list.
