# CP-004: Threat hunters

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 3 -> 60% | Level 2 -> 40% |

## Audience

Cybersecurity professionals. The persona is a threat hunter employed by a company.

## Persona

Company threat hunter. Works on a Mac, Linux, or Windows laptop. Uses threat intelligence to decide what to look for, then checks whether the environment can see it. You confirmed OS Threat is a very useful laptop tool for a threat hunter.

This use case assumes OS Threat uses TAXII to pull threat-intel data (budget-dependent), and that a threat-intel investigator mini app, OS Intel Investigator, has been developed.

The hunter investigates intel in OS Intel Investigator about an imminent threat, scans the system for the vulnerability, then hunts the SIEM for related alerts. The SIEM remains the system of record for event detail.

## Problem

Intel arrives in one place. The hunt runs in another. The hunter rebuilds the question by hand. They need to know whether a behaviour in the intel can be detected, whether the attack surface has the related vulnerability, and whether the SIEM has already seen it. Those checks sit in separate tools. The intel that prompted them is not on the same laptop. The hunter also needs the source of the intel and the context of the intel.

## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| Intel arrives somewhere else | The hunter reads a feed, a portal, or a mailing list | An intel interface over TAXII and MISP gateways supplies extensive threat-intel streams. This is assumed for the use case only | Not assigned. Not an official product expansion | Confirmed by the user. `OS-Triage.md` documents outbound TAXII and TAXII or MISP only | The hunter can name the intel that prompted the hunt, without this draft adding a product |
| The intel does not say whether they can detect the behaviour | A detection test is a separate exercise | The hunter uses the intel to choose an OS-Scan sequence. A Caldera test in that sequence checks whether the behaviour can actually be detected | OS-Scan for the step; platform for Caldera | `OS-Scan.md`, Caldera tests from the scan. `OS-Threat-platform.md`, Adversary emulation. The purpose, detection of the behaviour at issue, is Confirmed by the user | The hunter can see the Caldera result in the scan's context |
| The intel does not say whether the attack surface is exposed | A vulnerability check is another product | CLI apps in the same OS-Scan sequence check whether the attack surface contains the vulnerability. Only key steps are collected into the final context | OS-Scan | `OS-Scan.md`, DSL scan sequences; Attack-surface scanning; Semantic subgraphs. The vulnerability check as the purpose of those CLI apps is Confirmed by the user | The hunter can see which CLI steps were key, and which lists were only inputs |
| The SIEM hunt is a different language for every vendor | The hunter writes a query in the SIEM's own console | Kestrel and STIX-Shifter hunt into the remote SIEM. The source deck says 35 systems, including OCSF and OpenTelemetry. Hunts run in Jupyter. Observables can be copied onto an incident | Platform for the hunt; OS-Triage holds the observables | `OS-Threat-platform.md`, Hunt across SIEMs. `OS-Triage.md`, Hold hunt results. Hunting the remote SIEM is Confirmed by the user | The hunter can point to one hunt language and to the observables copied onto the incident |
| Rules may have fired in combination, and the detail is still in the SIEM | The hunter correlates rules inside the SIEM | OCSF queries look for rules that have fired in combinations. OS-Alert keeps the summary. The SIEM keeps the detail | OS-Alert | `OS-Alert.md`, Query OCSF alerts; Summary, not detail. Queries for rules that have fired in combinations are Confirmed by the user | The hunter can name the summary, and the SIEM still holds the events |

The Kestrel path and the OCSF path are alternatives after the scan. The hunter chooses. A summary can also start a Kestrel hunt, a playbook, an incident, or an existing OS-Scan workflow. Starting is the handoff. The next product does the work.

## Workflow

The inbound intel is the assumption at the top of the diagram. It is not a box in the current product set. From that intel the hunter chooses scan sequences. Caldera and the CLI apps are OS-Scan. After that, the hunter either hunts the remote SIEM with Kestrel and STIX-Shifter, or queries OCSF for rules that fired together. Observables from a Kestrel hunt can be copied onto an OS-Triage incident. Sending that record out is the TAXII and MISP path the profiles already describe.

```mermaid
flowchart TD
  intel["Assumed intel interface. Inbound TAXII and MISP streams. Not an official product expansion"]
  intel --> choose["Hunter uses the intel to choose OS-Scan sequences"]
  choose --> caldera["Caldera test. Can this behaviour be detected?"]
  choose --> surface["CLI apps. Does the attack surface contain the vulnerability?"]
  caldera --> next["Hunter chooses the SIEM check"]
  surface --> next
  next --> kestrel["Kestrel and STIX-Shifter hunt into the remote SIEM"]
  next --> ocsf["OCSF queries for rules that have fired in combinations"]
  kestrel --> copy["Observables can be copied onto an OS-Triage incident"]
  ocsf --> summary["OS-Alert keeps the summary. The SIEM keeps the detail"]
```

