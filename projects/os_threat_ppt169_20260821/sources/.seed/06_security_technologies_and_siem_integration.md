# Security Technologies and SIEM Integration

## Overview

This document explains six complementary security technologies:

| Technology | Primary question |
|---|---|
| **EPP** | Can I **stop the threat** on the endpoint? |
| **EDR** | What **happened on the endpoint**, and how do I respond? |
| **XDR** | Is this activity part of a **larger attack across systems**? |
| **Zero Trust** | **Should this user/device be allowed** to access this resource? |
| **CNAPP** | Is my **cloud application and infrastructure secure**? |
| **SASE** | How do I provide **secure connectivity and access** from anywhere? |

These technologies overlap, but they operate at different layers. A SIEM sits above them as a central platform for collecting, normalising, correlating, searching and retaining security events.

---

# 1. Endpoint Protection Platform — EPP

## Definition

An **Endpoint Protection Platform (EPP)** protects endpoints such as workstations, laptops and servers against malicious activity.

Modern EPP typically combines:

- Malware and signature detection
- Behavioural detection
- Machine learning
- Exploit prevention
- Ransomware protection
- Application control
- Device control
- Host firewall
- Web protection
- Threat intelligence

The primary objective is **prevention**.

## How EPP works

```mermaid
flowchart LR
    ACTIVITY["File / Process / Network Activity"]
    ACTIVITY --> INSPECT["Inspect"]
    INSPECT --> ANALYSE["Analyse"]
    INTEL["Threat Intelligence"] --> ANALYSE
    POLICY["Security Policy"] --> ANALYSE
    ANALYSE --> DECISION{"Threat?"}

    DECISION -->|No| ALLOW["Allow"]
    DECISION -->|Yes| PREVENT["Prevent"]

    PREVENT --> QUARANTINE["Quarantine"]
    PREVENT --> TERMINATE["Terminate Process"]
    PREVENT --> BLOCK["Block Activity"]

    PREVENT --> EVENT["Security Event"]
```

## EPP architecture

```mermaid
flowchart TB
    subgraph ENDPOINTS["Protected Endpoints"]
        W["Workstation"]
        L["Laptop"]
        S["Server"]
    end

    subgraph EPP["EPP Platform"]
        AGENT["Endpoint Agent"]
        PREVENT["Prevention Engine"]
        ML["ML / Behaviour Analysis"]
        POLICY["Policy Management"]
        INTEL["Threat Intelligence"]
    end

    CLOUD["EPP Management Platform"]
    SIEM["SIEM"]

    W --> AGENT
    L --> AGENT
    S --> AGENT

    AGENT --> PREVENT
    AGENT --> ML
    CLOUD --> POLICY
    CLOUD --> INTEL
    POLICY --> AGENT
    INTEL --> PREVENT
    ML --> PREVENT

    PREVENT --> EVENT["Detection / Prevention Event"]
    EVENT --> SIEM
```

## What EPP sends to a SIEM

Typical events include:

- Malware detected
- Malware blocked
- File quarantined
- Process terminated
- Exploit blocked
- Ransomware behaviour detected
- Malicious URL blocked
- Policy violation
- Device control event
- Endpoint security status

The SIEM can correlate these events with identity, network and cloud activity.

---

# 2. Endpoint Detection and Response — EDR

## Definition

**Endpoint Detection and Response (EDR)** continuously monitors endpoint activity, collects detailed telemetry, detects suspicious behaviour and provides investigation and response capabilities.

EDR focuses heavily on understanding **what happened**.

Typical telemetry includes:

- Processes
- Command lines
- Files
- Registry activity
- Network connections
- Users
- Authentication
- Persistence mechanisms
- Process trees
- Parent/child process relationships

## How EDR works

```mermaid
flowchart LR
    ACTIVITY["Endpoint Activity"]
    --> COLLECT["Collect Telemetry"]
    --> ANALYSE["Behaviour Analysis"]

    ANALYSE --> DECISION{"Suspicious?"}

    DECISION -->|No| STORE["Store / Continue Monitoring"]
    DECISION -->|Yes| ALERT["Create Detection"]

    ALERT --> TIMELINE["Build Attack Timeline"]
    TIMELINE --> HUNT["Threat Hunting"]
    HUNT --> RESPONSE["Response"]

    RESPONSE --> ISOLATE["Isolate Host"]
    RESPONSE --> KILL["Kill Process"]
    RESPONSE --> REMOVE["Remove Artifact"]
    RESPONSE --> REMEDIATE["Remediate"]

    ALERT --> SIEM["SIEM Event"]
```

