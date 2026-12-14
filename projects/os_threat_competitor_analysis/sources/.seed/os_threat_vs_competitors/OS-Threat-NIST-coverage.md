# NIST CSF coverage

Category coverage for the month-12 OS Threat portfolio against the competitor extracts in `sources/.seed/`. A **yes** means that product or company page lists the category. An empty cell means the page does not list it. This is the same marking the competitor pages use. There is no 0–5 score. A finer scale can replace these cells when there is evidence for it.

Flashpoint Ignite has no NIST section in its extract, so its column is empty. `PR.IR` and `PR.PS` appear only on vendor pages whose product column is blank, so they are in the company table and not in the product tables.

OS Threat's yes-cells are the union of [OS-Triage.md](OS-Triage.md), [OS-Scan.md](OS-Scan.md), [OS-Alert.md](OS-Alert.md), and [OS-Threat-platform.md](OS-Threat-platform.md). Filigran's yes-cells are the union of OpenCTI, OpenBAS, and OpenERM, which matches the Filigran vendor page.

## Company portfolios

| Category | OS Threat | Filigran | Intel 471 | GateWatcher | NetWitness | Ontic |
| --- | --- | --- | --- | --- | --- | --- |
| DE.AE Adverse Event Analysis | yes | yes | yes | yes | yes | yes |
| DE.CM Continuous Monitoring | yes | yes | yes | yes | yes | yes |
| ID.AM Asset Management | yes |  | yes | yes | yes |  |
| ID.IM Improvement |  | yes |  |  |  |  |
| ID.RA Risk Assessment | yes | yes | yes | yes |  | yes |
| PR.AT Awareness and Training |  | yes |  |  |  |  |
| PR.IR Technology Infrastructure Resilience |  |  |  | yes | yes |  |
| PR.PS Platform Security |  |  |  |  | yes |  |
| RS.AN Incident Analysis | yes | yes |  | yes |  |  |
| RS.CO Incident Response Reporting and Communication | yes | yes |  |  |  |  |
| RS.MA Incident Management | yes | yes |  | yes | yes |  |
| RS.MI Incident Mitigation | yes | yes |  |  | yes |  |
| **Listed categories** | **8** | **9** | **4** | **7** | **7** | **3** |

GateWatcher and NetWitness list categories with the product column left blank, so those two company rows are wider than the single product pages below. Intel 471 names the products on its vendor page. Flashpoint's vendor page has no NIST section.

Shared by OS Threat and Filigran: `DE.AE`, `DE.CM`, `ID.RA`, `RS.AN`, `RS.CO`, `RS.MA`, `RS.MI`.

Listed for Filigran and not for OS Threat: `ID.IM`, `PR.AT`.

Listed for OS Threat and not for Filigran: `ID.AM`.

## Direct products

OS Threat is the portfolio. The four columns beside it are the parts that produce that portfolio.

| Category | OS Threat | OS-Triage | OS-Scan | OS-Alert | Platform | OpenCTI | OpenBAS | OpenERM | Attack Surface Protection | Maltego |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DE.AE | yes | yes | yes | yes | yes | yes | yes |  |  | yes |
| DE.CM | yes |  | yes |  | yes |  | yes |  | yes |  |
| ID.AM | yes |  | yes |  |  |  |  |  | yes |  |
| ID.IM |  |  |  |  |  | yes | yes |  |  |  |
| ID.RA | yes |  | yes |  | yes | yes | yes | yes | yes | yes |
| PR.AT |  |  |  |  |  |  | yes |  |  |  |
| RS.AN | yes | yes |  |  |  | yes | yes |  |  |  |
| RS.CO | yes | yes |  |  |  | yes |  |  |  |  |
| RS.MA | yes | yes |  |  | yes | yes |  |  |  |  |
| RS.MI | yes |  |  |  | yes |  | yes |  |  |  |
| **Listed categories** | **8** | **4** | **4** | **1** | **5** | **6** | **7** | **1** | **3** | **2** |

Against each single product in this set, the OS Threat portfolio lists more categories. Against Filigran's three products taken together, OS Threat lists one fewer, and the missing pair is `ID.IM` and `PR.AT`.

## OpenCTI rivals

These are the `01_` products. OS Threat and OpenCTI are repeated so the row can be read on its own.

| Category | OS Threat | OpenCTI | GateWatcher CTI | Flashpoint Ignite | Converged SOC | TITAN | NetWitness Orchestrator |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DE.AE | yes | yes | yes |  | yes | yes | yes |
| DE.CM | yes |  |  |  | yes |  |  |
| ID.AM | yes |  |  |  |  |  |  |
| ID.IM |  | yes |  |  |  |  |  |
| ID.RA | yes | yes | yes |  | yes | yes |  |
| PR.AT |  |  |  |  |  |  |  |
| RS.AN | yes | yes |  |  |  |  |  |
| RS.CO | yes | yes |  |  |  |  |  |
| RS.MA | yes | yes |  |  |  |  | yes |
| RS.MI | yes |  |  |  |  |  | yes |
| **Listed categories** | **8** | **6** | **2** | **0** | **3** | **2** | **3** |

## What this grid can and cannot settle

On listed NIST categories, the OS Threat portfolio is broader than every individual product in the seed set. It is not broader than Filigran. Filigran lists nine categories across OpenCTI, OpenBAS, and OpenERM. OS Threat lists eight. The difference is two categories, not a tie: Filigran lists `ID.IM` and `PR.AT`, and OS Threat lists `ID.AM`.

The grid does not measure the incident dialects, the four OS-Triage iframes (Attack Navigator, ATLAS Navigator, Malware MBC Navigator, Attack Flow Builder), the OCSF handoff, or the OS-Scan context graph. Those are features on the profiles. They are not NIST categories, and they are not scored 0–5 here.
