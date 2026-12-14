# ENT-004: Critical-industry enterprises in the Five Eyes countries

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 3 -> 60% | Level 2 -> 40% |

## Audience

Enterprises. The persona is the small group of key people inside a critical-industry company in a Five Eyes country who prepare the company's posture and its report to a national authority, using the enterprise's systems and authority to send. The company is who owns the assets and the obligation.

## Persona

Key people who already carry the company's side of a national report and of a NIST posture question set. You said this enterprise cares because the platform includes CISA CSET and OS-Triage can prepare a report to a national authority. You also confirmed OS Threat is the only open-source tool that integrates the 22 standards and standards projects listed in ENT-003, including NIST OSCAL and OASIS TAXII.

They work on a Mac, Linux, or Windows laptop, with the enterprise's data. Pricing is not published in the sources. The profiles name no critical-industry customer.

## Problem

A critical-industry company can hold its plant and its IT estate in one organisation and still answer the government from two unrelated tools: a posture questionnaire in one place, and an incident write-up in another. Few key people must answer. They need the posture work and the report in the same open-source app the enterprise runs, and a way to send the incident to the authority that receives it.

Out of scope: a claim that every Five Eyes authority has a connector; software-update protection; mobile-device management; and a mandatory NIST 800-53 filing. CSET is the NIST posture questionnaire, scored ID.RA. The standards-investor case is ENT-003.

## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The posture answer and the incident live apart | The questionnaire is one product and the incident write-up is another | CISA CSET produces the NIST posture report for IT and ICS from its own standards, scored ID.RA. The incident or sighting is a STIX record in the same install. You also listed NIST OSCAL as item 22, an app in a tab | Platform for CSET and for OSCAL. OS-Triage for the incident | `OS-Threat-platform.md`, Security posture. OSCAL as item 22 is Confirmed by the user. The profiles do not name OSCAL | The key people can point at a posture report and an incident in one install |
| The authority needs a record it can take | The company emails a narrative or fills a portal by hand | TAXII sends the incident to ASD, CISA, and GCHQ. You called the setting the Five Eyes countries | OS-Triage | `OS-Triage.md`, National reporting. The Five Eyes setting is Confirmed by the user | The company can see that the record was sent, and to which of those three authorities |
| The same people also need the other standards | Posture and reporting are only part of the 22 | The rest of the 22 are in the same app: the STIX extensions and iframes on OS-Triage, and the tabs and services on the platform, including OpenC2 inside CACAO | OS-Triage and the platform | The 22-item list and the only-open-source claim are Confirmed by the user | The people who report can use the same install for the standards the report refers to |

The profile names three destinations: ASD, CISA, and GCHQ. Your category is the Five Eyes countries. Canada and New Zealand are in that category. The profiles do not name an authority in those two countries.

CSET's own output is the posture report. It does not, by itself, become the STIX incident. The key people bring into the incident what the report needs. Iframe copy is manual. No license fee. Hosting, implementation, maintenance, and support can still cost the enterprise money.

## Workflow

The company has something to tell an authority, or a posture question set to answer. The key people do that work in one install. TAXII carries the incident to ASD, CISA, or GCHQ. CSET holds the posture report.

```mermaid
flowchart TD
  duty["Key people must answer for a critical-industry enterprise"]
  duty --> posture["CISA CSET produces the NIST posture report"]
  duty --> incident["OS-Triage holds the incident or sighting"]
  incident --> send["TAXII sends the incident to ASD, CISA, or GCHQ"]
  posture --> same["Both sit in the one install the enterprise runs"]
  send --> same
```

## Alternatives

The company can keep its current posture tool and its current incident process, and file to the authority by whatever portal that authority already runs.

Filigran's critical-industry cell is no: the source sentence says OpenCTI does not support critical-enterprise reporting (`OS Threat vs Filigran`, "Features", NIST posture row). OpenCTI does list a sighting path. Its incident cell is no.

## When an alternative is the better fit

The authority's own portal is the better fit when that authority will not take a STIX incident over TAXII. The profiles describe a send to ASD, CISA, and GCHQ. They do not describe a send to a Canadian or New Zealand authority.

A company that only needs a threat-intelligence store can stay with OpenCTI, which lists that store. Filigran lists 9 NIST CSF categories and OS Threat lists 8, and Filigran is about 290 staff against 5 (`OS Threat vs Filigran`, "Reading the counts"; opening). Cost is a top-three purchase consideration for 46% of surveyed professionals (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 8, Figure 3, OCP-008). Pricing for a critical-industry deployment is not published in the sources.

## When OS Threat is the better fit

You confirmed that these enterprises care because CSET is in the platform and OS-Triage can prepare a report to a national authority, and that the same open-source app integrates the 22. The key people can run both jobs from the enterprise's install (`OS-Threat-Pty-Ltd.md`, `OS-Threat-platform.md`, `OS-Triage.md`).

84% of surveyed professionals say a product's integration capability is an important procurement criterion, and 83% say future interoperability depends on industry standards (same report, p. 6, Figure 1, OCP-003 and OCP-002).

## Implementation

OS-Triage persists in TypeDB and sends by TAXII to ASD, CISA, and GCHQ. CSET runs as a platform service and writes its own posture report. OSCAL is on your list of 22 and is not in the profiles. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster. The install is Mac, Linux, or Windows.

No profile sentence names a critical-industry customer, a sector list, or a legal duty to report.

## Benefits

The key people can check three things:

- The posture report CSET produced, and the incident OS-Triage holds.
- Which authority received the TAXII send: ASD, CISA, or GCHQ.
- Which of the other standards in the 22 the same install opened for that report.

No count of filings or fines avoided is stated in the sources.

## Sources

- `OS-Triage.md`: national TAXII to ASD, CISA, and GCHQ. The incident and the iframes.
- `OS-Threat-platform.md`: CISA CSET, scored ID.RA, IT and ICS posture report. The other platform services in the 22.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, data location. No customer list.
- `OS Threat vs Filigran`, "Features", NIST posture row, and "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-002 and OCP-003, p. 6, Figure 1; OCP-008, p. 8, Figure 3.
- Confirmed by the user: critical-industry enterprises in the Five Eyes countries; the reason is CSET plus a report to a national authority; the persona is the key people using the enterprise's resources; the 22-item list and the only-open-source claim.

## Open questions

Five Eyes includes Canada and New Zealand. The profiles name TAXII destinations for ASD, CISA, and GCHQ only.

NIST OSCAL is item 22 on your list. The profile's NIST questionnaire is CISA CSET.