## EDR architecture

```mermaid
flowchart TB
    subgraph ENDPOINTS["Endpoints"]
        W["Workstation"]
        L["Laptop"]
        S["Server"]
    end

    AGENT["EDR Agent"]

    subgraph PLATFORM["EDR Platform"]
        COLLECT["Telemetry Collection"]
        ANALYTICS["Detection / Analytics"]
        SEARCH["Threat Hunting"]
        CASE["Investigation / Cases"]
        RESPONSE["Response Controls"]
    end

    SOC["SOC / Security Analyst"]
    SIEM["SIEM"]

    W --> AGENT
    L --> AGENT
    S --> AGENT

    AGENT --> COLLECT
    COLLECT --> ANALYTICS
    COLLECT --> SEARCH
    ANALYTICS --> CASE

    SOC --> SEARCH
    SOC --> CASE
    SOC --> RESPONSE
    RESPONSE --> AGENT

    COLLECT --> SIEM
    ANALYTICS --> SIEM
```

## What EDR sends to a SIEM

EDR can provide much richer telemetry than traditional antivirus:

- Process creation
- Command execution
- Process ancestry
- File creation/modification
- Registry changes
- Network connections
- DNS activity
- Authentication activity
- Persistence mechanisms
- Detection alerts
- Host isolation events
- Response actions

A SIEM can combine this with events from firewalls, identity systems, email and cloud services.

---

# 3. Extended Detection and Response — XDR

## Definition

**Extended Detection and Response (XDR)** extends endpoint detection into multiple security domains.

XDR can ingest and correlate telemetry from:

- Endpoints
- Identity
- Network
- Email
- Cloud
- SaaS
- Applications

The important capability is **cross-domain correlation**.

## How XDR works

```mermaid
flowchart LR
    E["Endpoint Event"]
    I["Identity Event"]
    N["Network Event"]
    M["Email Event"]
    C["Cloud Event"]

    E --> CORR["Correlation Engine"]
    I --> CORR
    N --> CORR
    M --> CORR
    C --> CORR

    CORR --> GRAPH["Attack / Entity Relationship Graph"]
    GRAPH --> SCORE["Risk / Confidence Analysis"]
    SCORE --> INCIDENT["Unified Incident"]

    INCIDENT --> RESPONSE["Response Orchestration"]

    RESPONSE --> EP["Isolate Endpoint"]
    RESPONSE --> ID["Disable / Challenge Identity"]
    RESPONSE --> NET["Block Network Indicator"]
    RESPONSE --> MAIL["Remove Malicious Email"]
    RESPONSE --> CLOUD["Protect Cloud Resource"]

    INCIDENT --> SIEM["SIEM"]
```

## XDR architecture

```mermaid
flowchart TB
    subgraph SOURCES["Security Sources"]
        E["Endpoints"]
        I["Identity"]
        N["Network"]
        M["Email"]
        C["Cloud"]
        S["SaaS / Applications"]
    end

    subgraph XDR["XDR Platform"]
        INGEST["Telemetry Ingestion"]
        NORMAL["Normalisation"]
        CORRELATE["Cross-Domain Correlation"]
        DETECT["Detection Engine"]
        GRAPH["Attack / Entity Graph"]
        RESPONSE["Response Orchestration"]
    end

    SOC["SOC"]
    SIEM["SIEM"]

    E --> INGEST
    I --> INGEST
    N --> INGEST
    M --> INGEST
    C --> INGEST
    S --> INGEST

    INGEST --> NORMAL
    NORMAL --> CORRELATE
    CORRELATE --> DETECT
    DETECT --> GRAPH

    GRAPH --> SOC
    SOC --> RESPONSE

    RESPONSE --> E
    RESPONSE --> I
    RESPONSE --> N
    RESPONSE --> M
    RESPONSE --> C

    DETECT --> SIEM
    GRAPH --> SIEM
```

## XDR and SIEM relationship

XDR and SIEM can appear similar because both correlate security events.

A useful distinction is:

**XDR generally provides:**

- Security-domain-specific telemetry
- Built-in detections
- Attack-chain correlation
- Security investigation
- Automated security response

**SIEM generally provides:**

- Broad ingestion from many vendors and systems
- Centralised event storage
- Cross-enterprise correlation
- Log search
- Compliance and auditing
- Long-term retention
- Security analytics
- SOC workflows

