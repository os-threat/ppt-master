# OS Threat vs Huntress

Investor comparison of the month-12 OS Threat portfolio with Huntress. A **yes** means the product or company page lists the capability. An empty cell means the extract does not list it. There is no 0–5 score.

OS Threat is [OS-Triage](../os_threat_profile/OS-Triage.md), [OS-Scan](../os_threat_profile/OS-Scan.md), [OS-Alert](../os_threat_profile/OS-Alert.md), and the [OS Threat platform](../os_threat_profile/OS-Threat-platform.md), rolled up for [OS Threat Pty Ltd](../os_threat_profile/OS-Threat-Pty-Ltd.md). Huntress is the managed security platform in [03_Huntress.md](03_Huntress.md), [Huntress Portal](03_Huntress_Portal.md), [Managed EDR](03_Huntress_Managed_EDR.md), and [Managed SIEM](03_Huntress-Managed_SIEM.md).

Huntress is a funded managed-security company (about 1,100 staff, $309.8M raised, Columbia, Maryland). The vendor extract estimates revenue at $18.0M. OS Threat Pty Ltd is pre-funding, 5 staff, Sydney, and the software is open source and no cost. This comparison is about listed product scope, not company scale.

## What each portfolio is for

Huntress is a managed service. Its own SOC watches the customer. The vendor page offers 24/7 SOC-backed EDR, ITDR, SIEM, and security awareness training. Managed EDR detects and responds on the endpoint, including persistent footholds, ransomware canaries, host isolation, and assisted remediation. Managed SIEM collects logs with the Huntress agent or syslog, stores them in AWS, and has the SOC monitor them. The Portal is the single dashboard for that service, with a lightweight agent and incident reports. Managed EDR is priced at $75 per endpoint per year, with a minimum of 50 endpoints and a 12-month commitment.

OS Threat does not run EDR, endpoint detection, or a SIEM. It does not place an agent on the endpoint, store the customer's logs, or staff a SOC. The SIEM the customer already has keeps the event detail. OS-Alert queries OCSF summary alerts out of that SIEM and can start an incident, a hunt, a playbook, or an OS-Scan analysis. OS-Triage is the STIX incident and sighting, sent to ASD, GCHQ, or CISA and shared with the intel community. OS-Scan is the attack-surface and OSINT workflow. The platform hosts the tools those apps call.

## Three differences

### 1. OS Threat plugs into a SIEM. It does not become one.

OS-Alert is not a SIEM. It holds the summary alert, not the SIEM's underlying events. The company line is that OS Threat can query and ingest SIEM data from any of the [190 vendors who support OCSF](https://github.com/ocsf/.github/blob/main/profile/Contributors.md), or through the [188 Tenzir integrations](https://tenzir.com/product/integrations/), a specialist path from a SIEM into OCSF.

Huntress Managed SIEM is the SIEM. Collection is the Huntress agent (Windows events and syslog) or the two named integrations, FortiGate and Microsoft Defender. Logs are stored for up to one year in AWS S3 and searched in Clickhouse. The SOC does the monitoring. That is the opposite of leaving the SIEM in place.

### 2. Huntress does EDR, SIEM, and incident management, and does not describe an interchange standard.

Managed EDR lists real-time detection and response, 24/7 SOC monitoring, threat hunting, incident response, host isolation, managed antivirus, and managed ITDR. The vendor page and the Managed EDR extract both list incident management (`RS.MA`) and incident mitigation (`RS.MI`). Managed SIEM lists alert triage and investigation. Those three jobs are in the Huntress extracts.

None of the Huntress extracts names OCSF, STIX, TAXII, or MISP. The integrations that are named are an MSP and Microsoft stack: RMM and PSA tools, Microsoft 365, Entra, Active Directory, Defender, Slack, Teams, and KnowBe4. Compliance certifications are a different list. The Portal names HIPAA and SOC 2. Managed EDR names SOC 2. Managed SIEM names ASD Essential Eight, NIS2, and SOC 2. Those are audit regimes. They are not a way to hand a record to another product or to a national authority. NIST CSF categories on the Huntress pages are labels for the Huntress products, not a STIX or OCSF export.

### 3. The managed service is the moat.

Huntress keeps detection, the log store, and incident handling inside its SOC. The extracts do not describe sending an incident to a national authority, or sharing it with an intel community. A closed shop is useful to a managed service: the customer buys the monitoring, and the record does not have to leave in a standard someone else can read.

