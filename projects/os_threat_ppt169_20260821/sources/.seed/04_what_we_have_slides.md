# What We Have Slides

We see the following sequence of slides:

1. OS-Threat: An Open Source Platform as an Installable App
2. Native OS-Triage: World's-first, rich Stix Incident reporting App
3. Native OS-Scan: World's-first, semantic OSINT Scanning System

## 1. OS-Threat: An Open Source Platform as an Installable App

### 1.1 Conceptual description

OS Threat is an open source platform, packaged as an installable, tab-based Electron app for Windows, Mac and Linux.

Essentially, there are three main layers to this app, with a hidden 4th being a Python ORM driving the TypeDB knowledge graph for data persistence, that can be surfaced in this tab-based Electron app:

1. The bottom layer is our own custom Services Manager, like a Docker desktop, which loads and orchestrates multiple services into secure sandboxes, running from github repos, with a tab-based interface, as well as a designated localhost port for communication between services and layers.ervices that are run can be given their own port, and a top-level user interface tab if they utilise it (e.g. an iFrame, a website etc.), or just left as headless services on their own localhost port. We have > 20 services installed and running with their own port numbers , including language servers, such as Python, nodeJS, Java, Go, databases like Mongo DB, MySQL Postgres, TypeDB, Systems, like FastAPI, TotalJS Flow, Website CMS, files, localcert, traefik, keycloak, mginx and 3rd party apps such as OpenObserve CACAO Roaster, CACAO SOARCA, Jupyter Notebook
2. The middle layer leverages the [TotalJS Flow](https://www.totaljs.com/flow/) engine to create a low-code, fast edevelopment environment, customised to support scripts in JS, Python, Java, Go and other languages, connected to an open marketplace of standard blocks, into drag and drop api flows. A simple API endpoint, for example a POST request, is created through a Flow of only four, low-code TotalJS Flowblocks, 3 standard ones, 1 customised one with Python language server support, linked together, block output port to block input port:
	A. **HTTP Request**: requires config only, as to the endpoint url and method (POST, GET, PUT, DELETE, etc.)
	B. **Code**: single line of JS script -> strips the HTTP header and forwards only the body of the request 
	C. **Python Script**: Our customised block that enables Python scripts to be run -> the secret sauce, a Python script, that uses our hidden 4th layer as a library to build objects and do CRUD on the knowledge graph
	D. **HTTP Response** Connect it only, no config -> Automatically returns the output of the Python Script block as a valid JSON response to the API request. 
3. The frontend is based on the [Websight CMS](https://www.websight.io/). The CMS enables one to drag and drop web page layouts, with the following components:
	A. **Charts and Maps** Standard Kibana-style widgets
	C. **Forms and Inputs** Full set of form and Bootstrap 5 widgets
	B. **Custom iFrames** Force graphs or other visuals inside iFrames
	D. **3rd-party iFrame visual widgets** Using either external data sources (e,g, Mitre ATT&CK Navigator)
4. The hidden 4th layer is a Python ORM library, with Pydantic classes to validate JSON objects, converting them to objects and then to [TypeDB semantic graph and reasoning system](https://typedb.com/) objects, and vice versa. The TypeDB server is run locally using the Services Manager, and the Python Library is used in the TotalJS Flow Python script blocks that provide the API's used by custom widgets, icons and forms inside the CMS frontend. So it is the magic sauce that makes all three layers work together for the objects in a specific domain, such as Stix 2.1 objects (i.e. this is our first protocol and we will do others the same way) .

So we have a generic 4-layer platform architecture as an app, where that platform can be used to build sophisticated apps for complicated, business domains. The frontend is the user interface, the middle layer is the business logic, the bottom layer is the services manager, and the hidden layer is the Python ORM library. We have it specialised for the OASIS Stix 2.1 domain, but it can be used for other domains too.

### 1.2 Slide Layout

The slide has a number of sections to it:

1. Title: OS-Threat: An Open Source, Low-Code App-Development Platform as an Installable App
2. Left Hand side: Illustration: A diagram of the 4 layers of the app, with the frontend, middle layer, bottom layer and hidden layer labelled.
3. Right Hand side: Text: A description of the app, a description of each of the 4 layers, and a description of how they work together in a series of bullet points.
4. Footer: Text: For the moment just put some place holder text in the footer about this series of slide, like "What We Have - OS-Threat" and a slide number, although this will change later as we add this section to other sections of the presentation.

#### 1.2.1 Title: OS-Threat: An Open Source, Low-Code App-Development Platform as an Installable App

Subtitle: Create your own apps, add 3rd-party apps and services, integrate everything through simple scripts and flows.

#### 1.2.2 Left Hand side: Illustration: A diagram of the 4 layers of the app, with the frontend, middle layer, bottom layer and hidden layer labelled, with no heading but in science poster form, so science editorial with larger fonts.

Create the vector illustration in approx 350 x 420, but if you need to make it wider, then go ahead, make sure the hidden layer callout oexists outside the 3 layers and their surrounding Electron app..

Firstly, the uses of TypeDB in the diagram, should use the same background colour, plus overlay the logo in the following svg:
```svg
<svg width="2192" height="725" viewBox="0 0 2192 725" fill="none" xmlns="http://www.w3.org/2000/svg">
<g clip-path="url(#clip0_3019_43514)">
<path d="M2192 0H0V725H2192V0Z" fill="#1A182A"/>
<path fill-rule="evenodd" clip-rule="evenodd" d="M883 479.998V270.003H962.006V230H760V270.003H839V479.998H883Z" fill="white"/>
<path fill-rule="evenodd" clip-rule="evenodd" d="M1073.5 552L1156.7 296.391L1159 290.004H1116L1068.01 443.001L1063 443L1015 290H972L974.117 296.391L1033.85 480H1055.7L1030.12 552H1073.5Z" fill="white"/>
<path fill-rule="evenodd" clip-rule="evenodd" d="M1233 552.012V479.999H1295.52C1333.41 479.999 1352 460.862 1352 422.731V347.2C1352 309.069 1333.41 290.004 1295.52 290.004H1191.01V552.012H1233ZM1293.35 443.003H1233V327H1293.35C1304.45 327 1310 332.551 1310 343.58V426.351C1310 437.452 1304.45 443.003 1293.35 443.003Z" fill="white"/>
<path fill-rule="evenodd" clip-rule="evenodd" d="M1543 480L1554 443.001H1459C1447.9 443.001 1442 437.451 1442 426.349L1442.01 401.003H1561V347.063C1561 308.933 1542.06 289.867 1504.17 289.867H1457.2C1419.07 289.867 1400.01 308.933 1400.01 347.063L1400 422.729C1400 460.86 1419.07 480 1457.2 480H1543ZM1518.65 368.003H1442.01V343.443C1442.01 332.342 1447.91 327 1459.01 327C1470.11 327 1502 327 1502 327C1513.1 327 1518.65 332.342 1518.65 343.443V368.003Z" fill="white"/>
<path d="M1708.43 480.002C1773.59 480.002 1806.02 447.302 1806.02 381.9V327.92C1806.02 262.519 1773.59 230.007 1708.43 230.007H1612L1612 480.002H1708.43ZM1710.97 439.82H1656.01L1656.01 270H1710.97C1744.99 270 1762.01 287.014 1762.01 321.042L1762.01 388.778C1762.01 422.806 1744.99 439.82 1710.97 439.82Z" fill="white"/>
<path d="M1986.34 480C2025.67 480 2044.99 460.331 2044.99 420.994V389.638C2044.99 376.847 2041.01 367.194 2033.05 360.678L2017.84 348.008L2030.51 332.804C2035.34 327.012 2037.75 320.013 2037.75 311.808V289.002C2037.75 249.665 2018.43 229.996 1979.1 229.996L1862 229.996V480H1986.34ZM1978.01 330.27H1906V270.178H1978.01C1988.63 270.178 1993.94 275.367 1993.94 285.744V314.342C1993.94 324.961 1988.63 330.27 1978.01 330.27ZM1985.25 439.818H1906V370.452H1985.25C1995.87 370.452 2001.18 375.641 2001.18 386.018V424.252C2001.18 434.629 1995.87 439.818 1985.25 439.818Z" fill="white"/>
<path fill-rule="evenodd" clip-rule="evenodd" d="M401 124.276C532.444 124.276 639 230.77 639 362.138C639 493.506 532.444 600 401 600C269.556 600 163 493.506 163 362.138C163 230.77 269.556 124.276 401 124.276ZM493.82 246.852L305.166 246.852L304.868 246.853C240.86 247.182 189.237 299.308 189.566 363.28C189.897 427.692 242.212 479.746 306.662 479.795L493.907 479.936C558.285 479.936 610.473 427.778 610.473 363.438C610.473 299.049 558.245 246.852 493.82 246.852Z" fill="#02DAC9"/>
<path d="M327.073 413.735C355.438 413.735 378.433 391.522 378.433 364.122C378.433 336.721 355.438 314.509 327.073 314.509C298.708 314.509 275.714 336.721 275.714 364.122C275.714 391.522 298.708 413.735 327.073 413.735Z" fill="#02DAC9"/>
<path d="M483.292 413.735C511.657 413.735 534.652 391.522 534.652 364.122C534.652 336.721 511.657 314.509 483.292 314.509C454.927 314.509 431.932 336.721 431.932 364.122C431.932 391.522 454.927 413.735 483.292 413.735Z" fill="#02DAC9"/>
<path fill-rule="evenodd" clip-rule="evenodd" d="M217.797 73C243.075 73 263.566 93.4797 263.566 118.743C263.566 137.461 252.317 153.553 236.207 160.634L236.207 264.148H199.591L199.591 160.723C183.372 153.688 172.028 137.539 172.028 118.743C172.028 93.4797 192.52 73 217.797 73Z" fill="#02DAC9"/>
</g>
<defs>
<clipPath id="clip0_3019_43514">
<rect width="2192" height="725" fill="white"/>
</clipPath>
</defs>
</svg>
```


There are five components for the visualisation, given in order of the animation sequence. It is essential you show the 3 main layers full width, so four illustrations or five columns wide, dont squash themt ogether so you need a second line, if you need to go wider on the aspect ratio to put the hidden layer callout circle out further, prioritise clear illustration, with strong labeelling and callouts, over keeping within the image space. try to balance the sizes of the 3 rectangle layers, and the images so everything is laid out nicely:

0. **Electron Application Framework** a rounded rectangle around the 3 layers of the app, with the bottom layer, middle layer and frontend layer pnly. The hidden layer gets injected into blocks in the middle layer and into the TypeDB block at the bottom layer. The Electron Application Framework is the outside shape, a rounded rectangle with some tabs on the top. There are then four components inside the Electron wrapper, one for each of the 4 layers, which can be utilised in different ways on those tabs. The wrapper can be installed on mac, win and linux. Conceptually inside the wrapper is an isolated, internal internet, "localhost" network, where different services each on different localhost ports (3001-4001) communicate via api's to each other.
1. **Services Manager** is a rectangle covering the full width and bottom 1/3rd of the height of the Electron wrapper shape. In side the rectangle, there is a Title "1. Flexible, Secure Service Sandboxes". Across the width of the rectangle there is sufficent room for five little vertical sets of rounded rectangles, where each rounded rectangle contains the service name, an icon and  a make believe port number between 3001-4001 in smaller font, and there is no more than 3 rectangles in each column. Make the five sets, 1. Heading: Language Runtimes, rectangles Python, NodeJS, Java 2. Core: Fast API, TotalJS Flow, Website CMS 3. Databases: MySQL, Mongo DB, Postgres,  4. 3rd Party Apps: Jupyter Lab, CACAO SOARCA, "+ Any GitHub Repo", 5. Knowledge graph: TypeDB,a  single fat rounded rectangle with background colour as in the above svg, and using the same logo and label, because this contains the persistence layer for our 4th, hidden layer,
2. **Flow, Low-Code API's** Flow low-code API is a rectangle covering the full width and middle 1/3rd of the height of the Electron wrapper shape. In side the rectangle, there is a Title "2. Low code function Block Chaining". Create an illustration of a  POST API TotalJS Flow, starting with:
	A. **HTTP Request** - block's output port is connected to the input port on the,
	B. **Code** - block, and it's output port is connected to the input port on the,
	C. **Python Script** - block, and it's output port is connected to the input port on the,
	D. **HTTP Response** block, which terminates the flow
Dont ry to connect the API to the services or any other layer, as it will make it to visually complex. Focus on having blocks with those names and one input port on the left and one out put port on the right. then the connector comes in nicely in a curve and plugs into the port, connecting it
3. **Composable, Content Management System (CMS)** Our custom frontend is a rectangle covering the full width and top 1/3rd of the hieght of the Electron wrapper shape.  Create four small, but detailed illustrations of four components of the frontend, detail it so the cocnept is visually clear, give them the bolded subtitles
	A. **Charts and Maps** Standard Kibana-style widgets
	C. **Forms and Inputs** Full set of form and Bootstrap 5 widgets
	B. **Custom iFrames** Force graphs or other visuals inside iFrames
	D. **3rd-party iFrame visual widgets** Using either external data sources (e,g, Mitre ATT&CK Navigator)
4. **Hidden Python TypeDB ORM** is a circle to the side of the 3 layer model and its surrounding electron app, as a call out circle that is a substantially different background colour (#FFE599) to everything else, representing Pydantic classes and TypeQL schema classes and Fetch statements, that are used to make objects and CRUD them in the TypeDB knowledge graph. Make the illustration inside the recatngle as a json to a semantic graph overlaying on a hard disk icon, coloured to represent the TypeDB knowledge graph, s dark purple background and white and green force graph for the semantic graph. Plus you need the Python language thing to be some mechanism to soncvert the json in and out of the TypeDB knowledge graph. As a callout, this circle/rounded rectangle should provide a funnel to the inside of theTypeDB knowledge graph rounded rectangle in the services manager, as well as a funnel to the inside of the Python Script block in the middle layer, which is used to make objects and CRUD them in the TypeDB knowledge graph.




### 1.2.3 Right Hand side: Text: A description of the app, a description of each of the 4 layers, and a description of how they work together in a series of bullet points.

## 2. Native OS-Triage: World's-first, rich Stix Incident reporting App

### 2.1 Slide Illustration Concept

Inside the Electron application framework from the previous illustration, there are a series of tabs, for each application. The application tabs are:

- **OCSF Alerts** - (Inactive) - OCSF Alerts for Security Alerts
- **OS-Triage** - (Active) - Next Generation Stix Incident Management Application
- **CACAO Roaster** - (Inactive) - CACAO Roaster Incident Response and Reporting Application
- **CACAO SOARCA** - (Inactive) - CACAO SOARCA Incident Response and Reporting Application
- **Jupyter Notebook** - (Inactive) - Jupyter Notebook for Python and other languages
- **Mitre Caldera** - (Inactive) - Mitre Caldera for Incident Response and Reporting
- **CISA CSET** - (Inactive) - CISA CSET for Security Controls
- **+ many others**

Inside the Active "OS-Triage" tab, everything is made from CMS components, so there is:

- a breadcrumb "OS-Triage -> An Incident -> Composer" in the top left corner, at the same hieght but right aligned a horizontal set of radio buttons, with the same height as the breadcrumb, with the following contents without taking much vertical real estate:
	```text
	- Attack Flow
	- Behaviors
	- Sightings (selected)
	- Tasks
	- Impacts
	- Events
	- User
	- Company
	```
- on the left is a narrow navigation bar with the following contents, say 1.0-1.5 columns wide, with the following contents:
	```text
	- All Incidents
		- My Incidents
		- Dashboard
	- An Incident
		- Overview
		- Composer (selected)
		- Navigator
		- AI Atlas
		- Malware MBC
		- D3FEND
	- All Companies
	- A Company
		Overview
		Detail
	- User Setup
		Overview
		Detail
	```
- on the right is the main content area perhaps 10.5 columns wide, and since we are inside the "An Incident" section, with the "Composer" selected, then there is a series of tabs with the "Composer" tab active, as follows:
	- **Overview** - (Inactive) - Overview of a specific Stix Incident reporting app
	- **Composer** - (Active) - Composer for creating and managing Stix Incident Reports
	- **Navigator** - (Inactive) - Mitre Attack Navigator for Attack Patterns
	- **AI Atlas** - (Inactive) - Mitre Atlas Navigator for Attack Techniques
	- **Malware MBC** - (Inactive) - Mitre Malware MBC Navigator for Malware
	- **Attack Flow** - (Inactive) - Mitre CTiD Attack Flow for TTP Sequence Visualisation
	- **D3FEND** - (Inactive) - Mitre D3FEND Defence Graph for Defence Graphs

#### 2.1.1 Visual Area inside the "Composer" tab

The complete Visual Area inside the "Composer" tab is split into two different iFrames:

1. **Visual-Composer-Widget (8 columns)** - This iFrame contains a specialised visualisation designed for the "Composer" tab, as described below
2. **Form-Webpage-Widget (4 columns)** - This iFrame contains a specialised form and webpage designed for the "Composer" tab, that shows the form of the icon selected in the visual-composer-widget, as described below

##### 2.1.1.1 Visual-Composer-Widget

 The widgets is 3 separate svgs, which work together in a coordinated workflow, and leverage a common set of icons:

 1. Treeview left, no labels, just icons (4 columns)
 2. `Scratch` right bottom half (8 columns, bottom half)
 3. `Promote` right top half (8 columns, top half)

##### 2.1.1.1.1 Sightings-Treeview (no title) - left 4 cloumns, full height
 
 This svg is a treeview depending on the current selection of the radio buttons, in this case Sightings, so the treeview is a list of sightings, with the following icons, but no labels except for the head label, which is "Sightings", note that the first icon tree is open it is 3 at the first level and one of those is open with 3rd level children, all of the other icons are first level:
	```text
	Sightings
	- https://github.com/os-threat/images/blob/main/img/rect-sighting-alert.svg
		- https://github.com/os-threat/images/blob/main/img/rect-identity-system.svg
		- https://github.com/os-threat/images/blob/main/img/rect-identity-individual.svg
		- https://github.com/os-threat/images/blob/main/img/rect-observed-data.svg
			- https://github.com/os-threat/images/blob/main/img/rect-email-message.svg
			- https://github.com/os-threat/images/blob/main/img/rect-email-addr.svg
			- https://github.com/os-threat/images/blob/main/img/rect-relationship.svg
			- https://github.com/os-threat/images/blob/main/img/rect-url.svg
	- https://github.com/os-threat/images/blob/main/img/rect-sighting-hunt.svg
	- https://github.com/os-threat/images/blob/main/img/rect-sighting-enrichment.svg
	```

Scaling the icons and some clever illusrations, you shoudl be able to represent a pretty realistic treeview illustration. this svg has no title on it, only the label at the  top of the tree control.

##### 2.1.1.1.2 `Scratch` right bottom half (8 columns, bottom half)

In this bottom half, there are icons, without edges between any of them, but with icon titles below the icons:

| ID | Title | SVG |
|----|-------|-----|
| A | `Unauthorized Process` | https://github.com/os-threat/images/blob/main/img/rect-oca-process.svg |
| B | `Socket Connection` | https://github.com/os-threat/images/blob/main/img/rect-network-traffic-sock.svg |
| C | `Malware` | https://github.com/os-threat/images/blob/main/img/rect-malware.svg |

At the top left of the bottom half, there is a label "Scratch" 

###### 2.1.1.1.3 `Promote` right top half (8 columns, top half)

In this top half, there are icons, with edges forming a DAG, top down from a single Sighting object. there are labels below the icons, to indicate the type of object and the edge names that link them to the Sighting object. The view is the exact same as shown in the Sightings-Treeview, but the icons are larger, they have labels and the edges are labelled.

| ID | Title | SVG |
|----|-------|-----|
| 1 | `Sighting Alert` | https://github.com/os-threat/images/blob/main/img/rect-sighting-alert.svg |
| 2 | `Microsoft Exchange` | https://github.com/os-threat/images/blob/main/img/rect-identity-system.svg | # Selected icon in the viz, shown in the form
| 3 | `Naive User` | https://github.com/os-threat/images/blob/main/img/rect-identity-individual.svg |
| 4 | `Observed Data` | https://github.com/os-threat/images/blob/main/img/rect-observed-data.svg |
| 5 | `Phishing Email` | https://github.com/os-threat/images/blob/main/img/rect-email-message.svg |
| 6 | `Threat Address` | https://github.com/os-threat/images/blob/main/img/rect-email-addr.svg |
| 7 | `dervied-from` | https://github.com/os-threat/images/blob/main/img/rect-relationship.svg |
| 8 | `Suspicious URL` | https://github.com/os-threat/images/blob/main/img/rect-url.svg |

| Source | Target | Edge |
|--------|--------|------|
| 1 | 2 | `where-sighted` |
| 1 | 3 | `where-sighted` |
| 1 | 4 | `observed-data` |
| 4 | 5 | `observation-objects` |
| 4 | 6 | `observation-objects` |
| 4 | 7 | `observation-objects` |
| 4 | 8 | `observation-objects` |
| 5 | 8 | `derived-from` |



##### 2.1.1.2 Form-Webpage-Widget (4 columns)

on the form, we will be showing an "Identitiy" form for the selected "system" class of an identity object, with the title at the top left, and Update/Cancel buttons at the top right. the form should generally a field on the left half, and a field on the right half of the form, where the data is short. If it is long data, then put it in a textarea.  Note thow the external references field is actually a list of objects, each with four fields, so each object takes two rows, and there should be a plus/minus control near it to prepare another objectThe form is based on the Stix schema for the identity object, and the example JSOn is shown below.

```json
{
	"type": "identity",
	"spec_version": "2.1",
	"id": "identity--8c426b76-4e47-4855-bc03-9b9e43d07d97",
	"created": "2026-02-08T00:50:11.237Z",
	"modified": "2026-02-08T00:50:11.237Z",
	"name": "Microsoft Exchange",
	"description": "My Local Exchange Server",
	"roles": [
		"server"
	],
	"identity_class": "system",
	"sectors": [
		"technology"
	],
	"external_references": [
		{
			"source_name": "Exchange Server",
			"description": "our email server",
			"url": "https://mail.echange.microsoft.com",
			"external_id": "admin"
		}
	]
}
```

#### 2.1.2 Ilustration size and style

As stated above, use a scientific poster style, so a science editorial with larger text. Include textbox expalanations where possible, but no title, as it will be used inside a slide with a title. the page described above must be fit into the same Elecrtron app illustration used earlier, but  used in a whole new illustration

### 2.2 Slide Layout

There are a series of sections to the slide, in the following order:
1. Title: Native OS-Triage: World's-first, rich Stix Incident reporting App
2. Left Hand side: Illustration: A diagram of the app, with the frontend, middle layer, bottom layer and hidden layer labelled.
3. Right Hand side: Text: A description of the Stix Incident Reporting App, integration with Mitre Attack Navigator, Mitre Atlas Navigator, Mitre Malware MBC Navigator, and Mitre D3FEND Defence Graph at the Incident level, able to interact with other apps, CACAO Roaster, CACAO SOARCA, mitre Caldera, Jupyter Notebook, OCSF Alerts, CISA CSET, and other apps, more than can be shown in the diagram.
4. Footer: Text: For the moment just put some place holder text in the centre of the footer about this series of slide, like "What We Have - OS-Triage" and a slide number, although this will change later as we add this section to other sections of the presentation.

#### 2.2.1 Title: Native OS-Triage: World's-first, rich Stix Incident reporting App

Subtitle: Create your own apps, add 3rd-party apps and services, integrate everything through simple scripts and flows.

#### 2.2.2 Left Hand side: Illustration: A diagram of the app, with the frontend, middle layer, bottom layer and hidden layer labelled.

stuff

#### 2.2.3 Right Hand side: Text: A description of the Stix Incident Reporting App, and its integration wiht 3rd party apps and services.

integration with Mitre Attack Navigator, Mitre Atlas Navigator, Mitre Malware MBC Navigator, and Mitre D3FEND Defence Graph at the Incident level, able to interact with other apps, CACAO Roaster, CACAO SOARCA, mitre Caldera, Jupyter Notebook, OCSF Alerts, CISA CSET, and other apps, more than can be shown in the diagram.

## 3. Native OS-Scan: World's-first, semantic OSINT Scanning System


# OS Scan — science-poster brief: 254 OSINT sources, 254 modules, one semantic picture

A single large **science poster** — the information density of a journal graphical abstract, typeset large enough to read across a room. Flat, modern, vector. **No machinery, no brass, no glass pipes, no looms, no engraved plaques, no antique ornament.** Shapes are diagrammatic, type does the explaining.

**The one idea the poster exists to communicate:** open-source intelligence comes from *hundreds of small tools, local analysers and APIs, each with a narrow viewpoint and its own private output format*. OS Scan pairs every one of them with its own **module** — a unique conversion recipe — producing **one shared semantic form**: a subgraph on a common, extensible ontology. Subgraphs accumulate as a scan runs, and a **separate rules engine** then adds them together into a single stored **project context**.

**And the reason this matters now:** almost none of it is proprietary. **240 of the 254 sources cost nothing to use, 160 need no account at all, and 77 are open-source software you run on your own machine.** This is not a licensed intelligence product with a data moat — it is the open OSINT commons, made to compose.

**The subject of this poster is the sources.** The conversion is deliberately a thin, quiet band. Ground truth: `.docs/analysis/osint_services.json` (231 catalogued services: 177 `external-api`, 41 `local`, 13 `cli`), the 27 tool skills in `.cursor/skills`, `source_illustration_apis.md`, `source_illustration_cli.md`, ontology `.docs/docs-for-cli-tools/_Current_Ontology.md`.

---

## Canvas allocation — hold these proportions

Read **right to left**. The width budget is a hard instruction, not a suggestion: an earlier attempt failed by elaborating the middle.

| Zone | Width | Content | Visual weight |
|---|---|---|---|
| **A · OSINT SOURCES** | **right 55%** | 254 sources as labelled points inside 25 topic clouds, in three banks — APIs, local analysers, CLI tools — plus subject entry points and format specimens | **dominant: the poster's subject** |
| **B · THE OS SCAN MODULES** | centre 15% | a thin vertical band; each source line passes its own module card and exits as a subgraph in the shared form | quiet, flat, diagrammatic |
| **C · TEMPORARY SUBGRAPHS** | centre-left 15% | per-scan groups: an ordered sequence of emitted subgraphs collecting into one tray | medium |
| **D · RULES ENGINE → PROJECT CONTEXT** | left 15% | a separate rules engine — if/then/else logic and decision tables — adding the groups into one graph; a shelf of stored project contexts | medium, calm |

**Flow.** 254 differently-shaped output specimens leave the clouds → each crosses the band through its own module card → all emerge as subgraphs built from the same tiles → subgraphs stack in scan order into temporary-subgraph groups → a separate rules engine adds the groups into one project context → the context joins the stored set.

**Two-tier reading.** At three metres a viewer reads only: **254 SOURCES → 254 MODULES → ONE SEMANTIC FORM → RULES → ONE PROJECT CONTEXT**, plus the four zone headers. At fifty centimetres every source is individually named and every count is legible. Design both layers deliberately.

**One right-to-left exception.** A single slim arrow returns from Zone C to the subject entry points in Zone A: workflow chaining, where one source's semantic output becomes the next source's input. Label it, keep it thin, and let it be the only arrow pointing back.

---

## Drawing convention — how every subgraph node is rendered

Subgraphs appear in Zones B, C and D and are all drawn identically. This is a rendering standard rather than part of any one zone: get it right once and the whole poster is consistent.

**A node is a rounded square tile, filled with a flat colour, with a simple white line icon drawn centred on it.** No text inside the tile; labels sit outside on a leader line. Tile colour is not decorative and is not per-node — **it is keyed to the node's archetype**, taken from the shared catalogue:

| Archetype | Tile colour | What it is | Types defined |
|---|---|---|---:|
| `ENTITY` | **`#3B82F6`** blue | an identifiable thing — host, domain, email, service | 71 |
| `SUBENTITY` | **`#F97316`** orange | a component belonging to a parent — port, link, software | 13 |
| `DESCRIPTOR` | **`#F59E0B`** amber | a fact or judgement attached to a thing | 231 |
| `DATA` | **`#14B8A6`** teal | an evidence payload | 30 |
| `CATEGORY` | **`#14B8A6`** teal | a grouping branch — `NETWORKS`, `APPLICATIONS` | 15 |
| `INTERNAL` | **`#8B5CF6`** violet | the scan anchor, not a finding | 1 |

**The white icon says which type it is.** A globe on a domain tile, a server on a host, a plug on a port, a cog on a service, a key on an SSH host key, a shield on a vulnerability, an envelope on an email, a bust on a person, a building on an organisation, a chip on an operating system, a pin on a location, an antenna on a wireless access point.

**Edges are thin plain lines with the relation lettered along them**, and there are only three: `contains`, `had`, `listens-to`. Because amber descriptor tiles always hang off blue entity tiles by `had`, every subgraph on the poster reads as **blue trunk, teal branches, orange components, amber leaves** — a shape a viewer learns once and then recognises everywhere.

**Keep this separate from the source encoding.** Zone A's green/amber/red says what a source *costs*; these tile colours say what a node *is*. To stop the two being confused, **sources are small circles and nodes are rounded squares** — different shape languages entirely.

---

# ZONE A · OSINT SOURCES — right 55% of the poster

This zone is the reason the poster exists. It must feel like a **census**: 254 individually identifiable things, grouped by subject matter, each visibly different from its neighbours in what it costs, what it needs, what it touches and what it emits.

**Three banks, one visual register.** All three are drawn the same way — as **soft-edged tinted topic clouds** holding labelled points. Do not give any bank a different treatment; the point is that a local regex analyser, a port scanner and a commercial threat feed are all just *sources with a narrow view*, and OS Scan treats them identically.

| Bank | Sources | Clouds | What it is | Placement |
|---|---:|---:|---|---|
| **API services** | **177** | 11 | somebody else's server, reached over the network | upper right |
| **Local analysers** | **41** | 7 | open-source code in this repository, extracting meaning from material already fetched | middle right |
| **CLI tools** | **36** | 7 | open-source binaries run on your own machine | lower right |

**Clouds are not weather.** Render them flat — soft-edged tinted regions, like density areas on a scatter plot or sets on a Euler diagram. Each carries a large header, its count as a big numeral, and a one-line statement of what it knows about. Area is proportional to membership. Clouds may overlap slightly where topics adjoin.

## A1 · How to draw one source

Each source is one **labelled point**, named in small type at detail range. Five encoding channels, shown in a large flat key panel at the zone's lower right:

| Channel | Meaning | Values |
|---|---|---|
| **Fill hue** | what it costs | **green** = free, no account (94 API + 41 local + 25 CLI = **160**) · **amber** = free key or optional key (73 + 0 + 7 = **80**) · **red** = paid or mandatory provider account (10 + 0 + 4 = **14**) |
| **Solid vs ring** | what it contributes | **solid dot** = positive producer, writes new structure (94 + 41 + 29 = **164**) · **open ring** = negative verifier, where a clean miss *is* the finding (83 + 0 + 7 = **90**) |
| **Point outline weight** | how it looks | heavy = **active**, touches the target · light = **passive**, asks a provider · none = **local**, works on material already held |
| **Name bold and underlined** | module already built | 8 CLI tools ship new-style semantic modules: **Nmap, Netdiscover, Nerva, Pius, Subfinder, httpx, Katana, Nuclei**. Typographic rather than shape-based, so it cannot be confused with subgraph tiles |
| **Hollow grey dot, name struck through** | upstream dead | 10 APIs: **S3 Bucket Finder, Certificate Transparency, CommonCrawl, DNSDumpster, Flickr, MySpace, searchcode, Sublist3r, BinaryEdge**, and one further catalogued failure |
| **Small glyph suffix** | CLI runtime constraint | **⚡** needs root / raw sockets (4: Nmap, Naabu, Netdiscover, Aircrack-ng) · **🐧** Linux/WSL only (4: Netdiscover, Nosey Parker, Metasploit, Aircrack-ng) · **⚙** no network at all (1: mapcidr) |

**The openness banner.** Across the top of Zone A, set large: **160 need no account · 240 cost nothing · 77 are open-source software.** Then a three-segment bar showing 160 green, 80 amber, 14 red out of 254. Red must read as a thin sliver. This is the poster's political point and it belongs in Zone A, not in the margin.

## A2 · Format specimens — the problem, stated visually

Along the **inner edge of Zone A**, where the sources meet the module band, place a row of **small format specimens**: literal thumbnails of raw output, drawn as little code cards in monospace. **Letter the real parameter names.** Generic braces and squiggles will not do — the whole argument of the poster is that these documents have genuinely different keys, nesting and shapes, and a viewer must be able to read them and see that.

| Specimen | Structure to letter (real keys) | Emitted by |
|---|---|---|
| **XML, deep tree** | `<nmaprun scanner= args= start= version=>` → `<host>` → `<status state="up" reason="echo-reply"/>` → `<address addr= addrtype="ipv4"/>` → `<port protocol="tcp" portid="22">` → `<state state="open"/>` → `<service name="ssh" product="OpenSSH" version="8.9p1"/>` → `<cpe>` → `<osmatch name= accuracy="96"/>` → `<hop ttl= ipaddr= rtt=/>` | Nmap `-oX` |
| **JSON Lines, flat records** | `{"timestamp","input","url","host","port","status_code","title","webserver","tech":[],"cdn_name","content_length"}` | httpx |
| **JSON Lines, deeply nested** | `{"template-id","matched-at","type","host","ip","info":{"name","severity","classification":{"cve-id","cvss-score"}}}` | Nuclei |
| **JSON Lines, three keys only** | `{"host","input","source"}` | Subfinder |
| **JSON bundle with envelope** | `{"schema":"nerva_fingerprint_v1","record_count","records":[{"host","port","protocol","ip"}]}` | Nerva, Pius, Titus |
| **JSON, tool-specific keys** | `{"cms_id","cms_name","cms_url","detection_param","wp_version","wp_users"}` | CMSeeK |
| **JSON array of one** | `[{"url","detected","firewall","manufacturer","trigger_url"}]` | WAFW00F |
| **JSON, flat geo** | `{"ip","hostname","city","region","country","loc","org","postal","timezone"}` | IPInfo.io |
| **JSON, wrapped in `data`** | `{"data":{"ipAddress","abuseConfidenceScore","countryCode","usageType","isp","totalReports","lastReportedAt"}}` | AbuseIPDB |
| **JSON, array inside `data`** | `{"data":{"domain","pattern","emails":[{"value","type","confidence","first_name","position"}]}}` | Hunter.io |
| **JSON, parallel arrays** | `{"ip_str","ports":[],"hostnames":[],"asn","org","data":[{"product","version","banner"}]}` | SHODAN |
| **Fixed-width text table** | header `IP · At MAC Address · Count · Len · MAC Vendor / Hostname`, ragged rows, footer `N Captured ARP Req/Rep packets, from N hosts` | Netdiscover `-P` |
| **No keys at all — a coded answer** | a DNS reply of `127.0.0.2` plus a TXT reason string. The listing verdict *is* the address returned | Spamhaus Zen and the DNSBL family |
| **CSV with a long header** | `BSSID, First time seen, Last time seen, channel, Speed, Privacy, Cipher, Authentication, Power, # beacons, # IV, LAN IP, ID-length, ESSID, Key` | Aircrack-ng airodump |
| **Terminal report text** | grader lines such as `TLS 1.2   offered`, `BREACH   potentially VULNERABLE` | testssl.sh, whatweb |
| **Bare computed lines** | `10.0.0.0/24` in, `10.0.0.1` `10.0.0.2` … out. No keys, no network | mapcidr |
| **In-process Python objects** | no document at all — a local analyser hands back typed values directly from parsed content | the 41 local analysers |
| **Redacted payload** | `{"rule_name","match":{"snippet":"████","capture":"████"},"provenance":{"repo_path","commit","blob_id"}}` | Nosey Parker, Titus, TruffleHog, Trajan |
| **Dead endpoint** | an empty response box with a diagonal strike | the 10 struck-through APIs |

**The one callout that makes the whole poster land.** Beside the specimen row, a small panel titled **"the same fact, eight different names"**, showing how these sources each name *an IP address*:

```
addr=        (Nmap XML)        ip           (IPInfo.io)
ipaddr=      (Nmap traceroute) ipAddress    (AbuseIPDB)
host         (httpx, Nerva)    ip_str       (SHODAN)
IP           (Netdiscover)     LAN IP       (airodump CSV)
```

Caption in large type beneath the row: **254 sources. No two output contracts the same.** This is precisely why each source needs its own module.

## A3 · Subject entry points

Between the format specimens and the clouds, a row of **labelled entry points** — flat chips, not taps or valves — each naming a subject class you can ask about, with thin leader lines fanning to *every* cloud that accepts it. One question, pulled through dozens of viewpoints at once.

| Entry point | API sources reachable | Anchors the subgraph on |
|---|---:|---|
| Domain / hostname | **62** | `DOMAIN_NAME` / `HOST` |
| IP / netblock | **54** | `HOST` / `SYSTEM` |
| Email / identity | **32** | `EMAILADDR` |
| Multi-input | **17** | (multiple) |
| Crypto address | **4** | `BITCOIN_ADDRESS` |
| Phone number | **4** | `PHONE_NUMBER` |
| Web URL | **2** | `HOST` / `CDN` |
| Organisation | **2** | `COMPANY_NAME` |

**CLI entry points (36):** URL / web target **13** · IP / netblock **6** · Domain / hostname **4** · Files or repos **3** · Org or dork query **2** · LAN or wireless interface **2** · CI-CD or cloud account **2** · Host+IP+service **1** · Host+IP+email+company **1** · Captured traffic **1** · LLM endpoint **1**.

**Local entry points (41) are different in kind, and the poster should show it.** Local analysers are seeded almost entirely by *what other sources already produced* — fetched page content, resolved hostnames, discovered URLs, downloaded files. Their leader lines therefore come not from the entry-point row but **from the return arrow**, and they should sit physically nearest it. They are the layer that squeezes extra meaning out of evidence already in hand, at no cost and with no network traffic.

Make the imbalance visible in leader-line density: *Domain* fans to dozens of sources, *Crypto address* to a handful. A horizontal bar beneath the chips prints the API spread: **62 · 54 · 32 · 17 · 4 · 4 · 2 · 2**.

**Six sources have no entry line at all** — their evidence arrives physically, from outside the poster's right edge: **Aircrack-ng** (radio), **Netdiscover** and **nbtscan** (the local segment), **Vespasian** (captured traffic), **Nosey Parker** and **TruffleHog** (local files and repositories).

## A4 · The API bank — 177 sources, 11 clouds, upper right

**① THREAT REPUTATION · 58** — the largest cloud on the poster. **39 green / 18 amber / 1 red**, and the defining fact: **57 of 58 are open rings**. The whole cloud answers one question — *"is this thing listed?"* — and on a clean target the answer is no. It consumes voraciously (42 sources take IPs, 28 netblocks, 26 domains) and produces almost nothing new: it attaches judgements to things other sources found. Named: Spamhaus Zen, SORBS, SpamCop, SURBL, UCEPROTECT, blocklist.de, CINS Army, DroneBL, Greensnow, CleanTalk, Emerging Threats, Internet Storm Center, Talos, XForce, VirusTotal, GreyNoise (+Community), AbuseIPDB, abuse.ch, Abusix, ThreatFox, ThreatCrowd, Threat Jammer, Maltiverse, Pulsedive, PhishTank, PhishStats, OpenPhish, Google SafeBrowsing, MalwarePatrol, MetaDefender, Fraudguard, IPQualityScore, BotScout, CallerName, Project Honey Pot, Zone-H, VXVault, CyberCrime-Tracker, Iknowwhatyoudownload, botvrij.eu, Steven Black Hosts, CoinBlocker, BitcoinAbuse, Bitcoin Who's Who, eight DNS filters (AdGuard, CleanBrowsing, CloudFlare, Comodo, OpenDNS, Quad9, Yandex, DNS for Family), FortiGuard Antispam, VoIPBL, multiproxy.org, and one red point: **spur.us**. Many are community or non-profit projects — mark abuse.ch, PhishTank, Spamhaus and AlienVault OTX as open community data.

**② ATTACK SURFACE & INFRA · 43** — the cloud that grows the frame everything else hangs on. **17 / 21 / 5**; **37 solid dots**. 36 members produce domain or host names, 15 produce IPs. Named: Censys, SecurityTrails, BuiltWith, CertSpotter, Crobat, CRXcavator, DNSGrep, DNSDB, Mnemonic PassiveDNS, ThreatMiner, HackerTarget, Robtex, NetworksDB, RIPE, BGPView, URLScan.io, ReverseWhois, SpyOnWeb, ViewDNS.info, Zetalytics, ZoneFile.io, FullHunt, LeakIX, RiskIQ, CIRCL.LU, AlienVault OTX, Hybrid Analysis, grep.app, Google Tag Manager, WhatCMS, Apple iTunes, Bing Shared IPs, OpenNIC, TOR Exit Nodes; red: **C99, ProjectDiscovery Chaos, F-Secure Riddler.io, Whoisology, Whoxy**. RIPE and ARIN are public internet registries — open by mandate.

**③ PEOPLE & IDENTITY · 28** — produces the identity spine: 12 emails, 7 person or account handles, 6 phone numbers. **16 / 10 / 2**; **25 solid dots**. Named: Hunter.io, EmailCrawlr, EmailFormat, Skymem, Snov, Clearbit, FullContact, Gravatar, Keybase, ARIN, StackOverflow, GitHub, SlideShare, Twitter, Venmo, Social Media Profile Finder, JsonWHOIS, NameAPI, Trumail, Debounce, TextMagic, AbstractAPI; red: **Seon, Social Links**.

**④ BREACHES & LEAKS · 13** — fed by a single entry point: **12 of 13 consume Email**. Polarity near-even (6 solid / 7 ring). Named: HaveIBeenPwned and Dehashed (both red), IntelligenceX, Leak-Lookup, PasteBin, Psbdmp, EmailRep, Trashpanda, Ahmia, Onion.link, Onionsearchengine, TORCH, Wikileaks.

**⑤ GEOLOCATION & PHYSICAL · 10** — where the free-key economy concentrates: **1 green / 9 amber**. Named: IPInfo.io, ipstack, ipapi.co, ipapi.com, ipregistry, Host.io, Google Maps, numverify, WiGLE, and the single no-account point **OpenStreetMap** — open data, community-mapped.

**⑥ COMPANY & REGISTRY INTEL · 6** — small, but the only API cloud producing the Organisation seam in volume. Named: OpenCorporates, GLEIF, DuckDuckGo, Wikipedia Edits, Twilio, Koodous. OpenCorporates, GLEIF and Wikipedia are open registries.

**⑦ VULNERABILITIES · 5** — SHODAN, Onyphe, Open Bug Bounty, PunkSpider, HackerOne (Unofficial). **4 of 5 are rings**: no disclosed vulnerability is the normal finding.

**⑧ CLOUD EXPOSURE · 5** — Amazon S3 Bucket Finder (struck through), Azure Blob, Digital Ocean Space, Google Object Storage, Grayhat Warfare. All five consume domain names.

**⑨ WEB CONTENT & HISTORY · 5** — Archive.org, CommonCrawl (struck through), Google, Bing, AdBlock Check. Archive.org and CommonCrawl are non-profit open corpora.

**⑩ ANONYMISATION INFRA · 2** — Focsec, NeutrinoAPI. Answers *"is this traffic hiding?"*

**⑪ CRYPTO ASSETS · 2** — Blockchain, Etherscan. The poster's most isolated topic: almost nothing else connects to it.

## A5 · The local-analyser bank — 41 sources, 7 clouds, middle right

**Draw these clouds with the same treatment as the API clouds** — same soft edges, same labelled points — but note the defining facts in the bank header: **all 41 are green, all 41 are solid dots, none touches the network, and every one is open-source code in this repository.** They are the cheapest intelligence on the poster and the only bank with no failure modes, no keys and no rate limits.

**⓵ IDENTIFIER EXTRACTION · 11** — pulls people, money and organisations out of content already fetched: `sfp_email`, `sfp_phone`, `sfp_names`, `sfp_pgp`, `sfp_company`, `sfp_countryname`, `sfp_bitcoin`, `sfp_ethereum`, `sfp_iban`, `sfp_creditcard`, `sfp_hashes`.

**⓶ WEB ARTEFACTS & ANOMALIES · 10** — reads what a site accidentally reveals: `sfp_strangeheaders`, `sfp_cookie`, `sfp_errors`, `sfp_webframework`, `sfp_webanalytics`, `sfp_filemeta`, `sfp_intfiles`, `sfp_junkfiles`, `sfp_base64`, `sfp_binstring`.

**⓷ DNS RESOLUTION & EXPANSION · 8** — the quiet workhorse cloud that turns names into addresses and finds more names: `sfp_dnsresolve`, `sfp_dnsbrute`, `sfp_dnscommonsrv`, `sfp_dnsneighbor`, `sfp_dnsraw`, `sfp_dnszonexfer`, `sfp_similar`, `sfp_tldsearch`.

**⓸ CRAWLING & PROBING · 7** — the only local analysers that reach out: `sfp_spider`, `sfp_pageinfo`, `sfp_webserver`, `sfp_portscan_tcp`, `sfp_sslcert`, `sfp_subdomain_takeover`, `sfp_crossref`. Give these points a heavy active outline; the other 34 get none.

**⓹ REGISTRY LOOKUPS · 2** — `sfp_whois`, `sfp_hosting`.

**⓺ SOCIAL & ACCOUNTS · 2** — `sfp_accounts` (checks 500+ sites for matching handles), `sfp_social`.

**⓻ CUSTOM FEEDS · 1** — `sfp_customfeed`, the operator's own blocklist.

## A6 · The CLI-tool bank — 36 sources, 7 clouds, lower right

**Same cloud treatment again.** The bank header carries the key fact: **every one of these 36 is open-source software.** Four carry ⚡, four carry 🐧, one carries ⚙.

**⓵ ATTACK SURFACE & INFRA · 15** (11 free / 3 optional key / 1 account) — the densest producer on the poster. **Nmap** ⚡🐧 — the single richest output here: host status, port state, service product and version, CPE, OS match accuracy, traceroute hops, SSH host keys. **Netdiscover** ⚡🐧 — ARP on the local segment, giving IP, MAC and vendor; the only source with no structured mode at all. **Nerva** — protocol fingerprint of open ports. **Naabu** ⚡ — fast SYN/CONNECT sweep. **dnsx** — resolution and DNS records. **mapcidr** ⚙ — netblock expansion computed locally, touching no network. **NTLMRecon** — HTTP NTLM challenge into Windows domain and forest names. **nbtscan** — NetBIOS names on the local segment. **onesixtyone** — SNMP community-string sweep. **dnstwist** — domain permutations and lookalikes. **Julius** — fingerprints LLM and AI inference endpoints (shadow AI). **Subfinder**, **tldfinder**, **Pius** — passive expansion: subdomains, private TLDs, organisation to domains and RIR CIDRs. **uncover** (red) — the one point whose line runs *upward into the API bank*, because it queries Shodan, Censys, FOFA and Netlas rather than the target.

**⓶ WEB CONTENT & TECH · 9**, all free and local — **httpx** (probe, status, title, technology, CDN), **Katana** (JavaScript-aware crawler, paths and methods), **CMSeeK** (170+ CMS platforms), **WAFW00F** (firewall fingerprint), **webanalyze** and **Wappalyzer** (technology stack detection), **WhatWeb** (web fingerprint, plugin-driven), **testssl.sh** (TLS configuration and cipher grading), **Vespasian** (passive and unusual: fed by captured HAR, Burp or mitmproxy traffic, emitting OpenAPI, GraphQL SDL or WSDL).

**⓷ BREACHES & SECRETS · 5**, all **rings**, and the only CLI tools anchored on code and companies rather than hosts — **Nosey Parker** 🐧, **Titus** (its Go successor), **TruffleHog** (verified credential detection), **snallygaster** (secret and forgotten files on web servers), **Trajan** (red; CI/CD supply chain across GitHub Actions, GitLab CI, Azure DevOps, Jenkins, JFrog). The only cloud whose output specimens show black redaction bars.

**⓸ VULNERABILITIES · 4** — **Nuclei** (amber, **ring**: a template scanner where a clean miss is a valid result; emits four CVE severity tiers), **Metasploit** 🐧 (auxiliary and scanner modules), **retire.js** (known-vulnerable JavaScript libraries), **Augustus** (red, **ring**: LLM safety scanning for prompt injection and jailbreak, against a metered model backend).

**⓹ CLOUD EXPOSURE · 1** — **Aurelian** (red): AWS, Azure and GCP reconnaissance from a company name, requiring real cloud credentials.

**⓺ WIRELESS · 1** — **Aircrack-ng** ⚡🐧: the only source on the poster seeded by *physical radio*. Draw a small antenna and no input line.

**⓻ PEOPLE & IDENTITY · 1** — **Recon-ng** (amber): the most polyvalent single source here, producing across six different seams (IP, domain, port, email, person, phone).

## A7 · Cloud tinting by ontology branch

Give each cloud a **secondary tint** keyed to the ontology branch its sources write into, so a viewer can follow a colour from Zone A all the way to the project context in Zone D.

| Branch | API | Local | CLI | Total |
|---|---:|---:|---:|---:|
| `SECURITY` | 71 | 1 | 5 | **77** |
| `NETWORKS` | 45 | 11 | 16 | **72** |
| `IDENTITY` | 28 | 7 | 1 | **36** |
| `APPLICATIONS` | 10 | 14 | 10 | **34** |
| `ENVIRONMENT` | 10 | 1 | 0 | **11** |
| `VULNERABILITIES` | 5 | 0 | 4 | **9** |
| `ORGANISATION` | 6 | 3 | 0 | **9** |
| `FINANCIAL` | 2 | 4 | 0 | **6** |

The two dominant tints — `SECURITY` (77, mostly descriptor-only verification) and `NETWORKS` (72, mostly frame-building production) — restate the bank asymmetry in colour.

## A8 · What Zone A must say without words

1. **There are an enormous number of these, and they are all different.** 254 named points, 25 clouds, nineteen incompatible output formats.
2. **They do opposite jobs.** The API bank is dominated by a vast cloud of open rings (verification); the local and CLI banks are almost entirely solid dots (production). 164 producers, 90 verifiers.
3. **It is overwhelmingly open and free.** 160 need no account, 240 cost nothing, 77 are open-source software. Red is a sliver of 14.
4. **Every one sees only a sliver.** No single point in this zone could answer a real intelligence question alone — which is the entire reason for everything to its left.

---

# ZONE B · THE OS SCAN MODULES — centre 15%

**Draw this as a flat process band, not a machine.** A single vertical strip of neutral tone crossing the poster's full height. It has no moving parts, no pipes, no housing and no ornament. Its entire visual job is to be *one* thing that *everything* passes through.

**The recipe is a module.** Every source is paired with exactly one **OS Scan module**: the small piece of software that knows that source's command line, endpoint or parsing job, runs it, reads its private output, and converts it into the shared semantic form. The module *is* the recipe. Label the band **OS SCAN MODULES** and label a card **one module per source**.

**What happens inside the band.** Every source's line enters from the right, passes through **its own module card**, and leaves on the left as a subgraph in the shared form. Draw perhaps twenty-five cards at legible size and imply the rest as a fine stack — the viewer must understand there is **one module per source, 254 in total**.

**A module card** is a small flat rectangle with the source's name at its head and four labelled rows:

| Row | What the module specifies |
|---|---|
| **Run** | how to invoke this source — flags, structured-output switch, endpoint and parameters, or which held material to analyse |
| **Read** | which stream and format to parse, and for text-only sources the text-to-structure step |
| **Map** | each native key to its nugget type — `addr=` → `IPV4_ADDRESS`, `service@product+@version` → `SERVICE_VERSION`, `osmatch@name` → `OPERATING_SYSTEM`, `abuseConfidenceScore` → `MALICIOUS_IPADDR` |
| **Place** | which ontology branch the result hangs under, and the rule that gives each node its stable identity |

Three cards drawn at full size as worked examples, side by side, because they span the whole range: the **Nmap module** (rich native XML, dozens of mapped keys, the deepest subgraph on the poster), the **Netdiscover module** (a ragged fixed-width table with no structured mode, needing a parse step before anything can be mapped), and the **`sfp_email` module** (no external call at all — a regex over content already held, emitting two tiles). Same card shape, same four rows, wildly different contents. Caption: **254 sources, 254 modules, one semantic form.**

## B1 · The shared reference

A flat key panel beside the band — a legend, not an apparatus — showing what every module maps *into*:

- **361 defined nugget types** across the six archetypes (172 in the base catalogue, 189 in the extension), with the tile colours printed as the key.
- **Exactly 3 relations**, and no more: `contains` (parent to child) · `had` (thing to fact) · `listens-to` (service to port).
- **8 branches**: `NETWORKS`, `APPLICATIONS`, `ENVIRONMENT`, `VULNERABILITIES`, `SECURITY`, `IDENTITY`, `ORGANISATION`, `FINANCIAL`.
- **One open slot** marked *extensible*: new sources bring new concepts, added to the shared ontology rather than forked into a private one.

**What comes out.** Every subgraph leaving the band has the same five-part structure, whatever it came from: **provenance** (which source, which command, which target, when) · **anchor** (the subject it describes) · **branch** · **components** · **descriptors**. Draw them at **visibly different sizes** — `sfp_bitcoin` emits two tiles, Subfinder a three-tile stub, Nmap a twenty-tile tree — but built from the same tiles, colours and three edges.

**One small inset showing a real emitted subgraph**, tiles and icons drawn properly, from the Nmap module: a violet `SCAN_RECORD` tile at the head, `contains` down to a blue `HOST`, which `had` an amber `HOST_STATUS`, and `contains` a teal `NETWORKS` holding a blue `IPV4_ADDRESS`, and a teal `TRANSPORT` holding an orange `PORT` that `had` an amber `PORT_STATE`, with a blue `SERVICE` tile that `listens-to` that port and `had` amber `SERVICE_VERSION` and `CPE_URL`.

**A second inset, smaller but the highest contrast on the poster — the intellectual point.** Why a subgraph and not a flat data type. Take a real legacy type name and split it into tiles:

```
AFFILIATE_IPV6_ADDRESS   →   AFFILIATE SYSTEM ─contains→ NETWORKS ─contains→ IPV6_ADDRESS
```

with `INTERNAL_IP_ADDRESS` and `WEBSERVER_STRANGEHEADER` shown cracking open the same way — both of them real outputs of the local bank. Caption: **these were never types — they were sentences with the joints removed.** Keep this inset small; let contrast, not size, carry it.

---

# ZONE C · TEMPORARY SUBGRAPHS — centre-left 15%

Subgraphs do not go straight into the project. **As each service runs, it emits one subgraph, and the sequence of services in a scan collects into a group.**

**Draw a group as an open tray** holding an ordered, numbered stack of subgraphs — step 1 at the top, each subsequent step added below, the stack visibly growing and visibly *partial*. Label the tray **TEMPORARY SUBGRAPHS** with the scan's name. Show two or three trays: one complete, one mid-scan with empty slots still to fill, one small.

**Letter the real sequence down the side of the main tray**, one row per step, each row showing the source name and the subgraph it emitted:

> **1 Pius** organisation → domains + RIR CIDRs · **2 Subfinder** apex → subdomains · **3 dnsx** names → addresses · **4 httpx** addresses → live web + technology · **5 Katana** live URL → paths · **6 Nuclei** paths → findings

A second, shorter sequence beside it: **1 Netdiscover** segment → hosts · **2 Nmap** hosts → ports and services · **3 Nerva** open ports → protocol fingerprints.

And a third showing the local bank working on what the others fetched, at no cost: **`sfp_spider`** → page content · **`sfp_email`** → addresses · **`sfp_strangeheaders`** → header anomalies · **`sfp_sslcert`** → co-hosted names.

Plus a scatter of single-step enrichment rows dropping in from the Threat Reputation and Geolocation clouds: **AbuseIPDB**, **GreyNoise**, **VirusTotal** and **IPInfo.io**, each emitting a thin subgraph that attaches facts to hosts the sequences already found.

**Include the empty result as a real subgraph.** One row in the tray is a **ring** source that found nothing — drawn thin and hollow but structurally intact, with its provenance present. Caption: **"not listed" is a finding about the target, not a missing result.** With 90 of the 254 sources doing exactly this, the poster must show it as valid output.

**The return arrow.** From the tray, one slim arrow runs back rightward to Zone A, through two small labels: **select** (query the subgraphs you have — live hostnames, open `host:port` pairs, emails on this domain, fetched page content) and **transform** (reshape them into the next source's required input form). It reaches both the entry-point chips and, directly, the local-analyser bank. This is why a narrow viewpoint is tolerable: no source needs the whole picture, because each source's output becomes the next one's question.

---

# ZONE D · THE RULES ENGINE AND THE PROJECT CONTEXT — left 15%

**The adding-together is a separate system.** The modules in Zone B convert; they do not combine. Combining is done by an independent **rules engine — GoRules.io** — drawn as its own clearly-bounded block between the trays and the finished graph. Two systems, two jobs, and the poster should make the division obvious: modules convert one source, rules combine any two subgraphs.

**The rules are worked out in advance, not at scan time.** Because every module's output is documented against the shared ontology, the rule for merging any two sources' subgraphs can be **derived beforehand from those ontology documents** — before a single scan runs. Draw this as a small side panel above the engine: a row of per-source ontology documents feeding a grid of pairwise merge rules, captioned **rules derived from the ontology docs, ahead of the scan**. At scan time the engine is only *applying* a rule set already decided.

## D1 · How to draw the rules engine

Render it as **logic notation, not apparatus** — the visual language of a decision service, which is exactly what GoRules is. Two forms side by side:

**① Decision flow — if / then / else.** A small flowchart of diamond conditions and rectangular outcomes, with real branches lettered:

```
IF   node value matches an existing node
THEN merge into one node, attach both sets of facts
ELSE add as a new node

IF   existing node is SYSTEM  AND  new evidence has PORT + SERVICE
THEN reclassify as HOST
ELIF new evidence says CDN
THEN reclassify as CDN
ELSE leave as SYSTEM

IF   incoming nugget is a DESCRIPTOR
THEN attach via `had` to its anchor entity
ELSE place under its ontology branch via `contains`
```

**② Decision table — one row per condition.** A flat grid, the form GoRules actually authors in: input columns on the left, output columns on the right, **each row a single rule**. Letter it legibly, because a viewer reading this table understands the whole combination step:

| # | incoming type | existing node | evidence present | → action | → result |
|---|---|---|---|---|---|
| 1 | `IPV4_ADDRESS` | same value exists | — | merge | one node, facts joined |
| 2 | `IPV4_ADDRESS` | none | — | insert | new blue tile under `NETWORKS` |
| 3 | `PORT` + `SERVICE` | `SYSTEM` | port state open | upgrade | `SYSTEM` → `HOST` |
| 4 | `WEBSERVER_TECHNOLOGY` | `HOST` exists | — | attach `had` | amber tile on the host |
| 5 | `MALICIOUS_IPADDR` | `IPV4_ADDRESS` exists | listing returned | attach `had` | amber tile on the address |
| 6 | any | same value, different source | — | keep both provenances | one node, two source markers |
| 7 | any | no anchor present | — | hold | unresolved, flagged for review |

Show a **highlighted row** with a thin line running from it to the exact place in the graph where that rule fires. One row, one visible consequence — that is what makes the table read as a mechanism rather than a decoration.

## D2 · The project context

**Once scanning is complete, the engine outputs one graph.** Draw the trays feeding the engine and the engine feeding a single continuous **project context graph** — built from the same coloured tiles and white icons as everything upstream, but noticeably larger and far better connected, because this is the first object on the poster that could answer a real question.

Show the three things the rules achieved, each labelled and each visibly true in the graph:

1. **Same value, one node** — matching nodes from different sources fused, their amber facts fanning out from a single blue tile.
2. **Evidence upgraded a guess** — one tile stepping up a three-rung ladder, `SYSTEM → HOST / CDN`.
3. **Facts attached without changing the frame** — clusters of amber descriptor tiles hanging off entity tiles that other sources discovered. This is what 77 of the poster's sources spend their time doing.

**Provenance survives the merge.** Every branch still carries a small marker showing which source contributed it. The graph is one object, but it is never anonymous.

**The stored set.** Behind and to the left, a simple shelf of completed project contexts — each a small graph thumbnail with a project label, all the same size, neatly aligned, one being slid into place. Flat and unremarkable: a data store, not an archive or a library.

**The closing panel, small and quiet.** One stored context shown twice, sparse and rich, with the *same* question asked of both — *everything this host contains* — returning two tiles, then forty. Caption: **because containment is transitive, the question does not change as the picture deepens.**

---

## Typography, palette, materials

**This is a science poster.** Everything below replaces the ornamental register entirely.

- **Type:** a clean grotesque sans throughout. Four sizes only — poster title; zone headers (readable at three metres); cloud headers with big numerals; and body/label type. Zone headers set in caps. Counts always as numerals, never spelled.
- **Panels:** separated by whitespace and thin keylines. **No frames, borders, scrolls, cartouches, plaques, rivets or drop shadows.**
- **Surfaces:** flat vector fill. No gradients except the soft edge of a topic cloud. No texture, no metal, no glass, no paper grain.
- **Ground:** a single light neutral (near-white, faintly warm). Zones are distinguished by content density and tint, not background changes.
- **Palette discipline — hue means data and nothing else:** access tier in Zone A (green/amber/red), ontology branch as the cloud tints, and **node archetype** on every subgraph tile (blue/orange/amber/teal/violet). Everything structural — lines, the module band, module cards, trays, the rules block, the shelf — is neutral grey. **Nothing is coloured for atmosphere.**
- **Two colour systems, kept apart by shape:** source cost on circles, node archetype on rounded squares. See the drawing convention above.
- **Lines:** uniform weight for source-to-band leaders; slightly heavier for sequence steps in Zone C; one distinct dashed weight for the return arrow.
- **Annotation:** thin straight leader lines, no curves or ribbons.

---

## Label copy, ready to set

**Poster title:** OS Scan — 254 narrow viewpoints, one semantic picture.

**Zone headers:** `OSINT SOURCES` · `THE OS SCAN MODULES` · `TEMPORARY SUBGRAPHS` · `RULES ENGINE → PROJECT CONTEXT`

**Headline strip, large, across the top:** `254 SOURCES` · `177 API` · `41 LOCAL` · `36 CLI` · `160 NEED NO ACCOUNT` · `240 COST NOTHING` · `77 OPEN-SOURCE` · `164 PRODUCERS` · `90 VERIFIERS` · `361 NUGGET TYPES` · `6 ARCHETYPES` · `3 RELATIONS` · `8 BRANCHES`

**In-place captions:**

- **160 need no account · 240 cost nothing · 77 are open-source software** *(the openness banner, Zone A top)*
- **254 sources. No two output contracts the same.** *(format specimen row)*
- **the same fact, eight different names** *(the key-name panel)*
- **seeded by what the others already found** *(local-analyser bank)*
- **254 sources, 254 modules, one semantic form** *(the module band)*
- **one module per source** *(a module card)*
- **colour = archetype · icon = type** *(node convention key)*
- **contains · had · listens-to — and no more** *(ontology key)*
- **extensible: new sources bring new concepts** *(the open slot)*
- **these were never types — they were sentences with the joints removed** *(exploded-name inset)*
- **each service emits one subgraph; a scan collects the sequence** *(tray header)*
- **"not listed" is a finding about the target, not a missing result** *(the hollow subgraph)*
- **select → transform → ask the next source** *(return arrow)*
- **modules convert one source · rules combine any two subgraphs** *(between Zones B and D)*
- **rules derived from the ontology docs, ahead of the scan** *(the pairwise rule grid)*
- **one row, one rule** *(the decision table)*
- **same value → one node** *(at the merge)*
- **one project, one context** *(the finished graph)*
- **the question does not change as the picture deepens** *(closing panel)*

**Build-state note, small, near the module band:** of the 36 CLI tools, **8 ship new-style semantic modules**, 9 more have legacy modules awaiting conversion, and 19 are designed but not yet built. The 41 local analysers and 177 APIs all have legacy modules being moved to the same four-row form. Bold-underlined names mark what already runs — the poster shows the design and is honest about the build.

---

## Fidelity checklist

1. **Zone A occupies 55% of the width.** If the middle of the poster is more elaborate or more eye-catching than the right side, the poster has failed.
2. **Three banks, one visual register** — APIs, local analysers and CLI tools all drawn as clouds of points. No bank gets special treatment.
3. **25 clouds**, areas proportional to 58, 43, 28, 15, 13, 11, 10, 10, 9, 8, 7, 6, 5, 5, 5, 5, 4, 2, 2, 2, 2, 1, 1, 1, 1.
4. **254 points** — 177 API, 41 local, 36 CLI — individually named at detail range.
5. **Hue split** reads correctly at a glance: green dominant (160), amber substantial (80), red a sliver (14).
6. **The openness banner is legible from across the room.**
7. **Ring density** visibly highest in Threat Reputation (57 of 58) and API Vulnerabilities (4 of 5); the local bank has **no rings at all**.
8. **10 struck-through dead APIs**; **8 bold-underlined source names**; **⚡ on exactly 4**, **🐧 on exactly 4**, **⚙ on exactly 1**.
9. **Format specimens carry real, readable parameter names** — not generic braces — and the eight-different-names panel is legible.
10. **One band, one module card per source.** No second conversion path, and no machinery anywhere on the poster.
11. **Every node everywhere is a coloured square with a white icon**, coloured by archetype using the six catalogue colours, labelled outside the tile.
12. **Only three relation labels appear on any edge**, plus one ontology slot marked extensible.
13. **Subgraphs vary in size but not in construction** — same tiles, same colours, same three edges.
14. **Trays are ordered and numbered**, visibly partial, and contain **one hollow subgraph** that is structurally complete.
15. **The return arrow is the only line pointing right**, and it reaches the local-analyser bank directly.
16. **The rules engine is a visibly separate block from the modules**, drawn as if-then-else logic plus a decision table with one rule per row, and at least one row linked to the place in the graph where it fires.
17. **The pairwise rule grid shows rules coming from ontology documents**, not from the scan.
18. **The project context is the largest, most connected graph on the poster**, and every branch still shows its source.
19. **No brass, no glass, no gears, no looms, no textiles, no engraved plates, no antique ornament of any kind.**

---

## Emphasis instruction — read this before drawing

The failure mode of this poster is an impressive middle. The conversion step is conceptually the invention, but visually it is the **least** interesting thing here: one plain band, a stack of small cards, one legend.

What earns the space is the **census on the right** — 254 individually named sources across three banks, sorted into 25 topics, each with its own cost, access requirement, posture, runtime constraint and incompatible output format. A viewer should be able to stand in front of Zone A for a full minute finding things, and should come away with two realisations: *somebody has actually catalogued all of this and found a way to make every one of them speak the same language* — and *almost all of it is free and open.*