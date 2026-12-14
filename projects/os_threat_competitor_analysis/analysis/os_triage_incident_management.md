# Why OS-Threat Incident Management is Next Level v9

- Source: `Why OS-Threat Incident Management is Next Level v9.pptx`
- Total slides: 28

## Slide 1

![Slide 1 Image 1](os_triage_incident_management_files/image1.png)

Why OS-TriageIncident ManagementIs the Absolute Gamechanger

- Understanding How the Different Stix Dialects Add Together,
- So the Whole is Greater than the Sum of the Parts
- How adding other Open-Source Apps and Communities will revolutionise
- OS-Triage Incident Management

COMPANY CONFIDENTIAL

## Slide 2

Why is Stix So Damn Important?

- [Structured Threat Information Expression (STIX™)](https://oasis-open.github.io/cti-documentation/stix/examples.html) is a structured language for describing cyber threat information so it can be [shared, stored, and analysed in a consistent manner](https://oasis-open.github.io/cti-documentation/docs/Introduction_to_Structured_Threat_Information_Expression.pdf).
- Importantly, Stix has an extension mechanism, so one can make new, custom objects and publish their schema, then others can use them
- Stix is supported by most cybersecurity vendors, and all governments
- ASD uses [OpenCTI for threat intelligence, and Stix sharing](https://filigran.io/platforms/xtm-suite/)
- [Only Microsoft has integration of their cloud alerts to Stix threats](https://www.cyber.gov.au/about-us/view-all-content/news-and-media/join-the-cyber-threat-intelligence-sharing-service-through-sentinel)
- OpenCTi supports [standard Stix](https://oasis-open.github.io/cti-documentation/stix/walkthrough) and [Mitre ATT&CK objects](https://attack.mitre.org/) only, (e.g. an incident cant be transmitted, only old-fashioned threat intelligence)
- ASD also uses [Mitre CTiD ATT&CK Workbench](https://ctid.mitre.org/projects/attck-workbench/), and [Mitre D3FEND](https://d3fend.mitre.org/)

COMPANY CONFIDENTIAL

## Slide 3

UK

There is No Standard Incident Report Anywhere

AUS

USA

Different Cybersecurity Incident Reports needed by the Government

GCHQ

NCF

MI6

AFP

ADF

ASIO

Corporate Regulator

FBI

US DoD

CIA

SEC

ASIC

FRC

- Defence
- Intelligence

- International
- Intelligence

- Country-wide
- Intelligence

National Group

Conversion Processes

Conversion Processes

CISA

ACSC

NCSC

OSCAL/NIST

CyberSecurity Processes

- OASIS
- Incident-Core-Ext

- Mitre
- ATT&CK

Other?

VERIS

Governance Processes

?

?

?

OASIS Stix 2.1

COMPANY CONFIDENTIAL

## Slide 4

8 Dialects Will Change the Game in Incident Management

Cohering all of the pieces into a single, powerful description of an Incident

COMPANY CONFIDENTIAL

## Slide 5

1. Stix Threat Intelligence – Low Level Concepts

- SCO
- Cyber-Observables

- SDO
- Domain Objects

- Stix v2.1 sets the 4 types of objects:
  - SCO – 18 x Cyber Observables
  - SDO – 19 x Domain Objects
  - SRO – 2 x Relationship Objects
  - META – 3 x Meta Objects
- It includes basic concepts in each group, suitable for threat intelligence reports
- Primary focus is on static Indicators of Compromise (e.g. hashes, ip address etc.)

> [Image] Graphic 26

> [Image] Graphic 24

ipv4-addr

identity

> [Image] Graphic 22

> [Image] Graphic 18

email-message

course-of-action

> [Image] Graphic 20

> [Image] Graphic 16

email-addr

campaign

> [Image] Graphic 12

> [Image] Graphic 14

artifact

attack-pattern

- META
- Meta Objects

- SRO
- Relationship Objects

> [Image] Graphic 32

> [Image] Graphic 35

> [Image] Graphic 53

relationship

sighting

data-marking

COMPANY CONFIDENTIAL

## Slide 6

2. Mitre ATT&CK Objects – High-Level TTP’s

- SDO
- Domain Objects

- [Mitre ATT&CK](https://attack.mitre.org/) sets up 3 Matrices of TTP’s (Tactics, Techniques and Procedures) for:
  - Enterprise – Win, Max, Linux, Cloud
  - Mobile – Android and iOS
  - ICA – Industrial Control Systems
- [Mitre ATT&CK customises the Stix v2.1 object set for its own concepts](https://github.com/mitre-attack/attack-stix-data/blob/master/USAGE.md#the-attck-spec)
- We can use CMS to embed [Attack Navigator iFrame](https://mitre-attack.github.io/attack-navigator/) in our Incident
- [Attack Workbench](https://ctid.mitre.org/projects/attck-workbench/) , including [TAXII server](https://github.com/mitre-attack/attack-workbench-taxii-server), could be another app tab]

> [Image] Graphic 29

> [Image] Graphic 25

matrix

mitigation

> [Image] Graphic 17

> [Image] Graphic 54

tactic

grouping

> [Image] Graphic 2

> [Image] Graphic 13

technique

data-source

> [Image] Graphic 52

> [Image] Graphic 10

sub-technique

data-component

> [Image] Graphic 31

> [Image] Graphic 6

procedure

campaign

COMPANY CONFIDENTIAL

## Slide 7

3. Mitre’s AI ATLAS Objects – High-Level TTP’s

- SDO
- Domain Objects

- [Mitre Atlas uses the ATT&CK Data model to set up a matrix of Tactics, Techniques for AI, and includes the mitigation object.](https://atlas.mitre.org/)
- [The data is provided as Stix and Attack Navigator layers](https://github.com/mitre-atlas/atlas-navigator-data)
- [They have a frequency heatmap approach to sightings, and have forked to create Atlas Navigator](https://github.com/mitre-atlas/atlas-navigator)
- OS Triage app could send incident reports to Mitre Atlas for adding as part of their evidentiary chain

> [Image] Graphic 8

> [Image] Graphic 11

matrix

mitigation

> [Image] Graphic 16

tactic

> [Image] Graphic 5

technique

> [Image] Graphic 14

sub-technique

COMPANY CONFIDENTIAL

## Slide 8

4. Malware MCB Objects – High-Level OBM’s

- SDO
- Domain Objects

- [Malware MCB is a knowledge base of Malware Objectives, Behaviours and Methods, mapped against ATT&CK tactics and techniques](https://www.youtube.com/watch?v=KY8Ty-0sdVU)
- [The Catalogue is available in Stix v2.1](https://github.com/MBCProject/mbc-stix2.1)
- [The Catalogue is available in Markdown](https://github.com/MBCProject/mbc-markdown)
- [Analysers can be converted to MBC](https://github.com/MBCProject/mbc-markdown/tree/main/yfaq#tools) :
  - Static: [capa python library, web review](https://github.com/mandiant/capa)
  - Dynamic: [CAPE 2 sandbox service](https://github.com/kevoreilly/CAPEv2) produces json, [reviewed in capa web](https://cloud.google.com/blog/topics/threat-intelligence/dynamic-capa-executable-behavior-cape-sandbox/)

> [Image] Graphic 13

malware-behavior

> [Image] Graphic 15

malware-method

> [Image] Graphic 9

malware-objective

> [Image] Graphic 11

Malware(ext.)

COMPANY CONFIDENTIAL

## Slide 9

5. OCA Kestrel – Hunting in Alert Systems

- SCO
- Cyber-Observables

- [Kestrel is a language](https://kestrel.readthedocs.io/en/latest/overview/index.html) to compose [hunt-flows with standard hunt steps](https://kestrel.readthedocs.io/en/latest/language/tac.html#hunt-flow) that run across many data sources and data types, including:
  - [Stix-Shifter in 35 different Systems](https://stix-shifter.readthedocs.io/en/latest/CONNECTORS.html)
  - [OCSF – the standard for Alert Systems](https://schema.ocsf.io/1.5.0/?extensions=)
  - [Open Telemetry – Telemetry standard](https://opentelemetry.io/)
- Kestrel runs in Jupyter Notebooks, and can be saved into a Huntbook format for distribution

> [Image] Graphic 55

> [Image] Graphic 28

oca-network-traffic

oca-software

> [Image] Graphic 51

> [Image] Graphic 61

oca-process

oca-geo

> [Image] Graphic 34

> [Image] Graphic 21

oca-network-traffic-ext.

oca-event

> [Image] Graphic 5

> [Image] Graphic 8

oca-user-acct

oca-asset

COMPANY CONFIDENTIAL

## Slide 10

6. OCA IoB – Midway Between IoC’s and TTP’s

- SDO
- Domain Objects

> [Image] Graphic 14

> [Image] Graphic 11

oca-course-of-action-playbook-ext

- [IoC’s are static, low-level and easy to change, whereas TTP’s are very high-level and rather abstract](https://opencybersecurityalliance.org/introducing-the-indicators-of-behavior-iob-sub-project/)
- Indicators of Behavior (IoB):
  - [Captures dynamic pattens](https://github.com/opencybersecurityalliance/oca-iob/blob/main/Presentations/TIPS_2025_IOB_WORKSHOP/IOB%20Workshop%20TIPS.pdf)
  - [Proactive detection](https://github.com/opencybersecurityalliance/oca-iob/blob/main/Presentations/TIPS_2025_IOB_WORKSHOP/IOB%20Workshop%20TIPS.pdf)
  - [Contextual and correlatable](https://github.com/opencybersecurityalliance/oca-iob/blob/main/Presentations/TIPS_2025_IOB_WORKSHOP/IOB%20Workshop%20TIPS.pdf)
  - [Machine Readable and Shareable](https://github.com/opencybersecurityalliance/oca-iob/blob/main/Presentations/TIPS_2025_IOB_WORKSHOP/IOB%20Workshop%20TIPS.pdf)
  - [Can drive actions and CACAO playbooks](https://github.com/opencybersecurityalliance/oca-iob/blob/main/Presentations/TIPS_2025_IOB_WORKSHOP/IOB%20Workshop%20TIPS.pdf)

oca-behavior

> [Image] Graphic 59

> [Image] Graphic 36

oca-playbook

oca-high-value-tool

> [Image] Graphic 19

> [Image] Graphic 16

oca-detector

oca-detection

- SCO
- Cyber-Observables

> [Image] Graphic 22

> [Image] Graphic 57

oca-finding

oca-ttp-tagging

COMPANY CONFIDENTIAL

## Slide 11

5. CTiD Attack-Flow – Strategic Flow of TTP’s

- SDO
- Domain Objects

- [Attack Flow moves defenders from tracking individual adversary behaviors, to tracking the sequences of adversary behaviors that move them to their goals](https://center-for-threat-informed-defense.github.io/attack-flow/overview/)
- [Attack flows help defenders understand, share, and make threat-informed decisions based on the sequence of actions in a cyber-attack](https://ctid.mitre.org/projects/attack-flow/).
- [Attack Flow Builder is a user interface that can be installed](https://center-for-threat-informed-defense.github.io/attack-flow/ui/?src=..%2fcorpus%2fCISA%20AA22-138B%20VMWare%20Workspace%20%28TA2%29.afb)

> [Image] Graphic 16

> [Image] Graphic 18

attack-flow

attack-condition

> [Image] Graphic 10

> [Image] Graphic 6

attack-action

attack-operator

> [Image] Graphic 14

attack-asset

Icons still to be done

COMPANY CONFIDENTIAL

## Slide 12

6. US DoD – Incident Mgmt. – Orthogonal to All

- OS-Threat
- Evidence Model

- SDO
- Domain Objects

- [US DoD Cybercrime Unit](https://github.com/dod-cyber-crime-center) created a set of extensions for Stix, to extend [Incident Mgmt., where focus was to document the sequence of events, tasks and the impacts of many types](https://github.com/dod-cyber-crime-center/cti-stix-common-objects/blob/main/extension-definition-specifications/incident-core/Incident%20Extension%20Suite.adoc)
- [OS-Threat extended that extension to include an Evidence Model, for use in Analysis of Competing Hypothesis,](https://github.com/os-threat/cti-stix-common-objects/blob/main/extension-definition-specifications/incident-core/Incident%20Extension%20Suite.adoc)
- [OS-Threat has also added Evidence, Behaviours and Attack-Flow to Incident](https://github.com/os-threat/cti-stix-common-objects/blob/main/extension-definition-specifications/incident-core/Incident%20Extension%20Suite.adoc)
- An Incident can be about or include any other protocol e.g. CACAO, D3FEND etc.

> [Image] Graphic 34

> [Image] Graphic 7

incident

sighting-context

> [Image] Graphic 9

> [Image] Graphic 32

event

sighting-framework

> [Image] Graphic 12

> [Image] Graphic 23

task

sighting-hunt

> [Image] Graphic 2

> [Image] Graphic 26

impact

sighting-alert

> [Image] Graphic 19

> [Image] Graphic 28

sequence

sighting-enrichment

COMPANY CONFIDENTIAL

## Slide 13

World’s Most Powerful Stix Incident Description

Stix 2.1 - Multi-Level, Incident Description

Strategy

CTiD Attack Flow

Flowchart of Attack

Mitre AI Atlas

Malware MBC OBM’s

Mitre ATT&CK TTP’s

Malware Objectives, Behaviours, Methods

AI Tactics, Techniques & Mitigations

Tactics, Techniques & Procedures

US DoD Incident Management

OCA Indicators of Behaviour

Playbooks Mitigating Dynamic Patterns

Level of Abstraction

Stix Threat Intelligence

Indicators of Compromise

OCA Kestrel & Stix-Shifter

Hunting in OCSF & Open Telemetry

Raw IoC’s

~140 Concepts

COMPANY CONFIDENTIAL

## Slide 14

Bridge to Existing SIEM’s, to Get Distilled, Prioritised Events

Starting with OCSF (Open Cybersecurity Schema Framework), 190 vendors

COMPANY CONFIDENTIAL

## Slide 15

OCSF.io an Event Model Designed for Data Lakes

- [OCSF is an open-source standard for structuring cybersecurity event data.](https://ocsf.io/)
- [It defines the categories, event classes, data types, and attributes of security telemetry in a standard way, regardless of the vendor generating it.](https://www.databahn.ai/blog/what-is-ocsf-and-why-normalize-security-data-now)
- [The schema is updated bi-annually, and published online](https://schema.ocsf.io/)
- [OCSF is supported by 190 vendors](https://github.com/ocsf/.github/blob/main/profile/Contributors.md)
- [OCSF is critical for multi-vendor threat detection](https://aws.amazon.com/blogs/opensource/from-data-chaos-to-cohesion-how-ocsf-is-optimizing-cyber-threat-detection/)

![Slide 15 Image 63](os_triage_incident_management_files/image63.png)

COMPANY CONFIDENTIAL

## Slide 16

Integrating 3rd-Party Open Source Applications

CACAO Roaster, CACAO SOARCA, Mitre D3FEND, and Mitre CALDERA

COMPANY CONFIDENTIAL

## Slide 17

OCA CACAO Roaster – Design workflows

![Slide 17 Image 64](os_triage_incident_management_files/image64.png)

- [The OCA CACAO Roaster subproject is an open-source, community-driven web application that can be used to design, generate, modify, store, digitally sign and verify OASIS CACAO playbooks.](https://opencybersecurityalliance.org/cacao-roaster/)
- [OCA CACAO Roaster is a simple web app](https://github.com/opencybersecurityalliance/cacao-roaster)
- [OCA CACAO Roaster integrates with SOARCA CACAO](https://opencybersecurityalliance.org/announcing-cacao-roaster-v1-3-0/)

![Slide 17 Image 65](os_triage_incident_management_files/image65.png)

COMPANY CONFIDENTIAL

## Slide 18

SOARCA CACAO – Orchestration Server

- [CACAO playbook orchestration server, including OASIS Open C2, driven through API's](https://cossas.github.io/SOARCA/docs/concepts/)
- [SOARCA is part of the TNO group and is designed to make full use of the CACAO playbook standard](https://www.tno.nl/en/newsroom/insights/2024/10/cybersecurity-soarca/)
- [CACAO Roaster is integrated with CACAO SOARCA, so that they work together](https://cossas.github.io/SOARCA/blog/2024/05/14/automating-security-responses-introducing-conditional-logic-support-in-soarca-demo/)
- SOARCA is a server and has no UI

![Slide 18 Image 66](os_triage_incident_management_files/image66.png)

COMPANY CONFIDENTIAL

## Slide 19

D3FEND - Cyber Attack-Defence (CAD) tool

![Slide 19 Image 67](os_triage_incident_management_files/image67.png)

- [D3FEND is a knowledge graph, of cybersecurity countermeasure techniques, based on an ontology](https://www.mitre.org/news-insights/news-release/mitre-launches-d3fend-10-milestone-cybersecurity-ontology).
- [D3FEND is a catalogue of defensive cybersecurity techniques and their relationships to offensive/adversary techniques (ATT&CK)](https://d3fend.mitre.org/)
- [A CAD graph represents a specific incident, grounded in the D3FEND ontology, and is a powerful tool](https://d3fend.mitre.org/cad/)
- CAD is an iFrame, so CMS hosted, as one of the tabs in the Incident UI

![Slide 19 Image 68](os_triage_incident_management_files/image68.png)

COMPANY CONFIDENTIAL

## Slide 20

Mitre Caldera - Automated Adversary Emulation

![Slide 20 Image 69](os_triage_incident_management_files/image69.png)

- [Caldera reduces the amount of time and resources needed to test systems for vulnerabilities to Mitre ATT&CK TTP’s.](https://caldera.mitre.org/)
- [Caldera is a framework, with 17 plugins, each with a specific role that act on agents deployed on assets.](https://caldera.readthedocs.io/en/latest/Plugin-library.html)
- [Caldera framework is simple to install](https://github.com/mitre/caldera)
- [Caldera has a user interface that enables one to run Adversary Emulation](https://www.youtube.com/watch?v=W7fi0RVYiJE)
- Caldera can run in an OS-Threat app tab

![Slide 20 Image 70](os_triage_incident_management_files/image70.png)

## Slide 21

Integrating Security Posture ofCritical Enterprises -CISA CSET

NIST Security Controls for Governance of Cybersecurity

COMPANY CONFIDENTIAL

## Slide 22

CISA CSET- Security Posture of Critical Enterprises

![Slide 22 Image 71](os_triage_incident_management_files/image71.png)

- [The Cyber Security Evaluation Tool (CSET) provides a systematic, disciplined, and repeatable approach for evaluating an organization’s security posture.](https://www.cisa.gov/resources-tools/services/cyber-security-evaluation-tool-cset)
- CSET is a desktop software tool that guides asset owners and operators through a step-by-step process to evaluate industrial control system (ICS) and information technology (IT) network security practices.
- [Users can evaluate their own cybersecurity stance using many recognized government and industry standards and recommendations](https://www.youtube.com/watch?v=B3xAh4iSRO0).

## Slide 23

Integrating an Open Source Malware Tool-Bench

Capa Python web app, CAPE V2 sandboxes, and NSA Ghidra reverse engineering

COMPANY CONFIDENTIAL

## Slide 24

Capa- Static Analysis of Malware

- [Capa is a Python library](https://github.com/mandiant/capa) that does [static analysis of malware](https://mandiant.github.io/capa/), incl.:
  - ATT&CK Tactics and Techniques
  - MCB Objectives and Behaviors
- [Capa is based on rule logic](https://github.com/mandiant/capa-rules/tree/master)
- [Capa has a simple web ui that displays analysis json’s](https://github.com/mandiant/capa/tree/master?tab=readme-ov-file#capa-explorer-web)
- [The web ui can also analyse CAPE json for dynamic analysis](https://cloud.google.com/blog/topics/threat-intelligence/dynamic-capa-executable-behavior-cape-sandbox)
- [Capa can also get input from NSA’s Ghidra](https://cloud.google.com/blog/topics/threat-intelligence/capa-harnesses-ghidra/) a software reverse engineering (SRE) framework
- [Ghidra is created](https://github.com/NationalSecurityAgency/ghidra) and maintained by the NSA. [Warning it has vulnerabilities](https://github.com/NationalSecurityAgency/ghidra/security/advisories) (Max?)

![Slide 24 Image 72](os_triage_incident_management_files/image72.png)

![Slide 24 Image 73](os_triage_incident_management_files/image73.png)

[https://cyberuniversity.tech/ctf/thm/capa-the-basics](https://cyberuniversity.tech/ctf/thm/capa-the-basics)

## Slide 25

CAPE v2- Dynamic Analysis of Malware

![Slide 25 Image 74](os_triage_incident_management_files/image74.png)

- [CAPE is a malware sandbox, used to execute malicious files in an isolated environment whilst instrumenting their dynamic behaviour and collecting forensic artefacts.](https://github.com/kevoreilly/CAPEv2)
- [CAPE has an online example](https://capesandbox.com/analysis/) with a [comprehensive help](https://capev2.readthedocs.io/en/latest/installation/index.html) system
- [Much of the functionality of CAPE is contained within the monitor](https://github.com/kevoreilly/capemon)
- [CAPE output can be analysed in capa web UI](https://cloud.google.com/blog/topics/threat-intelligence/dynamic-capa-executable-behavior-cape-sandbox)

![Slide 25 Image 75](os_triage_incident_management_files/image75.png)

## Slide 26

GHIDRA- Reverse Engineering of Malware

![Slide 26 Image 76](os_triage_incident_management_files/image76.png)

- [Ghidra is a reverse engineering tool developed by the NSA, while its Eclipse interface is clunkier than paid tools, it has all of the major functionality](https://github.com/NationalSecurityAgency/ghidra)
- Ghidra can integrate with capa, and produce MBC OBM’s
- [Ghidra is a g/w for NSA](https://github.com/NationalSecurityAgency/ghidra/security/advisories), so it needs to be isolated in a sandbox, which then hosts the VirtualBox

## Slide 27

OS-Triage Launch Platform

The World’s Best Swiss Army Knife for Cybersecurity Pro’s, by a long way

## Slide 28

World Leading Capability on Launch

- CISA CSET
- Self- Evaluation of Security Posture

Defence

Mitre D3FEND

Attack Tests

Mitre CALDERA

- Malware Analysis
- Tool-Bench

OASIS CACAO Protocol

Actions

Definition & Execution of Playbooks

CACAO Playbook Execution

Static Analysis

![Slide 28 Image 77](os_triage_incident_management_files/image77.png)

Strategy

Flowchart of Attack

CTiD Attack Flow

Tactics, Techniques & Procedures

Mitre ATT&CK TTP’s

US DoD Incident Management

AI Tactics, Techniques & Mitigations

Mitre AI Atlas

Dynamic Analysis

![Slide 28 Image 78](os_triage_incident_management_files/image78.jpeg)

Malware Objectives, Behaviours, Methods

Malware MBC OBM’s

Patterns

Patterns and Auto Responses

OCA Indicators of Behaviour

> [Image] Graphic 105

Indicators of Compromise

Stix Threat Intelligence

Reverse Engineering

Hunting in OCSF & Open Telemetry

OCA Kestrel

Raw IoC’s

![Slide 28 Image 80](os_triage_incident_management_files/image80.png)

OASIS Stix 2.1 Protocol

OCSF.io

Alerts
