# CP-007: Incident responders

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 3 -> 60% | Level 2 -> 40% |

## Audience

Cybersecurity professionals. The persona is an incident responder employed by one enterprise. They fight incidents inside that enterprise. They are not the multi-company CSIRT member in CP-006.

## Persona

Incident responder for one enterprise. Moves from incident to incident for that employer. Many enterprises already run their own incident-management software. ServiceNow is one example. OS Threat does not replace it.

Keeps OS Threat on a Mac, Linux, or Windows laptop. Four situations still come up:

- Some enterprises have only a SIEM and endpoint detection and response. For those, OS Threat is the SOAR they use: CACAO playbooks designed in Roaster and run by SOARCA.
- Many do not have easy access to MITRE D3FEND. The CAD graph is on the incident. The knowledge base and navigator are a platform tab.
- Many want the laptop install so they can report the incident to a national authority.
- They want to fill out some of the simpler NIST reports in CISA CSET.

The employer owns the incidents. ASD, CISA, or GCHQ can receive a report. The SIEM, the endpoint suite, and the enterprise's own incident-management software stay in place.

## Problem

An enterprise responder can open the incident in the software the enterprise already runs and still lack the next step. Where the stack is a SIEM and an endpoint suite, there is no playbook runtime. D3FEND is not on the incident. The national report is a separate writing job. A NIST posture questionnaire is another product, when one is available. That existing software records that an incident happened. It does not do those four jobs.


## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The incident is already tracked, and the response steps are not | The responder works the incident in the enterprise's own incident-management software | That software stays. Where the enterprise has SIEM and EDR and no SOAR, the responder designs a CACAO playbook in Roaster and SOARCA runs it. An OCSF summary can start that playbook. Starting is a handoff | Platform for Roaster and SOARCA. OS-Alert only starts it | `OS-Threat-platform.md`, Design playbooks; Run playbooks. `OS-Alert.md`, Start a playbook. The SIEM-and-EDR situation, and that OS Threat is the useful SOAR there, are Confirmed by the user. That many enterprises already have their own incident-management software is Confirmed by the user | The responder can see that SOARCA ran the playbook, and that the existing software still holds the incident |
| D3FEND is hard to reach during the incident | A browser tab, if the responder can get to it | The D3FEND CAD graph is an iframe on the OS-Triage incident. The knowledge base and navigator are their own platform tab | OS-Triage for the CAD graph; platform for the knowledge base and navigator | `OS-Triage.md`, D3FEND CAD. `OS-Threat-platform.md`, Defence knowledge. That many responders lack easy access otherwise is Confirmed by the user | The responder can see the defence graph on the incident they are fighting |
| The national report is written later, somewhere else | The responder leaves the scene and writes the report afterwards | From the laptop, OS-Triage sends the incident to ASD, CISA, or GCHQ over TAXII | OS-Triage | `OS-Triage.md`, National reporting. That they keep OS Threat on the laptop for this send is Confirmed by the user | The responder can check that OS-Triage sent the record, and which authority received it |
| A short NIST posture report is a separate exercise | The questionnaire lives in another tool, or is not done | The responder fills out NIST posture reports in CISA CSET. CSET steps through IT and ICS posture and produces the report from its own standards set. You called these the simpler NIST reports | Platform | `OS-Threat-platform.md`, Security posture. "Simpler NIST reports" is Confirmed by the user | The responder can point to the CSET posture report |

These four are situations that may occur. They are not a required sequence. The enterprise's own incident-management software is not one of the four.

## Workflow

The responder is already fighting an incident for their enterprise. Their own incident-management software may already hold it. OS Threat is the laptop beside that software. The responder uses the jobs the incident needs. A playbook start from an alert does not itself run the playbook. SOARCA runs it. CSET's report is a posture report, not the incident.

```mermaid
flowchart TD
  fight["Enterprise responder fighting an incident"]
  fight --> tracker["The enterprise's own incident-management software may already hold the incident. ServiceNow is only an example"]
  fight --> choice["Use the OS Threat jobs this incident needs"]
  choice --> soar["SIEM and EDR only. Design a CACAO playbook. SOARCA runs it"]
  choice --> defend["Use D3FEND. CAD graph on the incident. Knowledge base on its own tab"]
  choice --> send["From the laptop, send the incident to a national authority"]
  choice --> cset["Fill out NIST posture reports in CISA CSET"]
```

## Alternatives

The responder can stay in the enterprise's incident-management software, the SIEM, and the endpoint suite, and write the national report and any NIST notes by hand.

