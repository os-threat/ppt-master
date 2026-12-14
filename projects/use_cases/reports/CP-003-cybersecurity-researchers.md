# CP-003: Cybersecurity researchers

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 4 -> 80% |

## Audience

Cybersecurity professionals. The persona is a cybersecurity researcher employed by a company.

## Persona

Broader than the malware analyst in CP-001 and the pen tester in CP-002. Those two jobs are things this researcher may do. They are not the whole role. Works on a Mac, Linux, or Windows laptop. Many researchers here have a SIEM and endpoint detection and response, and little of a wider detection platform. One person on a much larger cybersecurity team. That person deep-dives whatever comes up.

Their job can include any of the following:

- Malware analysis, using one or more of the three views, and integrating the results into a threat fingerprint.
- Pen testing their own site, or a custom setup, with the same OS-Scan choice as CP-002: one command, or an iterative refinement with the agent and the interface.
- Taking critical alerts in from the SIEM as OCSF summaries.
- Researching how a system works, adding a new scanning tool, and onboarding a custom CLI scanning system of their own. They test it, then send a narrative report generated from the semantics in the context graph.
- Creating incidents and sightings from the results, and reporting them.
- Designing their own remediation playbooks, connecting behaviours to those playbooks, and reporting the whole record in STIX.

Adopts the platform because it is free and because it is an open, standards-based integration platform, the preference the survey records for cybersecurity professionals generally. The employer owns the work. The community and a national authority can receive the STIX record.

## Problem

A researcher with a SIEM and an endpoint suite can see alerts and endpoint activity. The work then splits. Malware analysis, a pen test, a custom scanner, a fingerprint, a playbook, and the report each live in a different tool. The SIEM keeps the event detail. That stack does not turn the research into a STIX incident or sighting that carries a fingerprint and a remediation playbook.

## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The researcher may need a malware fingerprint | Malware work stays in a lab notebook or a single disassembler | One or more of the capa, CAPE v2, and Ghidra views. The ATT&CK TTPs and Malware MBC from the views that ran are integrated into a fingerprint on a STIX record | Platform for the bench; OS-Triage for the record | `OS-Threat-platform.md`, Analysis Bench. The three views, capa as ATT&CK TTPs only, and the fingerprint are Confirmed by the user in CP-001, and you included malware in this role | The researcher can see which views were combined on the incident or sighting |
| The researcher may pen test their own site, or a custom setup | A separate scanner, or a hand-run set of CLI tools | OS-Scan, including any CLI app and any Caldera test. The researcher can issue one command, or refine the workflow with the agent and the interface, until they have the information they need. Only key steps enter the final context | OS-Scan; platform for Caldera | `OS-Scan.md`, DSL scan sequences; Semantic subgraphs. The own-site or custom setup, and the one-command or refine choice, are Confirmed by the user | The researcher can point to the final context, and to the lists that were only inputs |
| Alerts stay in the SIEM | The researcher reads the SIEM console | OS-Alert queries the SIEM for critical alerts and keeps the OCSF summary. The summary can start an incident, a Kestrel hunt, a CACAO playbook, or an existing OS-Scan workflow | OS-Alert starts the job. The next product does the work | `OS-Alert.md`, Query OCSF alerts; the four handoffs. OS-Alert is not a SIEM | The researcher can name which summary started which job, and the SIEM still holds the event detail |
| A custom scanner never becomes a report | The researcher writes their own scripts and a separate write-up | They onboard their own CLI app into the OS-Scan catalogue, test it, and the agent writes a narrative report from the context graph | OS-Scan | `OS-Scan.md`, CLI catalogue: adding another CLI app is how the catalogue grows. The onboarding, the test, and the narrative report from the semantics are Confirmed by the user | The researcher can send the narrative report and show the context it came from |
| Results are not a reportable STIX record | Findings are pasted into email or a ticket | The researcher creates an incident or a sighting, copies navigator objects into it, connects behaviours to a playbook they designed, and sends the record | OS-Triage for the record and the send; platform for designing and running the playbook | `OS-Triage.md`, Sightings; National reporting; Intel sharing; Indicators of Behaviour. `OS-Threat-platform.md`, Design playbooks; Run playbooks. Designing their own remediation playbooks, and reporting the connected behaviours in STIX, are Confirmed by the user | The same STIX record can be sent to the intel community or to ASD, CISA, or GCHQ |

