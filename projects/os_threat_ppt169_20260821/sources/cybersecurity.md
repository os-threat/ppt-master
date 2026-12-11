# Cybersecurity


## 1. Monitoring and observability

Monitoring and observability sit above the data rather than inside it. Security monitoring is the ongoing practice of watching known signals for known attack and failure conditions, and cybersecurity monitoring extends that practice across the full environment. Observability describes what a team can do with the data layer: ask new questions without shipping new instrumentation first. Telemetry is the raw material all three consume, which the table below summarizes.

**Table 1.** Telemetry, logging, monitoring, and observability.

| Concept | What it is | What it answers | Where it lives here |
| --- | --- | --- | --- |
| Telemetry | The continuous stream of security-relevant signals an environment emits | What raw evidence exists about activity in the environment | This entire page |
| Logging | The practice of recording discrete events, producing one telemetry shape | What happened, recorded event by event | Types and sources, plus retention economics |
| Monitoring | Watching known signals for known conditions and alerting on them | Is something known-bad happening right now | The security monitoring practice pages |
| Observability | The discipline of querying telemetry to explain unforeseen conditions | Why is this happening, including unknown unknowns | The security observability page |

Telemetry is the data layer, logging produces one of its shapes, and monitoring and observability are practices built on top of it.

### 1.1 Types and sources of security telemetry

Security telemetry takes four common shapes and comes from at least five domains. No single shape or domain sees a whole attack, so coverage planning starts with a map of what each source can and cannot show.

### 1.2 The MELT taxonomy

The industry shorthand for telemetry's shapes is MELT: metrics, events, logs, and traces.

- **Metrics** are numeric measurements sampled over time, such as authentication failures per minute on a VPN concentrator. They are compact and cheap to retain, which suits baselines and trend detection.
- **Events** are discrete records of something happening at a point in time, such as a process launching or a firewall blocking a connection. Most detection logic runs on events.
- **Logs** are timestamped records emitted by operating systems, applications, and services, from Windows event logs to cloud audit trails. They carry the richest context and the largest storage bill.
- **Traces** follow a single request or transaction across distributed services. In security work they help reconstruct how one action propagated through connected systems.

### 1.3 Telemetry by domain

- **Endpoint and EDR telemetry.** Process starts, file and registry changes, module loads, and script activity captured by host agents. It is the richest view of on-host behavior, and it exists only where an agent is installed and running.
- **Network telemetry.** Flow records such as NetFlow and IPFIX, DNS queries, and TLS handshake attributes, typically extracted as metadata rather than full packets. Because sensors sit on taps and mirror ports instead of hosts, network traffic analysis sees unmanaged and transient devices that agent-based tooling cannot.
- **Cloud telemetry.** Control-plane audit logs, flow logs, and workload signals from infrastructure and SaaS platforms. It is the system of record for cloud security, with one caveat developed later: providers filter or sample some log types by default.
- **Identity telemetry.** Sign-in and audit records from directories, identity providers, SaaS applications, privileged access management, and federation services. Coverage must extend to non-human identities, including service accounts, API keys, and AI agents, which is the data foundation identity threat detection and response builds on.
- **XDR and MDR telemetry.** XDR platforms correlate telemetry across several domains into unified detections, and MDR providers run their detection service on whatever telemetry a customer environment produces. Both consume the domains above rather than adding a new one.

Alert and inspection data rounds out the picture. Firewalls and intrusion detection and prevention systems emit verdicts and detections of their own, and they remain staple network security sources even though they observe rather than reconstruct behavior.

One surface is genuinely new. The 2026 DBIR found that 45% of employees are regular AI users on corporate devices, up from 15% a year earlier (2026 DBIR executive summary). Browser and AI-tool usage telemetry is becoming a first-class source as a result, because unsanctioned AI use concentrates exactly where traditional agents look least.

**Table 2.** Five telemetry domains, what each uniquely reveals, and the coverage gap each leaves when used alone.