They can therefore operate **together rather than being mutually exclusive**.

---

# 4. Zero Trust

## Definition

**Zero Trust** is an access-security architecture based on the principle that access should not be automatically trusted simply because a user or device is inside a corporate network.

Access decisions consider factors such as:

- User identity
- Authentication strength
- Device identity
- Device security posture
- Application
- Resource
- Location
- Time
- Behaviour
- Risk
- Policy

The objective is **least-privilege, continuously evaluated access**.

## How Zero Trust works

```mermaid
flowchart TD
    REQUEST["Access Request"]
    --> IDENTIFY["Identify User / Device"]
    --> AUTH["Authenticate"]
    --> POSTURE["Check Device Posture"]
    --> CONTEXT["Evaluate Context"]
    --> RISK["Evaluate Risk"]

    IDP["Identity Provider"] --> AUTH
    DEVICE["Device Security"] --> POSTURE
    SIGNALS["Risk Signals"] --> RISK

    RISK --> DECISION{"Policy Decision"}

    DECISION -->|Allow| ACCESS["Grant Appropriate Access"]
    DECISION -->|Step Up| MFA["Additional Verification"]
    DECISION -->|Deny| DENY["Access Denied"]

    ACCESS --> MONITOR["Continuous Monitoring"]
    MONITOR --> CHANGE{"Risk Changes?"}

    CHANGE -->|No| ACCESS
    CHANGE -->|Yes| RISK

    DECISION --> SIEM["Access Decision Event"]
```

## Zero Trust architecture

```mermaid
flowchart LR
    USER["User"]
    DEVICE["Device"]
    APP["Application"]
    RESOURCE["Protected Resource"]

    USER --> POLICY["Policy Decision Point"]
    DEVICE --> POLICY
    APP --> POLICY

    IDENTITY["Identity Provider"] --> POLICY
    POSTURE["Device Posture"] --> POLICY
    RISK["Risk / Threat Signals"] --> POLICY
    CONTEXT["Context"] --> POLICY

    POLICY --> DECISION{"Decision"}

    DECISION -->|Allow| ENFORCE["Policy Enforcement Point"]
    DECISION -->|Deny| DENY["Deny"]

    ENFORCE --> RESOURCE

    ENFORCE --> SIEM["SIEM"]
    DENY --> SIEM
```

## What Zero Trust sends to a SIEM

Typical events include:

- Authentication attempts
- MFA events
- Successful/failed access
- Conditional-access decisions
- Device posture changes
- Privilege changes
- Policy violations
- Risk-score changes
- Session termination
- Resource access
- Administrative actions

The SIEM can correlate access events with endpoint and network events.

---

# 5. Cloud-Native Application Protection Platform — CNAPP

## Definition

**Cloud-Native Application Protection Platform (CNAPP)** protects cloud-native applications across their lifecycle.

It can cover:

- Source code
- Infrastructure as Code
- Container images
- Kubernetes
- Virtual machines
- Serverless workloads
- Cloud configuration
- Cloud identities and permissions
- Runtime behaviour
- Cloud data

Common CNAPP capabilities include:

- CSPM — Cloud Security Posture Management
- CWPP — Cloud Workload Protection Platform
- CIEM — Cloud Infrastructure Entitlement Management
- Container security
- Kubernetes security
- IaC security
- Software supply-chain security
- Vulnerability management
- Runtime protection

## How CNAPP works

```mermaid
flowchart LR
    CODE["Source Code"]
    IAC["Infrastructure as Code"]
    IMAGE["Container Image"]

    CODE --> SCAN["Security Scanning"]
    IAC --> SCAN
    IMAGE --> SCAN

    SCAN --> FIX["Developer Remediation"]
    FIX --> DEPLOY["Deploy"]

    DEPLOY --> CLOUD["Cloud Environment"]
    CLOUD --> POSTURE["Cloud Posture Monitoring"]
    CLOUD --> RUNTIME["Runtime Monitoring"]
    CLOUD --> IDENTITY["Identity / Permission Analysis"]

    POSTURE --> DECISION{"Risk / Threat?"}
    RUNTIME --> DECISION
    IDENTITY --> DECISION

    DECISION -->|No| MONITOR["Continue Monitoring"]
    DECISION -->|Yes| RESPONSE["Alert / Block / Remediate"]

    RESPONSE --> SIEM["SIEM"]
```

## CNAPP architecture