The playbook link is the one already in the profile. An indicator of behaviour on the incident can drive a CACAO playbook that SOARCA runs. The researcher designs that playbook in Roaster. Starting a playbook from an alert is only a handoff. SOARCA runs it.

## Workflow

The researcher picks the work the question needs. Malware, a pen test, a SIEM summary, and a custom scanner are optional entries, not a fixed order. Pen testing follows CP-002: one command, or refinement with the agent and the interface, entirely up to the researcher. A fingerprint and a playbook are optional products of that work. The incident or sighting is the STIX record. OS-Alert does not become that record. OS-Scan does not become that record. The narrative scan report is separate from the STIX send.

```mermaid
flowchart TD
  role["Cybersecurity researcher"]
  role --> malware["Malware analysis, when the question needs it"]
  role --> pentest["Pen test of their own site, or a custom setup"]
  role --> alerts["Take critical alert summaries from the SIEM"]
  role --> custom["Onboard and test a custom CLI scanning system"]
  malware --> finger["Threat fingerprint on the STIX record"]
  pentest --> context["Final scan context, key steps only"]
  custom --> narrative["Narrative report from the context graph"]
  alerts --> next["Summary starts an incident, a hunt, a playbook, or an existing scan"]
  finger --> play["Researcher designs a remediation playbook and connects behaviours to it"]
  context --> record["Incident or sighting"]
  narrative --> record
  next --> record
  play --> record
  record --> send["Report the STIX record to the community or a national authority"]
```

## Alternatives

The researcher can stay in the SIEM and the endpoint suite and write findings up by hand.

They can keep malware tools, a pen-test kit, and a playbook product as separate installs.

Filigran is the other open-source portfolio. OpenCTI lists a STIX threat-intelligence store and a sighting path. Its incident cell is no (`OS Threat vs Filigran`, "Features", sighting row and incident row). The malware-analysis cell is no for Filigran and yes for OS Threat (`OS Threat vs Filigran`, "Features", row "Standards-based - Malware analysis, read out as ATT&CK and MBC"). OCSF summary alerts are yes for OS-Alert and no for Filigran (`OS Threat vs Filigran`, "Features", row "Standards-based - OCSF summary alerts from a SIEM"). CACAO is listed for OS Threat. OpenCTI lists automation and case management, not CACAO (`OS Threat vs all competitors`, "Alerts, playbooks, malware, posture, and simulation", CACAO row). Automated pen-testing is yes for both OS Threat and Filigran (`OS Threat vs all competitors`, "Attack-surface scanning", row "Automated Pen-Testing"). OSINT collection into one context graph, including a CLI catalogue, is yes for OS-Scan and no for Filigran (`OS Threat vs Filigran`, "Features", OSINT collection row).

## When an alternative is the better fit

The SIEM and the endpoint suite are the better fit when the researcher only needs those consoles and does not need a STIX incident, a fingerprint, a custom CLI catalogue, or a CACAO playbook.