## Alternatives

The hunter can read intel in a portal and hunt only in the SIEM console.

Filigran lists a STIX threat-intelligence store in OpenCTI. The hunt-language row is yes for OS Threat, Kestrel in Jupyter and STIX-Shifter on the platform, across 35 SIEMs. The Filigran cell is no: OpenCTI has no hunt model (`OS Threat vs Filigran`, "Features", row "Standards-based - Hunt language across multiple (35) SIEMs"). OCSF summary alerts are yes for OS-Alert and no for Filigran (`OS Threat vs Filigran`, "Features", OCSF row). Automated pen-testing, which is the neighbouring job to a Caldera detection test, is yes for both (`OS Threat vs all competitors`, "Attack-surface scanning", row "Automated Pen-Testing"). OpenBAS lists Caldera as an integration and is not an OSINT scanner (`OS Threat vs Filigran`, "What each portfolio is for").

## When an alternative is the better fit

The SIEM console is the better fit when the hunter already lives in that query language and does not need a shared hunt language, a Caldera step, or a context graph.

OpenCTI is the better fit when the need is the threat-intelligence store that page lists, and a hunt model is not required. OpenBAS is the better fit when the work is a scheduled breach-and-attack exercise and the training loop. Filigran lists 9 NIST CSF categories and OS Threat lists 8 (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`).

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. You confirmed that a threat hunter will find this a very useful laptop tool.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). You said this sample covers every professional persona, so these preferences apply to this hunter. The survey did not ask about threat hunting, and it is not evidence that the inbound intel interface exists.

On the compared pages, a hunt language across 35 SIEMs is listed for OS Threat and not for Filigran. OCSF summaries that start the next job are listed for OS-Alert and not for Filigran. Caldera can sit inside an OS-Scan sequence. The inbound TAXII and MISP streams are not part of that comparison. They are the assumption you asked to hold for now.

## Implementation

OS Threat installs on Mac, Linux, or Windows. The hunter uses it on a laptop. Kestrel and STIX-Shifter are platform services. Hunts run in Jupyter. STIX-Shifter is the connector set behind the one hunt language. OS-Alert queries a SIEM that supports OCSF and keeps summaries only. OS-Scan calls the platform Caldera service as a step, and runs CLI apps against the attack surface. The context graph is not the incident. Observables are copied onto the incident by the hunter. OS-Triage can then send that record outward.

The inbound gateways, the extensive streams, and the intel interface are Confirmed by the user as a working assumption. They are not in `OS-Triage.md`, and this draft does not add them to the product set.

## Benefits

The hunter can check four things after a lead:

- Which intel item prompted the scan, understanding that the interface supplying it is assumed.
- Whether the Caldera step showed that the behaviour could be detected, and whether the CLI steps showed the vulnerability on the attack surface.
- Whether the follow-up was a Kestrel hunt into the remote SIEM or an OCSF query for rules that fired in combination, and which product performed it.
- If observables were copied onto an incident, that OS-Triage holds them.

You confirmed that this is a very useful laptop tool for a threat hunter. The sources state no time saved, percentage lift, or return.

## Sources

- `OS-Triage.md`: outbound TAXII to ASD, CISA, and GCHQ; outbound TAXII or MISP to the intel community; Kestrel observables copied onto the incident.
- `OS-Threat-platform.md`: Kestrel and STIX-Shifter, 35 systems, Jupyter; Caldera as the platform service.
- `OS-Scan.md`: Caldera as a scan step; CLI apps; attack-surface scanning; key steps into the final context.
- `OS-Alert.md`: OCSF summaries queried from a SIEM; the SIEM keeps the detail.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, 5 staff, pre-funding.
- `OS Threat vs Filigran`, "Features": hunt-language row; OCSF row. "What each portfolio is for". "Reading the counts".
- `OS Threat vs all competitors`, "Attack-surface scanning", Automated Pen-Testing row.
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-040, p. 12, Figure 8.
- Confirmed by the user, and not a product-set change: inbound TAXII and MISP gateways, extensive threat-intel streams, and an intel interface. Also confirmed: intel chooses the scan sequences; Caldera checks whether the behaviour can be detected; CLI apps check the attack surface for the vulnerability; Kestrel and STIX-Shifter hunt the remote SIEM; OCSF queries look for rules that fired in combinations; the ISSA preferences apply to this persona; OS Threat is a very useful laptop tool for a threat hunter.

## Open questions

The inbound intel interface is a holding assumption. When you do want it in the product set, it needs a home. The profiles today only describe TAXII and MISP as the way a finished record is sent out.

OCSF queries for rules that fired in combinations are narrower than the profile sentence, which is critical OCSF summaries from the SIEM. This draft uses your wording for the hunter and leaves the profile sentence as the mechanism underneath.
