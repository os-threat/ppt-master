# CP-002: Pen testers

Status: Draft

| Will install | Will use |
| ---: | ---: |
| Level 4 -> 80% | Level 4 -> 80% |

## Audience

Cybersecurity professionals. The persona is a penetration tester employed by a company. They are often contractors working across many companies.

## Persona

Company pen tester. Often a contractor across many companies. Tests systems the employer asked them to test. Works on a Mac, Linux, or Windows laptop. The test home is OS-Scan. Caldera runs as a platform service. OS-Scan calls it. A finished scan can inform an incident in OS-Triage. The OS-Scan context graph does not become that incident by itself.

Gives the agent a start, such as a domain name. The agent designs the workflow. It can branch into as many parallel tracks as the test requires. One step's list is the next step's input. Only key steps collect a semantic subgraph. Those subgraphs become the final context. A long list, such as every crawled URL, stays because the next scan needs it. The tester can tune every step. In the agent-driven scan, the agent creates the workflow to satisfy its own intents and the qualifiers they set (for example, breach domain X.xom in a stealthy manner). The back end is semantic, so the agent can write a narrative report, including Mermaid diagrams.

Adopts the platform because it is free, the command-line catalogue is open, and the agent is built to be less noisy than current LLM hacking tools. You confirmed OS Threat is a great laptop tool for a pen tester, and that pen testing is another really great use case. The employer owns the engagement. The tester can send the machine-readable incident report to the intel community, a national authority, or the customer, when the recipient can import STIX 2.1.

## Problem

A pen test of separate tools leaves a folder of unrelated output. The tester writes the story by hand. A recent LLM hacking tool may run an agent over a smaller tool set. The agent model those tools share is noisy. A breach-and-attack product can run a Caldera exercise and still leave the command-line tools, the OSINT calls, and the exercise in different places.


## How OS Threat is used

| Problem | Current approach | OS Threat capability | Home | Evidence | Benefit |
| --- | --- | --- | --- | --- | --- |
| The tool set is a pile of separate programs, and every list is treated as a result | The tester runs each program on its own, copies lists from one tool into the next by hand, and files those lists with the findings | The agent designs a DSL workflow and can open as many parallel tracks as the test requires. A domain can run through a subdomain CLI app, nmap, nerva, httpx, katana, and nuclei. Lists are the next scan's input. Only key steps collect a semantic subgraph into the final context. Further tracks, such as secret stealers, directory fuzzing, and SQL injection, follow the same rule. Metasploit and sqlexploit remain examples of other CLI apps the catalogue can hold | OS-Scan | `OS-Scan.md`, DSL scan sequences; Semantic subgraphs: the workflow defines which operations are collected into the final context. The parallel tracks, the named apps, and the URL-list example are Confirmed by the user | The tester can see which steps were key, and which lists were only inputs |
| LLM hacking tools are noisy and cover fewer tools | Tools such as ARTEX run an agent on the CAIRN Intent-Fact model | OS-Scan is agent-driven. It uses OS Threat's improvement to that memory architecture, aimed at the noisiness of current model attacks, and it can call a wider CLI catalogue | OS-Scan | `OS-Scan.md`, Agent-driven collection, including the ARTEX architecture link. The CAIRN model, the wider tool claim, and the noise aim are Confirmed by the user | The tester can compare one context graph with the folder of raw tool output |
| A Caldera exercise is separate from the rest of the test | Adversary emulation is a different product from the scanner | Any Caldera test can be a step in the scan. Caldera itself is the platform service. OS-Scan calls its API | OS-Scan for the step; platform for the Caldera service | `OS-Scan.md`, Caldera tests from the scan; Integrations. `OS-Threat-platform.md`, Adversary emulation | The Caldera result is in the same context graph as the CLI and OSINT results |
| Options are hard to tune, and the write-up is hand-made | The tester edits command lines and then writes the narrative | The agent handles the chaining. A tunable interface sits on every scanning step. The agent writes a narrative report, including Mermaid diagrams, from the semantic graph | OS-Scan | CLI options are in `OS-Scan.md`, CLI catalogue. The agent designing the sequence, the tunable interface on every step, the narrative report, and the Mermaid diagrams are Confirmed by the user | The tester can point to the report and to the graph it was drawn from |
| The test never meets the incident record | The report is emailed or pasted into a ticket | The context graph can inform an OS-Triage incident through the platform API. It does not replace the incident | OS-Scan, then OS-Triage | `OS-Scan.md`, Integrations | The tester can see whether the incident was informed by the scan, and that OS-Triage still holds the incident |

