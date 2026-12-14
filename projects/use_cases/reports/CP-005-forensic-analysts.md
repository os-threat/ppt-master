# CP-005: Forensic analysts

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 3 -> 60% | Level 1 -> 20% |

## Audience

Cybersecurity professionals. The persona is a forensic analyst employed as a contractor.

## Persona

Examines logs and hard disks with tools they already use. They already have favoured tools for collecting and processing data. The OS Threat use case starts when the examination must become an incident report. Works on a Mac, Linux, or Windows laptop.

Uses the agent to build a rich, step-by-step incident description in STIX. That record can be exported as a narrative report, and it can be sent. You confirmed the main use case is reporting analysis done with those other tools. Log analysis and hard-disk analysis are absent from the product profiles. This draft does not add them to the product set.

The employer owns the case. The community and a national authority can receive the STIX record.

## Problem

A forensic examination produces logs, disk findings, and notes. The incident report is then written by hand. That form is hard to send as STIX and hard to hand to a reader who needs a narrative. The analysis tools and the report are separate work.


## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The examination is not yet a report | The analyst works in log-analysis and hard-disk tools, then starts a write-up | The results of that analysis are brought into OS-Triage. The other tools stay the place where the logs and the disk are examined | OS-Triage for the report. The log and disk tools are outside the product set | Confirmed by the user. `OS-Triage.md` does not name log-analysis or hard-disk tools | The analyst can keep those tools and still have one STIX record |
| A step-by-step account is slow to structure | The analyst writes the sequence in a document | The agent builds a rich, step-by-step description in STIX. A STIX incident holds events, impacts, tasks, and evidence, including sequence, and an attack flow of actions, conditions, operators, and assets | OS-Triage | `OS-Triage.md`, Native STIX incident; US DoD STIX incident extension; Attack Flow Builder; Evidence model. The agent building that rich step-by-step description is Confirmed by the user. OS-Triage is agent-native | The analyst can point to the events and the sequence on the incident |
| Readers need both a narrative and a sendable record | The narrative and the official report are two writing jobs | The same STIX description can be exported as a narrative report, and OS-Triage can send the record | OS-Triage | Export as a narrative report is Confirmed by the user. `OS-Triage.md`, National reporting; Intel sharing | The analyst can check that the narrative and the sent record came from the same STIX description |

Evidence on the incident supports analysis of competing hypotheses. The analyst copies framework objects from the navigators into the record. Those copies are manual.

## Workflow

Log analysis and hard-disk analysis happen in the analyst's other tools. OS-Triage does not perform them. The agent then builds the step-by-step STIX description. From that one record the analyst can export a narrative and send the report. Sending is TAXII to ASD, CISA, or GCHQ, or TAXII or MISP to the intel community.

```mermaid
flowchart TD
  other["Log analysis and hard-disk analysis in the analyst's other tools"]
  other --> bring["Results are brought into OS-Triage"]
  bring --> agent["Agent builds a rich step-by-step description in STIX"]
  agent --> record["Incident with events, sequence, tasks, impacts, and evidence"]
  record --> narrative["Export a narrative report"]
  record --> send["Send the STIX record to the community or a national authority"]
```

## Alternatives

The analyst can keep writing the incident report by hand from the log and disk findings.

Filigran lists a STIX threat-intelligence store and a sighting path. Its incident cell is no: a custom incident model, which is not reported (`OS Threat vs Filigran`, "Features", sighting row and incident row). The evidence model for analysis of competing hypotheses is yes for OS-Triage and no for Filigran (`OS Threat vs Filigran`, "Features", row "Evidence model for analysis of competing hypotheses"). The number of STIX dialects is 8 for OS-Triage and 2 for OpenCTI (`OS Threat vs Filigran`, "Features", row "Number of Stix dialects supported").

## When an alternative is the better fit

A hand-written report is the better fit when the reader does not need STIX, a narrative exported from that STIX, or a send to a community or a national authority.

OpenCTI is the better fit when the work is a threat-intelligence store and a sighting, which that page lists, and a STIX incident report is not required. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`).

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. You confirmed that this reporting path is the main use case for a forensic analyst.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). You said this sample covers every professional persona, so these preferences apply to this analyst. The survey did not ask about forensic reporting.

On the compared pages, a STIX incident that can be reported, with an evidence model, is listed for OS-Triage and not for Filigran. The month-12 product is the place the analyst turns other tools' results into that record, exports a narrative, and sends it.

## Implementation

OS Threat installs on Mac, Linux, or Windows. The analyst uses it on a laptop. OS-Triage is agent-native. Persistence is TypeDB. A STIX incident includes events, impacts, tasks, and evidence, the US DoD incident extension, and the OS Threat evidence extension. Attack Flow holds the sequence of actions. The analyst copies navigator objects into the record.

The narrative export from that STIX description is Confirmed by the user. It is not the OS-Scan narrative, which is generated from a context graph. Log-analysis tools and hard-disk tools are Confirmed by the user as what the analyst is interested in, and as the place the analysis happens. They are not in the profiles.

OS-Triage does not run malware, query the SIEM, or scan an attack surface. Those remain the platform bench, OS-Alert, and OS-Scan, if this analyst later uses them. They are not this use case.

## Benefits

The analyst can check three things after an examination:

- The log and disk work stayed in the other tools, and the results are on an OS-Triage incident.
- The incident holds the step-by-step STIX description the agent built, including events and sequence.
- A narrative was exported from that description, and OS-Triage is the product that sent the record, either over TAXII to ASD, CISA, or GCHQ, or over TAXII or MISP to the intel community.

The sources state no time saved, percentage lift, or return.

## Sources

- `OS-Triage.md`: agent-native STIX incident, events, impacts, tasks, evidence, sequence, Attack Flow, national reporting, intel sharing.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding.
- `OS Threat vs Filigran`, "Features": incident row, evidence-model row, dialects row, sighting row. "Reading the counts".
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-040, p. 12, Figure 8.
- Confirmed by the user: forensic analysts are very interested in log-analysis and hard-disk tools; the main use case is reporting the results of analysis done with those other tools; the agent builds a rich step-by-step description in STIX; that description can be exported as a narrative report and also sent; the ISSA preferences apply to this persona; the analyst uses OS Threat on a laptop.

## Open questions

"witho other tools" is read here as "with other tools": the analysis stays in the log and disk tools, and OS Threat reports the results. If you meant "without other tools", the draft has the emphasis backwards.

The profile does not describe a narrative export from a STIX incident. The OS-Scan narrative, confirmed earlier, is generated from a context graph. This export is a separate confirmation.