| Domain | Representative sources | What it uniquely reveals | Common gap |
| --- | --- | --- | --- |
| Endpoint | EDR agents and operating system event logs | Process-level behavior on managed hosts | No agent means no data: unmanaged devices are invisible |
| Network | NetFlow and IPFIX, DNS, TLS metadata from taps and mirrors | Activity of every device that touches the wire, managed or not | Encrypted payloads limit inspection to metadata |
| Cloud | Control-plane audit logs, flow logs, workload signals | Every management action and API call in the tenant | Provider-side filtering and sampling of some log types |
| Identity | Identity provider sign-ins, directory changes, privileged access and federation events | Which human or machine identity authenticated, from where, to what | Non-human identities often go unmonitored |
| Application | Audit trails, web server logs, web application firewall events | Business-logic abuse invisible to infrastructure layers | Inconsistent instrumentation across custom software |

### 1.4 How security telemetry works

Raw signals become usable telemetry through a pipeline: collect, transmit, normalize, route, store, analyze. Each stage is a design decision, and several stages are attack surfaces in their own right.

Collection happens through agents on hosts, sensors on network taps and mirror ports, API polling against cloud and SaaS platforms, and streaming exporters built into modern software. Tap-based collection is notable because it is passive: a sensor observing a mirror port needs nothing installed on the endpoint, which gives defenders a channel attackers cannot easily reach from a compromised host. Transmission then moves data toward analytics with batching, buffering, and back-pressure so bursts do not silently drop events.

End to end, the flow looks like this:

1. Instrument sources with agents, sensors, exporters, and API integrations.
2. Collect events, metrics, logs, and traces continuously.
3. Transmit with batching, buffering, and back-pressure controls.
4. Normalize everything into one shared schema.
5. Route each stream to analytics, storage, or both.
6. Store by tier: hot, warm, and cold.
7. Analyze for detections, investigations, and hunts.

```mermaid
flowchart LR
  Collect["Collect<br/>agents, taps and mirror ports,<br/>API polling, streaming exporters"]
  Transmit["Transmit<br/>batching, buffering,<br/>and back-pressure"]
  Normalize["Normalize<br/>OCSF, OpenTelemetry,<br/>ECS, CIM"]
  Route["Route<br/>filter, enrich,<br/>and direct each stream"]
  Store["Store<br/>hot, warm,<br/>and cold tiers"]
  Analyze["Analyze<br/>detection, investigation,<br/>and hunting"]

  Collect -->|"raw signals"| Transmit
  Transmit -->|"buffered streams"| Normalize
  Normalize -->|"joinable records"| Route
  Route -->|"tiered streams"| Store
  Store -->|"queryable telemetry"| Analyze
```

**Figure 1.** Six stages turn raw signals from every domain into normalized, tiered, and analyzable security telemetry.

Normalization is what makes telemetry from different producers joinable. The Open Cybersecurity Schema Framework (OCSF) gives security events a shared, vendor-neutral structure. OpenTelemetry standardizes how software is instrumented and how its metrics, logs, and traces are exported, and the project maintains dedicated security guidance for hardening its collector components. Elastic Common Schema (ECS) and the Common Information Model (CIM) pursue the same goal within their own ecosystems. All four are properties of what the data looks like once normalized, not analytics tools.

From there the data reaches an analytics tier. A SIEM correlates normalized telemetry against rules and behavioral models to produce alerts, and this page stops at its front door. The open-ended querying and investigation practice that runs on the same data layer belongs to the observability discipline, which owns that work.

Measuring the telemetry itself keeps the pipeline honest. Four measures dominate: coverage, meaning which detection-framework techniques your sources can evidence, ingest volume and its cost, latency from event generation to analysis, and completeness, meaning streams arrive without gaps or silent drops. Weak numbers on any of the four surface later as blind spots. Track them per source, not as one global average.

## 2. Cybersecurity Security Operations Centre -> Tools, Cybersecurity Professionals and Processes

*Cybersecurity jargon busting: MDR, SOC, EDR, XDR, SOAR and SIEM*

### 2.1 What is EDR?

Endpoint detection and response (EDR) is a solution designed to detect and investigate cyber threats on endpoint devices such as PCs, laptops or servers. In contrast to anti-virus software, EDR doesn’t just detect cyber threats by scanning files for virus signatures, but also by looking at the behaviour of endpoint devices. When suspicious behaviour is detected, the tool alerts the IT security team and suggests remediation actions. The EDR tool can also provide automated mitigation responses such as endpoint isolation.

EDR includes:

