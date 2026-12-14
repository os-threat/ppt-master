# CP-000: Use cases for cybersecurity professionals

Status: Draft

Thirteen professional personas. Each person works on a Mac, Linux, or Windows laptop. The linked draft holds the full account. Install and use scores are read in [the summary](use_case_summary_and_conclusions.md).

OS Threat is open source and has no license fee. Hosting, implementation, maintenance, and support can still cost money.

Filigran lists 9 NIST CSF categories. OS Threat lists 8. Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding. An organisation that already runs Filigran can stay for the jobs that comparison lists.

## Malware analysts

[CP-001: Malware analysts](CP-001-malware-analysts.md)

Company analyst. May already run a commercial disassembler. Chooses one or more of capa (ATT&CK TTPs), CAPE v2, and Ghidra, run isolated. Integrates the ATT&CK TTPs and Malware MBC objects from those views into one fingerprint on a STIX incident or sighting.

Uses it on each sample. Builds the fingerprint, then runs a playbook, a scan, or a hunt, and sends the record to a sharing community or to ASD, CISA, or GCHQ.

Stays with the commercial disassembler when the job ends at reversing the sample. Stays with one upstream tool for a single view. Uses OpenCTI for a threat-intelligence store and a sighting.

## Pen testers

[CP-002: Pen testers](CP-002-pen-testers.md)

Authorised tester. Gives OS-Scan a start, such as a domain. The agent designs the workflow, with as many parallel tracks as the test needs, or the tester refines each step. Collects a semantic subgraph only from key steps. The agent writes the narrative, including diagrams, from that graph. Can include a Caldera step. The scan informs an incident. Sends the incident where the recipient accepts STIX 2.1.

Uses it on each engagement. Issues one command, or tunes the sequence, until the test has the required information and a narrative.

Stays with one command-line tool when that tool's output is the deliverable. Uses OpenBAS for breach-and-attack exercises and the training loop. Uses a fixed attack-surface product for that product's discovery and enrichment, including software-update protection. Uses Maltego for a transform canvas and a data marketplace.

## Cybersecurity researchers

[CP-003: Cybersecurity researchers](CP-003-cybersecurity-researchers.md)

One researcher on a larger team. Deep-dives the item in front of them. Work can include malware, a pen test of their own site, OCSF summaries of critical SIEM alerts, their own scanner, a fingerprint, a playbook, and a STIX report. Many have a SIEM and endpoint detection and response.

Uses it when the week's work crosses those jobs. Takes the next alert, scanner, fingerprint, or report in the same install.

Stays in the SIEM and the endpoint suite when those consoles cover the research. Uses OpenCTI for a threat-intelligence store and a sighting. Uses OpenBAS for a breach-and-attack exercise and the training loop.

## Threat hunters

[CP-004: Threat hunters](CP-004-threat-hunters.md)

Starts from threat intelligence, then checks whether the environment can see it. The draft assumes inbound TAXII intel, budget allowing, through a small investigator app. Scans for exposure, runs a Caldera check that the behaviour can be detected, and hunts the SIEM. The SIEM keeps the event detail. Hunts with Kestrel across the connected systems, or reads OCSF summaries of rules that fired together.

Uses it each time new intel arrives. Checks detection, the attack surface, and the SIEM from the same laptop.

Stays in the SIEM console when that query language is enough. Stays with an intel portal when the hunt never leaves the SIEM. Uses OpenCTI for a threat-intelligence store. Uses OpenBAS for a scheduled breach-and-attack exercise and the training loop.

## Forensic analysts

[CP-005: Forensic analysts](CP-005-forensic-analysts.md)

Already uses their own log and disk tools. Brings the findings into OS Threat when the examination becomes the incident report. The agent builds a step-by-step STIX description. Exports that description as a narrative and sends it.

Uses it at the end of each examination. Keeps log and disk work in the existing tools. Produces the narrative and the sent record in OS Threat.

Writes the report by hand when the reader does not require STIX or a send to a community or a national authority. Uses OpenCTI for a threat-intelligence store and a sighting.

## Computer security incident response teams

[CP-006: Computer security incident response teams](CP-006-csirts.md)

CSIRT member. Supports more than one company. Before the call, that company's assets, people, and STIX objects are on the laptop. During the incident, links people, assets, identities, emails, and accounts, and records tasks, events, impacts, and evidence provenance, such as SIEM, hunt, or framework. Each company keeps its own incidents.

Uses it on every incident. Opens the loaded environment, keeps the next company separate, and records provenance on the incident.