OpenCTI is the better fit when the work is a threat-intelligence store and a sighting, which that page lists. OpenBAS is the better fit when the work is a breach-and-attack exercise and the training loop. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`).

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster. You confirmed that this researcher will be keen on the free platform.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). Authors' implication: customers want industry cooperation as open standards (p. 4 and p. 6, OCP-090, author implication; p. 12, Figure 8, OCP-096, author implication). You said this sample covers every professional persona, so these preferences apply to this researcher.

Two further figures are the ones the report prints for the stack you described. Endpoint protection platforms are deployed at 56%. The authors say a typical EPP combines next-generation antivirus and endpoint detection and response (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 13, Figure 9, OCP-042). 46% use SIEM as the integration layer (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022, p. 17-18, Figure 14, OCP-060). You said researchers who have that SIEM and EDR stack, and not a wider platform, would find OS Threat particularly beneficial. The survey did not ask that question, and it did not print a combined "only SIEM and EDR" share. Cost is the most chosen purchase consideration, at 46%. Openness is a top-three consideration for 16% (p. 8, Figure 3, OCP-013, OCP-008).

On the compared pages, the malware bench, OCSF summary alerts, CACAO, and the CLI catalogue in one context graph are listed for OS Threat. The matching Filigran cells are no, except automated pen-testing, which both list. The month-12 product then lets this researcher put malware, a scan, a SIEM summary, a fingerprint, and a playbook on one STIX record and send it.

## Implementation

OS Threat installs on Mac, Linux, or Windows. The researcher uses it on a laptop. OS-Alert queries a SIEM that supports OCSF. The company line is 190 such vendors. OS-Alert keeps the summary. The SIEM keeps the event detail. From a summary it can start an incident, a Kestrel hunt, a CACAO playbook, or an existing OS-Scan workflow, and only start them.

OS-Scan accepts another CLI app without a new product. The researcher can point that at their own site or at a custom setup. Lists are inputs. Only key steps are collected into the final context. The context graph can inform an incident by API and does not replace it. Narrative reports from that graph are Confirmed by the user.

The malware bench is capa, CAPE v2, and Ghidra, with Ghidra isolated. The fingerprint is the integration of the views that were run, Confirmed by the user in CP-001. Roaster is where a playbook is designed, edited, signed, and verified. SOARCA runs it. An indicator of behaviour on the OS-Triage incident can drive that playbook. The researcher copies navigator objects into the incident or sighting. OS-Triage sends it over TAXII to ASD, CISA, or GCHQ, or over TAXII or MISP to the intel community.

OS Threat does not replace the SIEM or the endpoint suite. There is no software-update protection and no mobile-device management.

## Benefits

The researcher can check which of these happened on a given piece of work:

- Which optional jobs they used: malware views, a pen test, a SIEM summary, a custom CLI app, or more than one.
- Whether the final scan context contains only the key steps, and whether a narrative report was produced from it.
- Whether the STIX incident or sighting holds the fingerprint, the playbook connection, or both.
- Whether OS-Triage sent that record, and whether OS-Alert only started the next job.

You confirmed that researchers who have a SIEM and EDR would find this particularly beneficial. No time saved, percentage lift, or return is stated for that benefit. The survey figures above are ISSA members in late 2021 and early 2022. They are not a measure of this workflow.

## Sources

- `OS-Alert.md`: OCSF summaries from a SIEM, the four handoffs, and the absence of raw event detail.
- `OS-Scan.md`: CLI catalogue, key steps into the final context, Caldera called from a scan, context graph informs an incident.
- `OS-Threat-platform.md`: malware bench, CACAO Roaster, CACAO SOARCA, Kestrel.
- `OS-Triage.md`: incidents, sightings, navigator copy, indicators of behaviour, TAXII and TAXII or MISP.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, encrypted cloud or local cluster, 5 staff, pre-funding, 190 OCSF vendors.
- `OS Threat vs Filigran`, "Features": malware-analysis row, OCSF row, OSINT collection row, sighting row, incident row. "Reading the counts".
- `OS Threat vs all competitors`, "Alerts, playbooks, malware, posture, and simulation", CACAO row; "Attack-surface scanning", Automated Pen-Testing row.
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-008 and OCP-013, p. 8, Figure 3; OCP-040, p. 12, Figure 8; OCP-042, p. 13, Figure 9; OCP-060, p. 17-18, Figure 14; OCP-090, author implication, p. 4 and p. 6; OCP-096, author implication, p. 12, Figure 8.
- Confirmed by the user: this role is broader than CP-001 and CP-002 and may include both; pen testing their own site or a custom setup; onboarding and testing their own CLI scanning systems; narrative reports from the context graph; threat fingerprints; designing their own remediation playbooks and connecting behaviours to them; reporting that record in STIX; the ISSA preferences apply to this persona; researchers who have SIEM and EDR would find OS Threat particularly beneficial.

## Open questions

The report does not print a percentage of professionals who have only a SIEM and EDR. EPP deployment is 56%, and the authors describe a typical EPP as next-generation antivirus plus endpoint detection and response. SIEM as an integration layer is a separate 46%. This draft does not add those figures together.

XDR deployment is printed on the same chart and is not used here, because you named SIEM and EDR rather than XDR.
