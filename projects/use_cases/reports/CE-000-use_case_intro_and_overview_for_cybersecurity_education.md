# CE-000: Use cases for cybersecurity education

Status: Draft

Four education personas. The lecturer and the student are people. The university or college, as an organisation, is [ENT-001](ENT-001-universities-and-colleges.md). The SANS Institute, as an organisation, is [ENT-002](ENT-002-sans-institute.md). Each person works on a Mac, Linux, or Windows laptop. The linked draft holds the full account. Install and use scores are read in [the summary](use_case_summary_and_conclusions.md).

The user confirmed that one open-source app holds 22 standards and projects, and that no other open-source tool integrates them. The written comparison covers a named set, and that set does not list the 22 together. Copying objects from an iframe onto the incident or sighting is a manual step. NIST OSCAL is item 22 on the user's list. The profiles name CISA CSET as the NIST posture questionnaire, scored ID.RA.

OS Threat is open source and has no license fee. Hosting, implementation, maintenance, and support can still cost money.

Filigran lists 9 NIST CSF categories. OS Threat lists 8. Filigran has about 290 staff. OS Threat has 5 staff and is pre-funding. OpenCTI lists a STIX store and Attack Navigator. OpenBAS lists the exercise and training loop. The OS Threat page marks that loop as a future opportunity.

## University and college lecturers

[CE-001: University and college lecturers](CE-001-university-lecturers.md)

Lecturer at a university or college. Teaches from one open-source install that students can open themselves. A class can use any of the 22. It need not open all of them. The lecturer or the student copies selected iframe objects onto the incident or sighting. The student is [CE-002](CE-002-university-students.md).

Uses it for each class that crosses those standards. Teaches from the one install. Students install the same app on their own laptops.

Stays with one upstream project when the class needs only that project. Uses OpenCTI for a STIX store and Attack Navigator. Uses OpenBAS when the course is the exercise and training loop. Stays with Filigran when the faculty needs a vendor at that scale.

## University and college students

[CE-002: University and college students](CE-002-university-students.md)

Student at a university or college. The user described this student as having no money, and as wanting to mimic the experts they meet. The ISSA survey covers professionals. The lecturer is [CE-001](CE-001-university-lecturers.md).

Uses it on their own laptop, in class and after class. Builds an incident or sighting in the same app the class used. Copies iframe objects themselves. A local encrypted cluster stays on their machine. A cloud on AWS or GCP can still cost money.

Stays with one free upstream project when the tutorial is that one project. Uses a faculty-controlled lab image when the assessment must run on a machine the faculty controls. These sources do not describe an exam lock-down. Uses OpenCTI for a STIX store and Attack Navigator. Uses OpenBAS for the exercise and training loop.

## SANS Institute lecturers

[CE-003: SANS Institute lecturers](CE-003-sans-lecturers.md)

SANS lecturer. Teaches practitioners. The Institute seeks certifications. The user said it is likely the Institute can offer a certification across the standards, and that this app is then the only tool needed to teach and certify in them. These sources do not show that certificate on offer. The app contains no exam engine. The certificate stays the Institute's. The student is [CE-004](CE-004-sans-students.md).

Uses it for each professional class. Teaches from one install. Practitioners in the room open the same app.

Stays with the current SANS lab when the course and the assessment are already written against it, and when the class objective is one upstream project. Uses OpenBAS when the class is the exercise and training loop.

## SANS Institute students

[CE-004: SANS Institute students](CE-004-sans-students.md)

SANS student. Attends professional training. Practices the standards in the way working experts practice. Aims at the certification the Institute seeks. The lecturer is [CE-003](CE-003-sans-lecturers.md).

Uses it in class and after class, on their own laptop. Builds an incident or sighting from the standards the class covered. Copies iframe objects themselves.

Stays in the official course lab when the assessment is marked only inside that lab, or when the syllabus names a different tool. These sources do not describe exam conditions. Uses one upstream project when the module is that project. Uses OpenBAS when the course is the exercise and training loop.
