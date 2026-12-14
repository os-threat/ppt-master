# CP-010: SOC personnel

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 1 -> 20% | Level 3 -> 60% |

## Audience

Cybersecurity professionals. The persona is a person working in a security operations centre at one enterprise. You said this seat is basically the same as the incident responder in CP-007.

## Persona

Fights incidents for one employer. Commercial systems are already in place. Those systems may be excellent. You said they are still likely to keep OS Threat on a Mac, Linux, or Windows laptop because it is so useful.

When one of those systems is among the 190 OCSF vendors, OS-Alert can query it and sit on top. From that seat the operator can run automation playbooks, fill posture documents in CISA CSET, or report an incident or a sighting. The commercial software stays. OS Threat does not replace it. The profiles describe no connector to a named commercial product beyond OCSF.

The employer owns the incidents. The SIEM keeps the event detail. ASD, CISA, or GCHQ can receive a report. The intel community can receive a sighting or the same incident.

## Problem

A strong commercial stack already collects, tickets, and displays the enterprise's security activity. The operator can still lack a standards-based playbook runtime, a NIST posture questionnaire, and a STIX incident or sighting that can be sent to a national authority or the intel community. When the existing system speaks OCSF, that gap is not a second integration project. When it does not, OS Threat adds no private connector for it.

## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The commercial system already holds the activity | The operator works in that product | OS Threat stays on the laptop beside it. You said they are still likely to keep it because it is so useful | Platform install | Confirmed by the user. `OS-Threat-Pty-Ltd.md`, install targets | The commercial product is still in use, and OS Threat is on the laptop |
| The existing system is one of the 190 OCSF vendors | A custom integration would be required to reuse its alerts | OS-Alert queries that system for critical OCSF summaries and keeps the summary. The SIEM keeps the detail. A summary can start an incident, a Kestrel hunt, a CACAO playbook, or an existing OS-Scan workflow. Starting is the handoff | OS-Alert | `OS-Threat-Pty-Ltd.md` and `OS-Alert.md`: query and ingest from any of the 190 vendors who support OCSF. The handoffs are in `OS-Alert.md` | The operator can name the summary that started the next job, and the vendor that still holds the events |
| Playbooks and posture documents are missing, or the incident is not reportable | The operator exports notes from the commercial tool | On top of that stack they design CACAO playbooks in Roaster and SOARCA runs them, fill out NIST posture reports in CISA CSET, or report an incident or a sighting from OS-Triage | Platform for Roaster, SOARCA, and CSET. OS-Triage for the incident, the sighting, and the send | `OS-Threat-platform.md`, Design playbooks; Run playbooks; Security posture. `OS-Triage.md`, Sightings; National reporting; Intel sharing. Posture documents, playbooks, and reporting an incident or a sighting, as the work done on top, are Confirmed by the user | The operator can see which of those products performed the step, and that the commercial system was not replaced |

A sighting is composed in OS-Triage. An OCSF summary starts an incident, not a sighting, unless the operator then records the sighting on that record. CSET's posture report is produced from CSET's own standards set. It is not filled in by the OCSF query.

## Workflow

The commercial systems stay in front of the operator. If one of them is an OCSF vendor, OS-Alert plugs on top and can start the next job. Playbooks, posture documents, and a report are choices after that. They are not a required order. The laptop remains useful even when none of those jobs is running, which is your point about great commercial software.

```mermaid
flowchart TD
  soc["SOC operator at one enterprise"]
  soc --> commercial["Existing commercial systems stay in place"]
  commercial --> ocsf["If the system is one of the 190 OCSF vendors, OS-Alert queries it and sits on top"]
  ocsf --> choice["Use OS Threat for the job the commercial system is not doing"]
  choice --> play["Automation playbooks. Roaster designs. SOARCA runs"]
  choice --> posture["Posture documents in CISA CSET"]
  choice --> report["Report an incident or a sighting"]
  soc --> laptop["They are still likely to keep OS Threat on the laptop because it is so useful"]
```

## Alternatives

The operator can stay entirely inside the commercial stack and write any national report or posture notes by hand.