OS-Triage is built for the opposite handoff. The buyer is a team that must send incidents and sightings to ASD, GCHQ, or CISA. TAXII carries the STIX incident to those authorities. TAXII / MISP carries the same record into intel sharing. OS Threat does not staff the SOC that found the event. It takes an OCSF summary from the SIEM the customer already runs, and it writes the incident in a form a national authority and the intel community can take.

## NIST categories by company

| Category | What the category covers | OS Threat | Huntress |
| --- | --- | --- | --- |
| DE.AE Adverse Event Analysis | Analyze events that may be harmful | yes | yes |
| DE.CM Continuous Monitoring | Keep watching assets and activity | yes | yes |
| ID.AM Asset Management | Identify the assets the organization depends on | yes |  |
| ID.RA Risk Assessment | Assess the risks those assets and events create | yes | yes |
| PR.IR Technology Infrastructure Resilience | Resilience of the technology infrastructure |  | yes |
| PR.PS Platform Security | Security of the platform itself |  | yes |
| RS.AN Incident Analysis | Analyze an incident | yes |  |
| RS.CO Incident Response Reporting and Communication | Report and communicate during response | yes |  |
| RS.MA Incident Management | Manage the incident itself | yes | yes |
| RS.MI Incident Mitigation | Act to contain or reduce the incident | yes | yes |
| **Listed categories** |  | **8** | **7** |

Five categories are shared: `DE.AE`, `DE.CM`, `ID.RA`, `RS.MA`, and `RS.MI`. The portfolios are not "the same five, plus the rest."

- **OS Threat only: `ID.AM`, `RS.AN`, and `RS.CO`.** Asset discovery is OS-Scan. Incident analysis and reporting outward are OS-Triage, including the report to ASD, GCHQ, or CISA.
- **Huntress only: `PR.IR` and `PR.PS`.** Both are on the vendor page and on Managed EDR. Managed SIEM also lists `PR.PS`. OS Threat does not list either category.
- **Listed by neither extract: `ID.IM` and `PR.AT`.** The Huntress vendor page names security awareness training, and the Portal names the Huntress Hub for training. Neither extract tags that offering `PR.AT`. OS Threat does not claim `PR.AT` or `ID.IM`.

The shared names hide different work. `DE.AE` and `DE.CM` on Huntress are the SOC, the EDR agent, and the SIEM. On OS Threat they are an OCSF summary queried from someone else's SIEM, plus the incident and the scan. `RS.MI` on Huntress is host isolation, active remediation, and assisted remediation on the endpoint. On OS Threat it is the platform's mitigation tooling, not an endpoint agent.

## Where the work sits

| Job | OS Threat | Huntress |
| --- | --- | --- |
| EDR or endpoint detection |  | yes, Managed EDR, with its own agent |
| SIEM or log store |  | yes, Managed SIEM. The agent or syslog collects. AWS stores the logs |
| Query an existing SIEM | yes, OS-Alert, OCSF summaries only. The SIEM keeps the detail |  |
| OCSF | yes, the 190 vendors who support OCSF, or the 188 Tenzir integrations |  |
| STIX incident and sighting | yes, OS-Triage |  |
| Incident management | yes, the STIX incident | yes, SOC incident response and `RS.MA` |
| Report to ASD, GCHQ, or CISA | yes, TAXII from OS-Triage |  |
| Share with the intel community | yes, TAXII / MISP |  |
| Managed 24/7 SOC |  | yes |
| Host isolation, ransomware canaries, managed antivirus |  | yes, Managed EDR |
| Attack-surface and OSINT workflow | yes, OS-Scan | External Recon is named on the Portal. It is not described as a CLI or OSINT workbench |
| Open source, no licence cost | yes |  |
| Software-update or MDM protection |  |  |

Managed SIEM lists threat hunting as coming soon. Managed EDR lists threat hunting as a current feature. OS Threat's hunt is Kestrel across SIEMs the customer already has, not a Huntress-style hunt inside a Huntress log store.

## What this comparison does not claim

OS Threat does not detect on the endpoint and does not replace Huntress for a customer who wants a SOC. Huntress does not, on these extracts, produce a STIX incident or an OCSF summary that another product can take. The two can sit in the same market only as different jobs: Huntress operates detection and the SIEM; OS Threat starts from a standard summary and files the incident for a national authority and the intel community.

The Huntress agent is described in the Portal, Managed EDR, and Managed SIEM extracts: a lightweight proprietary agent for endpoint telemetry and for Windows event and syslog collection.
