# OS Threat Investor Story

The current data components our current approach is based on below:

## 1. Cybersecurity Market

- There are 29K [companies in the Cybersecurity sector across the world, with 7.32K funded companies having collectively raised $193B in venture capital money and private equity](https://tracxn.com/d/sectors/cybersecurity/__Zo1rEHsXB9wf0hLeNrri7ihwNk2SNcaDL6zWAQYbsug#about).
- The sweet spot for all of these companies is owning all or a portion of an average enterprises $100k/yr for cybersecurity technology
- [There are approximately 8,500 cybersecurity startups (i.e. pre Series A), many of them tracked by Richard Stiennon’s group.](https://dashboard.it-harvest.com/)
- They are all trying for that $100k/year spot, and our plan is to disrupt/destroy the value chain of every player in this market

## 2. Stix Market and Our Competitors

- Why Stix? Stix is the “lingua franca” for threat intelligence globally. Stix contains its own extension mechanism, so supporting Stix means you can read the custom extensions of anyone
- Every nation’s central government agency that controls their country’s internet (e.g. ASD, GCHQ, CISA etc.) supports Stix throughout NATO and beyond.
- ASD requires federal, state and local government agencies to send Stix threat reports using their TAXII server, and use Microsoft Sentinel exclusively to provide this capability.
- Every nation can share Stix information between each other, and there is an industry sharing group as well
- They all use [the Filigran OpenCTI Stix platform, a SaaS platform that includes Stix Threat Intelligence, Non-Stix Incident reports, Open Source Testing and Simulation](https://filigran.io/public-sector/)
- Filigran is also used by [many tech companies for handling their threat intelligence](https://filigran.io/technology/)
- [Dogesec is a smaller SaaS player, but have a wider portfolio of standards (i.e. also do vulnerabilities)](https://dogesec.com/)
- Other Stix packages are just weak visualisation tools

## 3. Holes, Issues or Gaps Proposed by Paolo

- 189 Vendors like AWS do not have this Stix capability, and instead produce Alerts in OCSF format, which needs to be converted into Stix.
- There is currently no standard way of describing cybersecurity incidents so that it can be machine-interpreted
- The US DoD proposed a Stix Incident Model Extension, including tasks, events and impacts, we are the only ones globally supporting this (i.e. we the only ones that can create and send an Incident report in Stix, although everyone can receive it).
- Paolo and I developed and got approved an extension to this extension so we are now familiar with the official process, and they know us
- Vendors pay lip service to standards and want to build castles with moats, rather than bridges
- Vendors provide limited customisability with their tools, and there can be limits on how well certain customers can fit the vendor’s assumptions
- Vendors are unhappy at standards like CACAO for example, as automated playbooks are a key selling point of many paid systems, so they do not want that capability given out for free (Paolo reported from discussions with a vendor at a conference)
- More than 180 Vendors support OCSF for their alerts (e.g. AWS, Apple etc.), and are unable to convert these alerts into a Stix report for the government
- The Vulnerability Reporting landscape is fractured (different standards) and needs integrating through a common knowledge graph to maximise outcomes
- Countries do not share threat intel effectively as trust circles are not implemented. Managing progressive disclosure through various trust circles is a key
- Vendors intel sharing methods is clunky software and full of poor data for a similar reason
- Companies and vendors basically stand alone with cybersecurity, and things are getting worse
- Its very hard for a company to collaborate with its country’s internet body (e.g. ASD), only 250 of the largest enterprises in Australia can collaborate
- Its very hard for a company to get a country’s internet body to provide assistance in case of a breach due to the disparity/heterogeneity of different systems (i.e. no common capabilities)
- Its very hard for a country to improve its defensive posture, although Palantir is commonly used on the cyber attack side, there is very little a country can do to harden its defence other than publishing advisory pdf’s.
- There is no way of solving these problems except by open source software, and essentially giving away a lot of free capability (i.e. Microsoft cannot harden a country’s defences)

## 4. Background — 3 Key Concepts from our history

- Our objective is “Herd Defence:”, see 1st attached, use slideshow mode. We met with Drew Armstrong, Technical Director, Active Cyber Defence, ASD (Australian Signals Directorate). He said, come back when you have CACAO integrated, see below.
- Our Incident Management app on launch, will be world-changing because of the capability it integrates, see 2nd attached use slideshow mode, note how we create the worlds best incident report, and integrate it with many other capabilities
- Our OS Threat cloud system will be able to automatically handle the layered obfuscation needed for country-wide and world-wide report sharing, I will send the slideshow in a following email as this one is too full

## 5. Our Customers

- Standards Group personnel, and key global influencers/drivers
- Educators including SANS and academia
- White hats including malware disassemblers, bug bounty hunters, pen-testers
- Cybersecurity professionals employed by companies
- Cybersecurity students
- Vendors, eventually

---

## My Proposed Strategy in Response to the Above Context

## 6. OS Threat, OS Triage, OS Alerts and OSINT Description

- We aim to do something fundamentally different, by aggregating and integrating more than 40 different 3rd-party open-source apps and standards (e.g. cybersecurity, network, and OSINT tools) on launch. Our OS-Triage, Stix Incident Management is orthogonal to many, many capabilities, including Hunting, Alerts, OSINT, Threat Intel, Malware Tools, Automated Playbooks etc., so it’s easy to integrate many other tools. Each of those tools has existing user bases, each of those existing users would now be able to use a Cybersecurity Swiss Army Knife, instead of an isolated tool. We leverage open source by providing a platform enabling aggregation, integration and customisation by the users, who are experts and want this capability. Because of the extra budget we add OS Alerts (OCSF.io) console to open that market of > 180 vendors, and an OSINT console to dominate white hats. Our aim with the Seed money is simply to finalise launch of the largest, most attractive free honeypot across as many of the diverse groups as possible

## 7. Specification of Strategy — fundamental disruption at every level

### Ethos

- build bridges, not castles with moats, connect castles
- build ai agent governance in at every level
- do things others don’t
- don’t ever do detection, just do everything around it
- each standard does a specific job, adding them together enables us to do all of the jobs
- aggregate and integrate the user bases and development efforts of existing open source software apps
- sending a Stix Incident Management Report to the government is orthogonal, but useful to all other apps
- make customisation a feature and build communities and marketplaces around user-driven customisation
- make it easy to securely add your own apps or services into system
- own the backend knowledge graphs for each app, build a pancake stack sufficient to create causal closure

### Economics

- break the traditional value chain in the market by giving for free, capabilities that fund that value chain
- focus solely on volume, make the cost of any paid-products low-enough so its a no-brainer, but aim for >100,000 users
- whitelabel the TypeDB cloud, into a multi-layer OS Threat cloud for those wanting passwords and encryption

### Adoption

- make a detailed Alpha/Beta program with the high end contacts we know globally (Paolo mostly, plus a bit of Brett), e.g. CISA, US DoD, ATT&T CIO Office, ASD, NAB, GCHQ etc.
- get the standards groups, influencers and educators driving your adoption
- invest in driving the community
- make the cream-of-the-crop professionals rave about your platform (e.g. malware disassemblers, researchers, pen testers, bug bounty hunters)
- make it practically impossible for any professional not to install your app on their laptop, by the sheer disparity in free value provided
- be the gateway for the vendors converting OCSF Alerts into Stix Incident Reports
- be the schema and ui used for sharing open source knowledge, like threat intel, playbooks and vulnerabilities
- build integrations to the main paid tools
- make it so Five-Eyes governments can mandate it (Critical Industries legislation), by including Posture Assessment

### Revitalise

- build momentum for standards groups by integrating many standards groups
- provide a huge, unifying boost for key standards groups during a (temporary) slump in their funding
- make standards far more useful by adding them all together, and being the platform enabling integration
- build semantic systems for the standards groups, so they can cohere as one, as they have no idea

### Herd Defence

- create a backend so the government creates a country-wide network for Herd Defence using OS Threat cloud
- create a front end console for it and let the government manage authentication of users
- make it so a company can authorise the government to help in their system in the event of an incident
- create the interfaces to enable country-to-country intel sharing using the CISA extensions
- get it working first in Australia, then through Five Eyes, then through NATO and Asia

### Investor

- keep key templating and generation capabilities secret, open source what is generated
- keep all key intellectual property centralised, license OS Threat solely for cybersecurity domain
- we will grow employees mainly by adding orthogonal experts in their own domains, as agents can do many other things
- we have a bigger need for tokens than you may expect, as it allows us to move quickly -> the Max/Denis argument
- we believe in a collegiate environment, where all contributions are valued and recognised
- we believe that we should fund through a Seed Round, a First Round and a Second Round before executing Herd Defence, and an exit
- we believe we can get Australian government money to fund the backend, once our free front end is sufficiently developed
- we should consider the relative benefits of a not-for-profit driving some of the inter-vendor and inter-country intel sharing
- with that timeline, then an appropriate time for exit by being purchased would be the high value watermark, of having one or more Herd Defence networks setup