You confirmed that the agent-driven scan is stealthy pen testing. The profile does not describe a stealth setting. That quality is Confirmed by the user.

## Workflow

The tester gives the agent a domain. The agent designs the workflow and can branch it into as many parallel tracks as the test requires. The tester can tune every step. A list is the next scan's input. Only a key step collects a semantic subgraph, and rules add those subgraphs into the final context. A complete list of URLs has little value except as that input. A Caldera test can be another track. It is collected only when the workflow marks it as a key step. The narrative report is the agent step you confirmed. Informing an incident is a handoff by API. OS-Scan does not become the incident, and it does not run a playbook.

How far the tester stays involved is their choice. They can issue a single command and the agent does the rest. Or they can sit with the agent and the interface, refining the workflow, until the scan has produced the information they need. The diagram shows that choice. It does not show the individual scans.

One workflow the agent may build, alone or with the tester, starts from a domain. Subdomains feed two tracks. One is nmap, then nerva. The other is httpx, then katana, then nuclei. The subdomain step, nmap, nerva, and nuclei are the key steps in that example. The subdomain list, the port list, the web-server addresses, and the crawled URLs stay off the final context and feed the next scan. Further tracks, such as secret stealers, directory fuzzing, and SQL injection, can be opened from those lists. A further track adds a subgraph only when that step is key. The agent can open as many such tracks as the test requires.

```mermaid
flowchart TD
  choice["Tester chooses how to work. This is entirely up to the tester"]
  choice --> once["Issue a single command"]
  choice --> together["Work with the agent through the interface"]
  once --> runs["Agent designs and runs the whole workflow"]
  together --> refine["Tester and agent refine the workflow in the interface"]
  refine --> enough["Does the tester have the information required?"]
  enough -->|No| refine
  enough -->|Yes| ready["Workflow meets the need"]
  runs --> ready
```

## Alternatives

The tester can keep running CLI tools one at a time and write the report by hand.