- Endpoint monitoring and event logging
- Data search, investigation and threat hunting
- Suspicious activity detection
- The ability to suggest remediation actions
- Automated mitigation response

### 2.2 What is XDR?

Extended detection and response (XDR) is the evolution of the EDR solution. XDR extends the detection scope beyond endpoints – providing detection, analysis, and response across multiple data sources. XDR collects data and analyses the behaviour of all IT layers and applications. In addition to endpoints, this includes network components and cloud services. This way, XDR creates a holistic view of IT security and possible cyber threats, which simplifies investigation and response activities.

XDR includes:

- The monitoring of data sources from different domains
- Data search, investigation and threat hunting over multiple domains
- Threat-oriented event analysis
- Suspicious activity detection
- The ability to suggest remediation actions
- Enhanced automated mitigation response

### 2.3 What is a SIEM?

A Security information and event management (SIEM) is a solution that allows organisations to centralise, correlate and analyse data across the IT network to detect security issues. The main capabilities of the SIEM cover log management and centralisation, security event detection, and reporting and search capabilities. It enables analysts to examine log and event data, and also allows them to track and log security data for compliance and audit purposes.

A SIEM solution enables IT security teams to:

- Collect and correlate log data
- Use data to identify, categorise, and analyse incidents and events
- Consolidate multi-domain data in a central platform
- Generate alerts and reports
- Support incident response
- Store log data for compliance and audit purposes

### 2.4 What is SOAR?

Security orchestration, automation and response (SOAR) is a solution that complements and supports SIEM platforms. SOAR aims to enrich event data, simplify the identification of critical incidents, and automate response actions to specific events or triggers. The aim is to escalate threats only when human intervention is required.

SOAR solutions enable IT security teams to:

- Collect information about security threats from various sources and make these available centrally
- Automate their reaction to security threats
- Minimise human intervention

### 2.5 What’s the difference between SIEM and SOAR?

Both solutions collect security information from multiple domains. However, their main functions are quite different. SIEM focuses on analysing collected data, detecting threats and alerting. On the other hand, SOAR focuses on generating automated responses to information collected. SIEM solutions are very good at detecting cyber-attacks, but they require manual intervention by security analysts to defend against them. SOAR can work much more independently.

### 2.6 What’s the difference between XDR and SIEM/SOAR?

SIEM collects, aggregates, analyses and stores large amounts of log data from various domains. This allows security teams to apply different use cases to the data – including using it for compliance and audit purposes. SIEM solutions require a lot of implementation effort and fine-tuning. They can alert analysts, but don’t include automated response actions.

By contrast, XDR integrates a suite of investigation tools, behavioural analytics and automated remediation into a single platform. Its focus is on advanced threat detection and creating tailored responses. It’s worth noting that XDR doesn’t have the logging, retention or compliance capabilities of a SIEM.

SOAR provides orchestration capabilities that help IT security teams optimise resources and prioritise activities. Typically, the XDR solution has none of these capabilities.

### 2.7 What is MDR?

Managed detection and response (MDR) is a service that includes security monitoring and analysis, as well as an element of threat response. Although software is important here, the key to a successful MDR service is having highly skilled analysts on board. This is typically the difference between success and failure.

MDR includes:

- IT security analysts
- Processes
- IT security tools
- Continuous security monitoring
- Threat hunting
- Threat and alert prioritisation
- Security analysis
- Security response actions

### 2.8 What is a SOC?

The security operations centre (SOC) is a central control centre designed to protect organisations’ IT infrastructure. The SOC is responsible for monitoring security-relevant systems. It also analyses and qualifies threats, as well as initialising and supporting incident response actions. SOC analysts typically work together with cyber-security experts from other areas in coordinated processes using specialised tools.

A typical SOC includes:

- A central control centre
- IT security analysts
- Processes
- IT security tools
- Various IT security services


### 2.9 The bottom line

![Tools, Analysts and Processes](./img/Cybersecurity_Tools_Analysts_and_Processes.png "Tools, Analysts and Processes")

**Figure 2.** Of course, the above definitions aren’t cut-and-dried. Their features can vary slightly based on different managed security service providers. Often, we see that the tools (EDR, XDR, SIEM, SOAR) have some overlapping features and functionality. But regardless, they need specialised experts to operate them to ensure reliable, efficient results.