Filigran does not list OCSF summary alerts. OpenCTI has a custom alert model, which is not reported (`OS Threat vs Filigran`, "Features", row "Standards-based - OCSF summary alerts from a SIEM"). CACAO is listed for OS Threat. OpenCTI lists automation and case management, not CACAO (`OS Threat vs all competitors`, "Alerts, playbooks, malware, posture, and simulation", CACAO row). A STIX incident reported to ASD, GCHQ, or CISA is yes for OS-Triage and no for Filigran. A sighting path is listed for both (`OS Threat vs Filigran`, "Features", sighting row and incident row). CSET is yes on the OS Threat platform and no for OpenCTI (`OS Threat vs Filigran`, "Features", row "Critical Industries - NIST posture evaluation").

## When an alternative is the better fit

The commercial software is the better fit when it already supplies the playbooks, the posture documents, and the report the operator needs, and they do not want a STIX incident, a CACAO playbook, or a CSET questionnaire on the laptop.

OpenCTI is the better fit when the work is the threat-intelligence store and a sighting, which that page lists, and an OCSF summary, a CACAO playbook, and a CSET report are not required. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`). An enterprise that already runs that portfolio, or a larger commercial suite, has a reason to stay with it for the jobs it already covers.

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. You confirmed that SOC personnel are still likely to keep it on a laptop even when their commercial software is excellent, and that an OCSF vendor in that stack can be queried directly for the work the commercial product is not doing.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). 46% use SIEM as the integration layer (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 17-18, Figure 14, OCP-060). You said this sample covers every professional persona, so these preferences apply to this operator. The survey did not ask about SOC laptops, and it did not count the 190 OCSF vendors.

On the compared pages, OCSF summaries, CACAO, a reportable STIX incident, and CSET are listed for OS Threat. The matching Filigran cells are no, except the sighting path, which both list.

## Implementation

OS Threat installs on Mac, Linux, or Windows. The operator uses it on a laptop. OS-Alert queries a SIEM that supports OCSF. The company line is any of the 190 vendors on the OCSF contributors list. The alert OS-Alert keeps is a summary. A summary can start an incident in OS-Triage, a Kestrel hunt, a CACAO playbook, or an existing OS-Scan workflow, and only start them. SOARCA runs the playbook. CSET produces the NIST posture report from its own standards set.

OS-Triage sends an incident to ASD, CISA, or GCHQ over TAXII, and can share the incident or a sighting with the intel community over TAXII or MISP. The commercial product is not a profile integration. If it is not one of the 190 OCSF vendors, this use case does not claim a plug.

## Benefits

The operator can check four things on a shift:

- The commercial system is still the system they had, and OS Threat is on the laptop.
- If that system is an OCSF vendor, which summary OS-Alert queried, and which job it started.
- Whether the follow-up was a CACAO playbook SOARCA ran, a CSET posture report, or an OS-Triage incident or sighting.
- If a record was sent, whether it went to a national authority, to the intel community, or both.

You confirmed that usefulness on the laptop is why they keep OS Threat even beside strong commercial software. The sources state no time saved, percentage lift, or return. The survey figures are ISSA members in late 2021 and early 2022. They are not a measure of this workflow.

## Sources

- `OS-Threat-Pty-Ltd.md`: 190 OCSF vendors, https://github.com/ocsf/.github/blob/main/profile/Contributors.md ; open source, no cost; install targets; 5 staff; pre-funding.
- `OS-Alert.md`: OCSF summaries, the four handoffs, the SIEM keeps the detail.
- `OS-Threat-platform.md`: CACAO Roaster, CACAO SOARCA, CISA CSET.
- `OS-Triage.md`: incidents, sightings, TAXII to ASD, CISA, and GCHQ, TAXII or MISP to the intel community.
- `OS Threat vs Filigran`, "Features": OCSF row; incident row; sighting row; CSET row. "Reading the counts".
- `OS Threat vs all competitors`, "Alerts, playbooks, malware, posture, and simulation", CACAO row.
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-040, p. 12, Figure 8; OCP-060, p. 17-18, Figure 14.
- Confirmed by the user: SOC personnel are basically the incident responder in CP-007; they have existing systems; if one is among the 190 OCSF vendors, OS Threat plugs on top for posture documents, automation playbooks, and reporting an incident or a sighting; even with great commercial software they are still likely to keep OS Threat on the laptop because it is so useful; the ISSA preferences apply to this persona.

## Open questions

The OCSF plug is a query for summaries. It does not load a CSET questionnaire from the commercial product, and it does not start a sighting by itself. Posture documents and sightings are separate OS Threat work the operator can do on the same laptop.
