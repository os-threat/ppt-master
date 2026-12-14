# ENT-000: Use cases for enterprises

Status: Draft

Six enterprise personas. [ENT-001](ENT-001-universities-and-colleges.md) and [ENT-002](ENT-002-sans-institute.md) speak as the organisation. [ENT-003](ENT-003-standards-and-open-source-backers.md) through [ENT-006](ENT-006-oasis.md) speak as the small group of key people who already use, support, or fund the work with the enterprise's resources. The linked draft holds the full account. Install and use scores are read in [the summary](use_case_summary_and_conclusions.md).

The user confirmed that one open-source app holds 22 standards and projects, and that no other open-source tool integrates them. The written comparison covers a named set, and that set does not list the 22 together. Copying objects from an iframe onto the incident or sighting is a manual step. NIST OSCAL is item 22 on the user's list. The profiles name CISA CSET as the NIST posture questionnaire, scored ID.RA. The profiles name no customer.

OS Threat is open source and has no license fee. Hosting, implementation, maintenance, and support can still cost money.

Filigran lists 9 NIST CSF categories. OS Threat lists 8. Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding. OpenCTI lists a STIX store and Attack Navigator. OpenBAS lists the exercise and training loop. The OS Threat page marks that loop as a future opportunity.

## Universities and colleges

[ENT-001: Universities and colleges](ENT-001-universities-and-colleges.md)

The organisation. Wants fee-paying students on courses that teach these standards in an app students can open. Academic staff teach the standards and publish on them. The lecturer is [CE-001](CE-001-university-lecturers.md). The student is [CE-002](CE-002-university-students.md).

Uses it as the course lab. The handbook names standards the one app can open. Students install the same app. A class exercise can finish as an incident or sighting.

Stays with an existing campus contract or cyber range when the assessment is locked to it. Uses OpenCTI for a STIX store and Attack Navigator. Uses OpenBAS when the course is the exercise and training loop. Stays with Filigran when the faculty needs a vendor at that scale.

## SANS Institute

[ENT-002: SANS Institute](ENT-002-sans-institute.md)

The organisation. Runs professional training and seeks certifications. The user said a certification across the standards is likely, and that this app would then be the only tool needed to teach and certify in them. These sources do not show that certificate on offer. The app contains no exam engine. The lecturer is [CE-003](CE-003-sans-lecturers.md). The student is [CE-004](CE-004-sans-students.md).

Uses it as the one lab for the set. Lecturers and students use the same install. A candidate can produce an incident or sighting, with iframe objects copied by hand, and a playbook designed in Roaster and run by SOARCA. The certificate stays the Institute's.

Stays with an existing SANS certification when the syllabus, the lab, and the exam are already written. Uses OpenBAS when the credential is the exercise and training loop. Stays with Filigran when the buyer needs a vendor at that scale.

## Enterprises that invest in standards or open source

[ENT-003: Enterprises that invest in standards or open source](ENT-003-standards-and-open-source-backers.md)

Key people inside a company. They already use, support, or fund OASIS, MITRE, or an open-source project. Their time, travel, and engineering come from the enterprise. The user named NAB as an example of open-source investment. The profiles do not record NAB as a customer. Critical-industry reporting is [ENT-004](ENT-004-five-eyes-critical-industry.md). MITRE itself is [ENT-005](ENT-005-mitre.md). OASIS itself is [ENT-006](ENT-006-oasis.md).

Uses it on the enterprise's machines. Produces a record that uses the standards they already support. Copies iframe objects themselves. Engineers can fit the app with scripts in Java, Python, Go, or JS.

Stays with each upstream repository when the company funds the project and leaves it there. Uses OpenCTI for a STIX store and Attack Navigator. Uses OpenBAS for the exercise and training loop.

## Critical-industry enterprises in the Five Eyes countries

[ENT-004: Critical-industry enterprises in the Five Eyes countries](ENT-004-five-eyes-critical-industry.md)

Key people in a critical-industry company in a Five Eyes country. They prepare the company's NIST posture report and its report to a national authority, on the enterprise's systems.

Uses CISA CSET for the posture report, scored ID.RA, for IT and ICS. Holds the incident or sighting in OS-Triage. Sends that incident by TAXII to ASD, CISA, or GCHQ. Brings into the incident what the report needs. CSET's output stays the posture report. Canada and New Zealand sit in the user's Five Eyes category. The profiles name TAXII destinations for ASD, CISA, and GCHQ.

Uses it when the company must answer a posture question set or send an incident. Both sit in the one install.

Stays with the authority's own portal when that authority will not take a STIX incident over TAXII. Uses OpenCTI for a threat-intelligence store. The Filigran page says OpenCTI does not support critical-enterprise reporting. OpenCTI does list a sighting path.

## MITRE

[ENT-005: MITRE](ENT-005-mitre.md)

Key people at MITRE. They support the MITRE frameworks with MITRE's resources. The user said MITRE would probably use the app internally, because it holds ten MITRE standards, and that no other tool supports ten. The Malware MBC navigator is OS Threat's fork, because MITRE never shipped one. This is expected internal use. The profiles record no MITRE deployment. A person associated with a standard, outside this group, is [CP-013](CP-013-standards-group-participants.md).

Uses it on MITRE's machines. Opens the ten frameworks in one install, inside the 22. Copies the objects they need, including MBC, onto an incident or sighting.

Stays with one public framework site when the task is to publish that one framework. Uses OpenCTI for a STIX store and Attack Navigator. OpenCTI lists one iframe and can connect to D3FEND. Stays with Filigran when the programme needs a vendor at that scale.

## OASIS

[ENT-006: OASIS](ENT-006-oasis.md)

Key people at OASIS. They support the OASIS standards with OASIS's resources. The user said one app holds seven OASIS pieces and no other app does this, and reported that OASIS is excited about the tool. The seven are STIX, TAXII, CACAO, CACAO Roaster, OpenC2, Kestrel, and Indicators of Behaviour. They sit inside the 22. The user counts TAXII as OASIS TAXII. The profile's intel-sharing line writes TAXII / MISP. SOARCA runs CACAO, including OpenC2. The profiles record no OASIS deployment. A person associated with a standard, outside this group, is [CP-013](CP-013-standards-group-participants.md).

Uses it on OASIS's machines. A record can hold STIX, an indicator of behaviour, and Kestrel observables. Roaster designs the CACAO playbook. SOARCA runs it, including OpenC2.

Stays with one reference implementation when the task is to publish that one standard. Uses OpenCTI for a STIX store. OpenCTI lists automation and case management. The comparison page lists CACAO for OS Threat.