They can use a current LLM hacking tool. You named ARTEX, and the CAIRN Intent-Fact model those tools use: [ARTEX](https://www.artex.sh/how-it-works) and [CAIRN](https://github.com/oritera/Cairn). The profile cites the ARTEX architecture page as the memory architecture OS Threat improves. It does not name CAIRN.

Filigran is the other open-source portfolio. OpenBAS runs breach-and-attack exercises and lists Caldera as an integration. OpenBAS is not an OSINT scanner (`OS Threat vs Filigran`, "What each portfolio is for"). On automated pen-testing, the OS Threat cell is yes and the Filigran cell is yes (`OS Threat vs all competitors`, "Attack-surface scanning", row "Automated Pen-Testing"). OSINT collection into one context graph is yes for OS-Scan and no for Filigran (`OS Threat vs Filigran`, "Features", row "OSINT collection: DSL sequences of CLI apps and OSINT APIs, each option available, results folded into one context graph"). Attack-surface scanning is yes for OS-Scan. The Filigran cell is no, with the note that it is only through an OpenBAS exercise (`OS Threat vs Filigran`, "Features", row "Attack-surface scanning, without software-update protection"). Adversary emulation is yes on both sides: Caldera called by OS-Scan, and OpenBAS listing Caldera (`OS Threat vs Filigran`, "Features", row "Adversary emulation").

Maltego is the investigation-graph alternative. It lists entities, transforms, and a data marketplace. It does not describe a catalogue of open-source CLI tools (`OS Threat vs all competitors`, "OSINT and the investigation graph").

Intel 471 Attack Surface Protection lists the same three scanning categories as OS-Scan: ID.AM, DE.CM, and ID.RA. Its enrichment set is fixed: SHODAN, Have I Been Pwned, VirusTotal, and "over 200 OSINT sources," plus Intel 471 malware and vulnerability intelligence. That is scan enrichment, not a general CLI workbench (`OS Threat vs all competitors`, "Attack-surface scanning"). The automated pen-testing cell for Attack Surface Protection is no. An empty cell means the page does not list the capability.

## When an alternative is the better fit

A single CLI tool is the better fit when the tester wants that tool's own output and does not need a context graph, a narrative report, or a later incident.

OpenBAS is the better fit when the organisation wants breach-and-attack exercises, the training loop, and a Caldera integration that the comparison already lists for Filigran. Filigran lists 9 NIST CSF categories and OS Threat lists 8. OpenBAS carries the training categories ID.IM and PR.AT, which OS Threat does not list (`OS Threat vs Filigran`, "Reading the counts"). Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding (`OS Threat vs Filigran`, opening; `OS-Threat-Pty-Ltd.md`). An organisation that already runs OpenBAS, or that needs a vendor at that scale, has a reason to stay.

Attack Surface Protection is the better fit when the need is Intel 471's own discovery and a fixed enrichment set, including software-update protection, which OS-Scan does not list (`OS Threat vs all competitors`, "Attack-surface scanning", row "Software-update or MDM protection").

Maltego is the better fit when the tester wants a transform canvas and Maltego's marketplace, rather than a CLI catalogue folded into one ontology.

## When OS Threat is the better fit

Open source. No license fee (`OS-Threat-Pty-Ltd.md`). Hosting, implementation, maintenance, and support can still cost money. Data can sit in an encrypted cloud on AWS or GCP, or in an encrypted local cluster. You confirmed that a professional will be keen on this free platform, and that pen testing is another really great use case for OS Threat.

ISSA members surveyed late 2021-early 2022 (Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022): 77% want vendors to support more open standards; 83% say future interoperability depends on industry standards (p. 6, Figure 1, OCP-001, OCP-002). 84% rate integration capability as an important procurement criterion (same page, OCP-003). 67% define a platform as a multi-vendor open suite integrated through standard APIs and development tools (p. 12, Figure 8, OCP-040). Authors' implication: customers want industry cooperation as open standards; the open-suite definition requests that cooperation (p. 4 and p. 6, OCP-090, author implication; p. 12, Figure 8, OCP-096, author implication). You said this sample covers cybersecurity professionals generally, so these preferences apply to this tester. Cost is the most chosen purchase consideration, at 46%. Openness is a top-three consideration for 16% (p. 8, Figure 3, OCP-013, OCP-008). The survey did not ask about pen testing, and it is not evidence that OS Threat has a feature.

On the compared pages, arbitrary CLI apps with their options, folded into one ontology, are listed for OS-Scan. Maltego does not list that catalogue. Attack Surface Protection describes a fixed enrichment set. Filigran lists automated pen-testing and a Caldera integration, and does not list the CLI catalogue or OSINT collection into one context graph.

The month-12 product then gives the tester an agent that designs the workflow, opens as many parallel tracks as the test requires, and collects only the key steps into the final context. Lists such as every crawled URL stay as inputs to the next scan. In the domain example, the key steps are the subdomain CLI app, nmap, nerva, and nuclei. Any Caldera test can be another track. The final context can inform an OS-Triage incident afterwards. The tester keeps that tool on a laptop.

## Implementation

OS Threat installs on Mac, Linux, or Windows. The tester uses it on a laptop. OS-Scan is a native app built in the CMS and Flow APIs and persisted in TypeDB. A scan is a DSL sequence. Steps are CLI apps with their options, OSINT APIs, and Caldera tests. Outputs become later inputs. The workflow defines which operations collect a semantic subgraph. Those subgraphs gather in a temporary context, and rules add them into the final context on a shared ontology. A list that is only the next scan's input is not collected. The catalogue grows by adding another open-source CLI app.

Caldera's testing categories stay on the platform. OS-Scan owns the step that calls Caldera's API. The context graph is not the STIX incident. OS-Scan does not query OCSF alerts and does not execute CACAO playbooks. Attack-surface coverage is scanning and exposure reporting. There is no software-update protection and no mobile-device management.

The agent follows OS Threat's changes to the memory architecture described at the ARTEX architecture page. You added that the agent designs the workflow, that current tools, including ARTEX, use the CAIRN Intent-Fact model, that OS-Scan improves on that model to avoid noisy attacks, that the scan is stealthy, that every step has a tunable interface, and that the agent writes narrative reports with Mermaid diagrams. The domain chain, the further tracks, the rule that only key steps are collected, and the example of a URL list, are Confirmed by the user. `OS-Scan.md` also says each tool's output is added to the same context graph. This draft follows the sentence in that profile that the workflow chooses which operations are collected, together with your rule.

## Benefits

The tester can check four things after an engagement:

- Which steps ran from the domain, what list each step passed on, and which options were tuned on that step.
- The final context holds the semantic subgraphs from the key steps only. In the domain example those steps are the subdomain CLI app, nmap, nerva, and nuclei. The crawled URL list is absent from that context except as the input nuclei used.
- The narrative report, including its Mermaid diagrams, refers to that graph.
- If an incident was opened, OS-Triage holds it, and the scan informed it by API.

You confirmed that this is another really great use case for OS Threat. The sources state no time saved, percentage lift, or return. The survey figures above are buying preferences of ISSA members in late 2021 and early 2022. They are not a measure of this workflow.

## Sources

- `OS-Scan.md`: any CLI app, OSINT APIs, Caldera tests, DSL, which operations are collected into the final context, agent-driven collection, the ARTEX architecture link, the incident handoff, and the absences.
- `OS-Threat-platform.md`: Caldera as the platform service.
- `OS-Threat-Pty-Ltd.md`: open source, no cost, install targets, encrypted cloud or local cluster, 5 staff, pre-funding.
- `OS-Triage.md`: the incident that a scan can inform; national and community send, when the tester uses that handoff.
- `OS Threat vs Filigran`, "What each portfolio is for"; "Features" rows for OSINT collection, attack-surface scanning, and adversary emulation; "Reading the counts".
- `OS Threat vs all competitors`, "OSINT and the investigation graph"; "Attack-surface scanning", including the Automated Pen-Testing row and the software-update row.
- Oltsik, Technology Perspectives from Cybersecurity Professionals, ESG/ISSA, July 2022: OCP-001, OCP-002, OCP-003, p. 6, Figure 1; OCP-008 and OCP-013, p. 8, Figure 3; OCP-040, p. 12, Figure 8; OCP-090, author implication, p. 4 and p. 6; OCP-096, author implication, p. 12, Figure 8.
- Confirmed by the user: the tester may issue one command and let the agent do the rest, or refine the workflow with the agent through the interface until the information is enough; the agent designs the workflow; it can branch into as many parallel tracks as required; only key steps collect a semantic subgraph into the final context; a complete URL list has little value except as a scan input; the domain chain through a subdomain CLI app, nmap, nerva, httpx, katana, and nuclei; further tracks such as secret stealers, directory fuzzing, and SQL injection; Metasploit and sqlexploit as other CLI examples; more tools than most recent LLM hacking tools; ARTEX and other current tools use the CAIRN Intent-Fact model; OS-Scan improves on that model to avoid noisy attacks; the scan is stealthy; a tunable interface on every step; narrative reports with Mermaid diagrams; the ISSA results apply to this persona; pen testing is another really great use case; OS Threat is a great laptop tool for a pen tester.

## Open questions

sqlexploit and nerva are recorded as you spelled them. The step you typed as "up_accress" is written here as the IP addresses of web servers, which is the list httpx produced in the previous step.

"More tools than most recent LLM hacking tools" is your comparison. The competitor skill does not count CLI tools against ARTEX, CAIRN, or any other LLM hacking tool.

Filigran's automated pen-testing cell is yes. This draft does not say OS Threat is the only product that can run a pen test. The listed difference is the open CLI catalogue, the one context graph, and the agent behaviour you described.

The specialised interface, the stealth quality, the CAIRN improvement, and the narrative Mermaid report are not described in `OS-Scan.md`. They stay Confirmed by the user until the profile records them.