```mermaid
flowchart TB
    subgraph DEVELOPMENT["Development"]
        CODE["Source Code"]
        IAC["IaC"]
        IMAGE["Container Images"]
        PIPELINE["CI/CD"]
    end

    subgraph CLOUD["Cloud"]
        VM["VMs"]
        CONTAINER["Containers"]
        K8S["Kubernetes"]
        SERVERLESS["Serverless"]
        DATA["Cloud Data"]
    end

    subgraph CNAPP["CNAPP Platform"]
        CODESEC["Code Security"]
        IACSEC["IaC Security"]
        IMAGESEC["Image Security"]
        CSPM["CSPM"]
        CIEM["CIEM"]
        RUNTIME["Runtime Protection"]
        GRAPH["Cloud Security Graph"]
    end

    SIEM["SIEM"]
    SOC["SOC"]

    CODE --> CODESEC
    IAC --> IACSEC
    IMAGE --> IMAGESEC
    PIPELINE --> CODESEC

    VM --> CSPM
    CONTAINER --> RUNTIME
    K8S --> RUNTIME
    SERVERLESS --> RUNTIME
    DATA --> CSPM

    CSPM --> GRAPH
    CIEM --> GRAPH
    RUNTIME --> GRAPH
    CODESEC --> GRAPH
    IACSEC --> GRAPH
    IMAGESEC --> GRAPH

    GRAPH --> SOC
    GRAPH --> SIEM
```

## What CNAPP sends to a SIEM

Typical events include:

- Cloud misconfiguration
- Vulnerabilities
- Exposed resources
- Excessive permissions
- Identity anomalies
- Container events
- Kubernetes events
- Runtime detections
- Cloud API activity
- Policy violations
- Compliance findings
- Secrets exposure
- Suspicious cloud activity

---

# 6. Secure Access Service Edge — SASE

## Definition

**Secure Access Service Edge (SASE)** is an architecture that combines networking and security capabilities into a cloud-delivered service.

SASE commonly combines:

- SD-WAN
- Secure Web Gateway (SWG)
- Zero Trust Network Access (ZTNA)
- Cloud Access Security Broker (CASB)
- Firewall as a Service (FWaaS)
- DNS security

Instead of requiring all traffic to traverse a central corporate data centre, users and branches can connect to distributed cloud security points of presence.

## How SASE works

```mermaid
flowchart LR
    USER["User / Device"]
    --> POP["SASE Cloud Point of Presence"]

    POP --> ID["Identify User / Device"]
    ID --> POLICY["Apply Security Policy"]

    POLICY --> ROUTE{"Destination"}

    ROUTE -->|Internet| SWG["Secure Web Gateway"]
    ROUTE -->|SaaS| CASB["CASB"]
    ROUTE -->|Private App| ZTNA["ZTNA"]
    ROUTE -->|WAN / Branch| SDWAN["SD-WAN"]

    SWG --> INTERNET["Internet"]
    CASB --> SAAS["SaaS"]
    ZTNA --> APP["Private Application"]
    SDWAN --> CLOUD["Cloud / Data Centre"]

    POLICY --> SIEM["SIEM"]
```

## SASE architecture

```mermaid
flowchart TB
    subgraph USERS["Users and Locations"]
        USER["Remote User"]
        BRANCH["Branch Office"]
        DEVICE["Managed Device"]
    end

    subgraph SASE["SASE Cloud"]
        SDWAN["SD-WAN"]
        ZTNA["ZTNA"]
        SWG["Secure Web Gateway"]
        CASB["CASB"]
        FW["Cloud Firewall"]
        POLICY["Central Policy"]
    end

    subgraph DESTINATIONS["Destinations"]
        WEB["Internet"]
        SAAS["SaaS"]
        PRIVATE["Private Applications"]
        CLOUD["Cloud / Data Centre"]
    end

    SIEM["SIEM"]

    USER --> SASE
    BRANCH --> SASE
    DEVICE --> SASE

    POLICY --> SDWAN
    POLICY --> ZTNA
    POLICY --> SWG
    POLICY --> CASB
    POLICY --> FW

    SDWAN --> CLOUD
    ZTNA --> PRIVATE
    SWG --> WEB
    CASB --> SAAS
    FW --> CLOUD

    SDWAN --> SIEM
    ZTNA --> SIEM
    SWG --> SIEM
    CASB --> SIEM
    FW --> SIEM
```

## What SASE sends to a SIEM