Stays with the existing ticketing tool when the team does not require those STIX objects, provenance, or more than one company on the laptop. Uses OpenCTI for a threat-intelligence store and a sighting.

## Incident responders

[CP-007: Incident responders](CP-007-incident-responders.md)

Fights incidents for one enterprise. The enterprise tracks incidents in its own software. ServiceNow is one example. The tracker keeps the ticket. OS Threat covers four jobs: CACAO playbooks when the stack is a SIEM and endpoint detection, D3FEND on the incident, a TAXII report to ASD, CISA, or GCHQ, and CISA CSET posture reports.

Uses it beside that tracker, each time one of the four jobs comes up.

Stays in the enterprise tracker when the ticket is the whole job. Uses OpenCTI for a threat-intelligence store and a sighting.

## Managed service providers

[CP-008: Managed service providers](CP-008-managed-service-providers.md)

Second-level responder, close to the CSIRT member. Holds several customers on the laptop. Each customer has its own assets, people, and incidents. Links the same objects and records tasks, events, impacts, and evidence provenance. Sends the incident to ASD, CISA, or GCHQ when the engagement requires a national report.

Uses it on each escalated incident. Opens the customer's loaded environment, and sends by TAXII when a national report is required.

Stays with a per-customer ticket tool when the provider does not require STIX objects, provenance, a TAXII report, or several customers on one laptop. Uses OpenCTI for a threat-intelligence store and a sighting.

## Security consultants

[CP-009: Security consultants](CP-009-security-consultants.md)

Keeps several customers, each with its own environment and incidents. An engagement can require malware analysis, a pen test, research, a hunt, a forensic write-up, a CSIRT-style case, an enterprise response, or a managed-service report. Opens the component the engagement needs.

Uses it for the next customer and the next kind of work. Both are already on the laptop.

Stays with the single product the customer already runs when the engagement is that one job. Uses Filigran when the engagement needs the threat-intelligence store or the exercise and training loop.

## Security operations centre personnel

[CP-010: SOC personnel](CP-010-soc-personnel.md)

Fights incidents for one enterprise. Commercial systems stay in place. When one of them is among the 190 OCSF vendors, OS-Alert queries it and can start an incident, a hunt, a playbook, or an existing scan. Also runs CACAO playbooks, fills CISA CSET posture reports, and sends an incident or a sighting.

Uses it on top of that stack. Starts the next job from an OCSF summary, or runs the playbook, the posture report, or the STIX send.

Stays in the commercial software when it already supplies the playbooks, the posture documents, and the report. OS-Alert queries OCSF vendors. It adds no private connector for other systems. Uses OpenCTI for a threat-intelligence store and a sighting.

## Cybersecurity analysts

[CP-011: Cybersecurity analysts](CP-011-cybersecurity-analysts.md)

Works for one employer. The week can include a scan, a step-by-step STIX description, malware, a hunt, a playbook, a posture questionnaire, or an incident. Same spread of options as the consultant, within one employer.

Uses it as the week changes. Opens OS-Scan, the STIX description, or another part already on the laptop.

Stays with one known product when the week is that one job. Uses Filigran when the week needs the threat-intelligence store or the exercise and training loop.

## Information-sharing community

[CP-012: Information-sharing community](CP-012-information-sharing-community.md)

Member of a sharing community. Standards and projects often sit in separate tools. Uses OS-Scan, OS-Alert, Caldera, CISA CSET, CACAO Roaster, SOARCA, and the other local features to create the data. Builds a step-by-step STIX description and sends it by TAXII and by MISP.

Uses it each time local work must become a record the community can take. Builds the description, then sends it by TAXII, by MISP, or by both.

Stays with the community portal when that community does not take a STIX incident, a sighting, TAXII, or MISP. Uses OpenCTI for a threat-intelligence store and a sighting.

## Standards-group participants

[CP-013: Standards-group participants](CP-013-standards-group-participants.md)

Works at MITRE, at OASIS, or on a cybersecurity standard. One app holds the OASIS pieces, including STIX, TAXII, CACAO, Roaster, OpenC2, and Kestrel, and the MITRE frameworks, including the Malware MBC navigator OS Threat built because MITRE never shipped one. Copies selected iframe objects onto the incident or sighting by hand.

Uses it whenever they must show the standard in a record. Selects the objects, copies them onto the incident or sighting, and shows the neighbouring standards in the same install.

Stays with one upstream project when the task is that project alone: Attack Navigator, a STIX store, or Caldera as an exercise tool. Uses OpenBAS for the exercise-feedback and training loop. Stays with Filigran when the body needs a vendor at that scale.
