# OS-Alert

Month-12 launch profile for the native OCSF alert application. This describes the product to be launched after twelve months of funding. It is the comparison source for OS-Alert.

- **Vendor:** OS Threat Pty Ltd
- **Kind:** Native application, built in the OS Threat CMS and low-code Flow APIs
- **Horizon:** Month-12 launch
- **Standard:** OCSF
- **Sources:** this brief; launch inventory in the OS Threat planning notes

## What it is

Summary alerts that start the next job. The product is agent-native and knowledge graph-driven. A summary alert starts an incident, a hunt, a playbook, or an OS Scan analysis.

Query the SIEM to extract critical alerts for further actions. The alert on the slide is an OCSF summary from the SIEM. The company line is: OCSF alerts, queried in from the SIEM, that start the job.

The app holds the summary alert, not the SIEM's underlying event detail. Summaries only. The SIEM keeps the detail. OCSF is the vendor-neutral shape of that summary. The company can query and ingest SIEM data from any of the [190 vendors who support OCSF](https://github.com/ocsf/.github/blob/main/profile/Contributors.md).

From the OCSF summary, OS-Alert can:

- Start an OS-Triage incident. The incident handoff lands in OS-Triage.
- Start a Kestrel hunt. The hunt uses Kestrel.
- Start a CACAO playbook. Starting a playbook is a handoff. Running it stays on SOARCA.
- Run an OS Scan analysis. Starting an existing OS Scan workflow is a handoff. Running it lands in OS Scan.

OS-Alert does not become the incident record, the hunt runtime, the playbook engine, or the scan workflow. Those remain OS-Triage, platform Kestrel, platform CACAO, and OS-Scan.

## Features

| Feature | What the product does |
| --- | --- |
| Query OCSF alerts | Query the SIEM to extract critical alerts for further actions. The alerts are OCSF summaries |
| Summary, not detail | Keep the alert summary. Summaries only. The SIEM keeps the detail |
| Start an incident | Open an OS-Triage incident from a summary alert. The handoff lands in OS-Triage |
| Start a hunt | Open a Kestrel hunt on the platform from a summary alert. The hunt uses Kestrel |
| Start a playbook | Open a CACAO playbook from a summary alert. Starting it is a handoff. Running it stays on SOARCA |
| Run an OS Scan analysis | Start an existing OS Scan workflow from a summary alert. Starting it is a handoff. Running it lands in OS Scan |

## Integrations

| Other part of OS Threat | Direction |
| --- | --- |
| External SIEM | Source of OCSF summary alerts |
| OS-Triage | A summary alert can start an incident |
| Platform Kestrel and STIX-Shifter | A summary alert can start a hunt |
| Platform CACAO Roaster and SOARCA | A summary alert can start a playbook. Running it stays on SOARCA |
| OS-Scan | A summary alert can start an existing OS Scan workflow. Running it lands in OS Scan |

## NIST CSF categories (1)

Listed in the same way as the competitor product pages. The incident, the hunt, and the playbook keep their categories on OS-Triage and the platform.

- DE.AE — Adverse Event Analysis

## Absence

OS-Alert is not a SIEM. It does not retain raw event detail, and it does not replace OS-Triage, Kestrel, CACAO, or OS-Scan.

RS.MI is empty on this product on purpose. Mitigation belongs to the platform.

Comparisons that use this profile: [OS Threat vs Filigran](OS-Threat-vs-Filigran.md), [OS Threat vs all competitors](OS-Threat-vs-All-Competitors.md).