Typical events include:

- Web requests
- DNS requests
- URL filtering
- Malware blocks
- Firewall events
- Network connections
- Application access
- ZTNA access decisions
- Authentication events
- Data-policy violations
- SaaS activity
- Device posture events
- SD-WAN connectivity events

---

# 7. How Everything Feeds the SIEM

The SIEM can be viewed as a **central security event and intelligence layer**.

```mermaid
flowchart TB

    EPP["EPP<br/>Endpoint Prevention"]
    EDR["EDR<br/>Endpoint Detection"]
    XDR["XDR<br/>Cross-Domain Detection"]
    ZT["Zero Trust<br/>Access Decisions"]
    CNAPP["CNAPP<br/>Cloud Security"]
    SASE["SASE<br/>Network + Access Security"]

    OTHER["Other Security / IT Sources"]

    EPP --> COLLECT["SIEM Collection"]
    EDR --> COLLECT
    XDR --> COLLECT
    ZT --> COLLECT
    CNAPP --> COLLECT
    SASE --> COLLECT
    OTHER --> COLLECT

    COLLECT --> NORMAL["Normalisation"]
    NORMAL --> ENRICH["Enrichment"]

    ENRICH --> CORRELATE["Correlation / Analytics"]
    CORRELATE --> DETECT["Detection / Rules / Analytics"]

    DETECT --> INCIDENT["Incident / Case"]

    INCIDENT --> SOC["SOC / Security Operations"]

    SOC --> RESPONSE["Response / Automation"]

    RESPONSE --> EPP
    RESPONSE --> EDR
    RESPONSE --> XDR
    RESPONSE --> ZT
    RESPONSE --> CNAPP
    RESPONSE --> SASE
```

---

# 8. The Security Telemetry Flow

A useful way to understand the whole ecosystem is to separate **control**, **telemetry**, **analysis** and **response**.

```mermaid
flowchart LR

    subgraph CONTROLS["Security Controls"]
        EPP["EPP"]
        EDR["EDR"]
        ZT["Zero Trust"]
        CNAPP["CNAPP"]
        SASE["SASE"]
        XDR["XDR"]
    end

    subgraph ENVIRONMENT["Protected Environment"]
        ENDPOINTS["Endpoints"]
        IDENTITY["Identities"]
        NETWORK["Network"]
        CLOUD["Cloud"]
        APPS["Applications"]
        EMAIL["Email"]
    end

    subgraph SIEM["SIEM"]
        INGEST["Ingest"]
        NORMAL["Normalise"]
        ENRICH["Enrich"]
        CORR["Correlate"]
        DETECT["Detect"]
        CASE["Incident Management"]
    end

    subgraph RESPONSE["Response"]
        AUTOMATE["Automation / SOAR"]
        ANALYST["Analyst"]
    end

    CONTROLS --> ENVIRONMENT
    ENVIRONMENT --> CONTROLS

    EPP --> INGEST
    EDR --> INGEST
    XDR --> INGEST
    ZT --> INGEST
    CNAPP --> INGEST
    SASE --> INGEST

    INGEST --> NORMAL
    NORMAL --> ENRICH
    ENRICH --> CORR
    CORR --> DETECT
    DETECT --> CASE

    CASE --> ANALYST
    CASE --> AUTOMATE

    AUTOMATE --> CONTROLS
```

---

# 9. Example: A Multi-Stage Attack

The value of integrating these systems becomes clearer when considering a single attack.

Suppose an attacker sends a phishing email.

```mermaid
flowchart LR

    PHISH["Phishing Email"]
    --> USER["User"]

    USER --> LINK["Malicious Link"]
    LINK --> CREDS["Credential Theft"]

    CREDS --> LOGIN["Suspicious Login"]

    LOGIN --> ZT["Zero Trust"]

    ZT --> DECISION{"Risk Decision"}

    DECISION -->|Blocked| STOP["Access Blocked"]
    DECISION -->|Allowed| CLOUD["Cloud Application"]

    CLOUD --> ENDPOINT["Endpoint Activity"]

    ENDPOINT --> EDR["EDR Detection"]

    EDR --> XDR["XDR Correlation"]

    XDR --> INCIDENT["Security Incident"]

    PHISH --> SIEM["SIEM"]
    LOGIN --> SIEM
    ZT --> SIEM
    CLOUD --> SIEM
    EDR --> SIEM
    XDR --> SIEM

    SIEM --> CORRELATE["Correlate Attack Chain"]
    CORRELATE --> SOC["SOC"]
```