Filigran lists automation and case management, not CACAO (`OS Threat vs all competitors`, "Alerts, playbooks, malware, posture, and simulation", CACAO row). The D3FEND CAD graph is yes for OS Threat. The Filigran note says OpenCTI can connect to MITRE D3FEND and does not use its tools directly (`OS Threat vs Filigran`, "Features", row "Defence graph for one incident (D3FEND CAD)"). A STIX incident reported to ASD, GCHQ, or CISA is yes for OS-Triage and no for Filigran (`OS Threat vs Filigran`, "Features", incident row). CSET is yes on the OS Threat platform and no for OpenCTI (`OS Threat vs Filigran`, "Features", row "Critical Industries - NIST posture evaluation").

## When an alternative is the better fit

The enterprise's own incident-management software is the better fit when the enterprise only needs that record of the incident and does not need CACAO, D3FEND on the incident, a TAXII report to a national authority, or a CSET posture report.

OpenCTI is the better fit when the work is the threat-intelligence store and a sighting, which that page lists. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`). An enterprise that already standardised on that portfolio has a reason to stay.

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. You confirmed that responders in the four situations above still want it on a laptop beside the incident-management software they already have.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). You said this sample covers every professional persona, so these preferences apply to this responder.

Endpoint protection platforms are deployed at 56%, and the authors say a typical EPP combines next-generation antivirus and endpoint detection and response (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 13, Figure 9, OCP-042). 46% use SIEM as the integration layer (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 17-18, Figure 14, OCP-060). 29% use SOAR to put tool output into runbooks or workflows (same citation, OCP-061). The survey does not print a share who have only a SIEM and EDR. You said some enterprises are in that position, and that OS Threat is then the useful SOAR. The survey did not ask about D3FEND access, laptop reporting, or CSET.

On the compared pages, CACAO, the D3FEND CAD graph, a reportable STIX incident, and CSET are listed for OS Threat. The matching Filigran cells are no, with the D3FEND note that OpenCTI can connect to the framework and does not use its tools directly.

## Implementation

OS Threat installs on Mac, Linux, or Windows. The responder uses it on a laptop while firefighting. Roaster designs, edits, signs, and verifies CACAO playbooks. SOARCA executes them, including OpenC2, and has no UI of its own. OS-Alert can start a playbook from an OCSF summary. The SIEM keeps the event detail.

The D3FEND CAD graph is copied into the OS-Triage incident from its iframe. The navigator and knowledge base stay on the platform tab. CSET produces the NIST posture report from its own standards set and is scored ID.RA. OS-Triage sends the incident over TAXII to ASD, CISA, or GCHQ.

No profile names an enterprise incident-management product. ServiceNow is your example, not a listed integration. That software remains theirs. OS Threat does not replace it.

## Benefits

The responder can check which of these happened on a given incident:

- The incident stayed in the enterprise's own incident-management software, and any playbook that ran was a CACAO playbook SOARCA executed.
- The D3FEND CAD graph is on the incident, or the knowledge base was used from its own tab.
- OS-Triage sent the record to ASD, CISA, or GCHQ from the laptop.
- A CSET posture report exists, produced by CSET.

You confirmed that these are reasons to keep OS Threat on the laptop even when the enterprise already has incident-management software. The sources state no time saved, percentage lift, or return. The survey figures are ISSA members in late 2021 and early 2022. They are not a measure of this workflow.

## Sources

- `OS-Threat-platform.md`: CACAO Roaster, CACAO SOARCA, CISA CSET, D3FEND knowledge base and navigator.
- `OS-Triage.md`: D3FEND CAD iframe; TAXII to ASD, CISA, and GCHQ.
- `OS-Alert.md`: a summary can start a playbook; the SIEM keeps the detail.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding.
- `OS Threat vs Filigran`, "Features": CACAO is covered from the all-competitors row cited below; D3FEND CAD row; incident row; CSET row. "Reading the counts".
- `OS Threat vs all competitors`, "Alerts, playbooks, malware, posture, and simulation", CACAO row.
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-040, p. 12, Figure 8; OCP-042, p. 13, Figure 9; OCP-060 and OCP-061, p. 17-18, Figure 14.
- Confirmed by the user: this responder works for one enterprise and fights incidents there, unlike the multi-company CSIRT; many enterprises already have their own incident-management software, and ServiceNow is only an example; some enterprises have only SIEM and EDR, and OS Threat is then the useful SOAR; many lack easy access to D3FEND; many want OS Threat on a laptop so they can report to a national authority; they want to fill out some of the simpler NIST reports in CISA CSET; the ISSA preferences apply to this persona.

## Open questions

The survey does not print a percentage who have only a SIEM and EDR. EPP deployment, the SIEM integration layer, and SOAR use are three separate figures. This draft does not add them together.

"Simpler NIST reports" is your description of the CSET work. The profile calls CSET's output the NIST posture report from CSET's own standards set. It does not say "simpler," and it does not say CSET is mandatory compliance reporting.