The individual systems see different parts of the attack:

| Stage | Technology likely to see it |
|---|---|
| Phishing email | Email security / XDR / SIEM |
| Link click | Email security / SASE |
| Credential theft | Identity / Zero Trust |
| Suspicious authentication | Zero Trust / Identity / SIEM |
| Cloud access | CNAPP / Zero Trust |
| Malicious process | EPP / EDR |
| Endpoint compromise | EDR |
| Cross-domain attack | XDR |
| Overall attack chain | SIEM / XDR |

The SIEM's value is that it can potentially turn these independent events into a **single investigation timeline**.

---

# 10. Comparison

| Technology | Primary scope | Main purpose | Typical output to SIEM |
|---|---|---|---|
| **EPP** | Endpoint | Prevent threats | Prevention and malware events |
| **EDR** | Endpoint | Detect and investigate | Detailed endpoint telemetry and detections |
| **XDR** | Multiple security domains | Correlate and respond | Correlated incidents and detections |
| **Zero Trust** | Identity / Access | Control resource access | Authentication, access and policy events |
| **CNAPP** | Cloud | Protect cloud applications | Cloud posture, workload and runtime events |
| **SASE** | Network / Access | Secure connectivity | Network, web, DNS and access events |
| **SIEM** | Enterprise-wide | Centralise, correlate and analyse | Unified security analytics and incidents |

---

# 11. A Useful Conceptual Model

These technologies can be thought of as answering progressively broader security questions:

```text
EPP
│
├── "Can I stop this?"
│
EDR
│
├── "What happened on this endpoint?"
│
XDR
│
├── "Is this part of a larger attack?"
│
Zero Trust
│
├── "Should this identity/device have access?"
│
CNAPP
│
├── "Is this cloud application and environment secure?"
│
SASE
│
├── "Can I securely connect this user/device to the resource?"
│
SIEM
│
└── "What is happening across the entire environment?"
```

The important architectural point is that **the SIEM does not replace these controls**. It provides a central analytical layer that can consume their telemetry and correlate it with data from the rest of the environment.

Likewise, **XDR does not necessarily replace a SIEM**. XDR tends to be optimised around security detection and response across selected domains, while a SIEM is typically broader and can ingest security, identity, infrastructure, application and compliance data from across an organisation.

---

# 12. Summary

The technologies form a complementary security architecture:

**EPP → Prevent**

Protect the endpoint and stop known or suspected threats.

**EDR → Observe, Detect and Respond**

Record endpoint activity and provide the investigation and response capabilities needed when prevention is insufficient.

**XDR → Correlate**

Connect security signals across endpoints, identity, network, email and cloud to identify broader attacks.

**Zero Trust → Verify and Control**

Make access decisions based on identity, device, resource, context and risk rather than implicit network trust.

**CNAPP → Protect Cloud**

Secure cloud applications from development through deployment and runtime.

**SASE → Secure Connectivity**

Deliver network and security controls close to users, devices and applications through cloud infrastructure.

**SIEM → Aggregate, Correlate and Investigate**

Bring the resulting telemetry together with other enterprise data to provide a broader security picture, detection capability, investigation workflow and long-term security record.

The resulting model is:

```mermaid
flowchart TB

    PREVENT["PREVENT<br/>EPP"]
    DETECT["DETECT<br/>EDR"]
    CORRELATE["CORRELATE<br/>XDR"]
    ACCESS["CONTROL ACCESS<br/>Zero Trust"]
    CLOUDSEC["PROTECT CLOUD<br/>CNAPP"]
    CONNECT["SECURE CONNECTIVITY<br/>SASE"]

    PREVENT --> SIEM["SIEM<br/>Enterprise Security Intelligence"]
    DETECT --> SIEM
    CORRELATE --> SIEM
    ACCESS --> SIEM
    CLOUDSEC --> SIEM
    CONNECT --> SIEM

    SIEM --> ANALYSIS["Correlation / Analytics"]
    ANALYSIS --> INCIDENT["Incident Detection"]
    INCIDENT --> SOC["SOC"]
    SOC --> RESPONSE["Response / Automation"]

    RESPONSE --> PREVENT
    RESPONSE --> DETECT
    RESPONSE --> ACCESS
    RESPONSE --> CLOUDSEC
    RESPONSE --> CONNECT
    RESPONSE --> CORRELATE
```
