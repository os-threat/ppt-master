"""First-pass science-editorial SVG authoring for slides 2, 3, 4a–c."""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parent

INK = "#1A1A1A"
MUTED = "#5A5F66"
QUIET = "#8A8F98"
RED = "#C8102E"
BLUE = "#2C6E9F"
AMBER = "#E8A33D"
PURPLE = "#7c3aed"
PALE_RED = "#E8B4B4"
PAPER = "#FFFFFF"


def chrome(kicker: str, title: str, standfirst: str, title_size: int = 22) -> str:
    return f"""  <rect width="1280" height="720" fill="{PAPER}"/>
  <text x="44" y="30" font-size="12" letter-spacing="3" fill="{RED}" font-weight="bold">{kicker}</text>
  <line x1="44" y1="38" x2="{44 + 12 * len(kicker)}" y2="38" stroke="{RED}" stroke-width="2"/>
  <text x="44" y="64" font-family="Georgia, 'Times New Roman', serif" font-size="{title_size}" fill="{INK}">{title}</text>
  <text x="44" y="88" font-family="Georgia, serif" font-size="14" font-style="italic" fill="{MUTED}">{standfirst}</text>
  <line x1="44" y1="100" x2="1236" y2="100" stroke="{QUIET}" stroke-width="0.6"/>
  <text x="1236" y="710" text-anchor="end" font-size="9.5" letter-spacing="1" fill="{QUIET}">STYLE: SCIENCE-EDITORIAL</text>"""


def footer_simple(source_letter: str, source_text: str) -> str:
    return f"""  <line x1="44" y1="656" x2="1236" y2="656" stroke="{QUIET}" stroke-width="0.6"/>
  <text x="44" y="678" font-size="9.5" font-weight="bold" fill="{MUTED}">Sources:</text>
  <circle cx="112" cy="674" r="7" fill="none" stroke="{MUTED}" stroke-width="1"/>
  <text x="112" y="678" text-anchor="middle" font-size="9" font-weight="bold" fill="{MUTED}">{source_letter}</text>
  <text x="126" y="678" font-size="9.5" fill="{QUIET}">{source_text}</text>"""


def source_circle(cx: int, cy: int, letter: str) -> str:
    return f"""  <circle cx="{cx}" cy="{cy}" r="7" fill="none" stroke="{MUTED}" stroke-width="1"/>
  <text x="{cx}" y="{cy + 4}" text-anchor="middle" font-size="9" font-weight="bold" fill="{MUTED}">{letter}</text>"""


def footer_ab(a_text: str, b_text: str) -> str:
    return f"""  <line x1="44" y1="656" x2="1236" y2="656" stroke="{QUIET}" stroke-width="0.6"/>
  <text x="44" y="674" font-size="9.5" font-weight="bold" fill="{MUTED}">Sources:</text>
  <circle cx="112" cy="670" r="7" fill="none" stroke="{MUTED}" stroke-width="1"/>
  <text x="112" y="674" text-anchor="middle" font-size="9" font-weight="bold" fill="{MUTED}">A</text>
  <text x="126" y="674" font-size="9.5" fill="{QUIET}">{a_text}</text>
  <circle cx="112" cy="690" r="7" fill="none" stroke="{MUTED}" stroke-width="1"/>
  <text x="112" y="694" text-anchor="middle" font-size="9" font-weight="bold" fill="{MUTED}">B</text>
  <text x="126" y="694" font-size="9.5" fill="{QUIET}">{b_text}</text>"""


def wrap_svg(body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720" font-family="Segoe UI, Arial, Helvetica, sans-serif">
{body}
</svg>
"""


def hbar(x: int, y: int, pct: int, max_w: int, fill: str, label: str, value: str) -> str:
    w = int(max_w * pct / 100)
    return f"""  <text x="{x}" y="{y}" font-size="11" fill="{INK}">{label}</text>
  <rect x="{x}" y="{y + 6}" width="{w}" height="14" fill="{fill}" stroke="{INK}" stroke-width="0.7"/>
  <text x="{x + w + 8}" y="{y + 17}" font-size="12" font-weight="bold" fill="{INK}">{value}</text>"""


def cost_bars() -> str:
    """Grouped horizontal bars filling the left-column bottom half (y 380–652)."""
    max_c = 202691
    max_w = 387  # 2/3 of left-column width (~580)
    bar_x = 118
    years = ["2022-23", "2023-24", "2024-25"]
    blues = ["#BFDBFE", "#6BA3D0", "#2C6E9F"]
    groups = [
        ("Small", [45965, 49615, 56571]),
        ("Medium", [97203, 62870, 97166]),
        ("Large", [71598, 63202, 202691]),
    ]
    parts = [
        f'  <text x="44" y="404" font-size="12" letter-spacing="1" font-weight="bold" fill="{INK}">COST PER REPORT BY BUSINESS SIZE</text>',
        f'  <text x="44" y="424" font-size="11" fill="{MUTED}">Average self-reported cost — overall $80,850 (+50%). Medium/large dipped mid-period; large then jumped ~3×.</text>',
    ]
    y = 440
    bar_h = 13
    inner_gap = 5
    group_gap = 12
    for gi, (name, vals) in enumerate(groups):
        parts.append(f'  <text x="110" y="{y + 28}" text-anchor="end" font-size="12" letter-spacing="0.6" fill="{INK}">{name}</text>')
        for i, v in enumerate(vals):
            w = max(4, int(v / max_c * max_w))
            by = y + i * (bar_h + inner_gap)
            parts.append(
                f'  <rect x="{bar_x}" y="{by}" width="{w}" height="{bar_h}" fill="{blues[i]}" stroke="{INK}" stroke-width="0.6"/>'
            )
            parts.append(
                f'  <text x="{bar_x + w + 6}" y="{by + 11}" font-size="10" fill="{INK}">${v:,}</text>'
            )
        y += 3 * (bar_h + inner_gap)
        if gi < len(groups) - 1:
            y += group_gap
    lx = 118
    ly = 628
    for i, year in enumerate(years):
        parts.append(f'  <rect x="{lx}" y="{ly}" width="10" height="10" fill="{blues[i]}" stroke="{INK}" stroke-width="0.5"/>')
        parts.append(f'  <text x="{lx + 14}" y="{ly + 9}" font-size="10" fill="{MUTED}">{year}</text>')
        lx += 110
    return "\n".join(parts)


def cve_year_bars() -> str:
    """Vertical CVE disclosure series for the right-column top half."""
    series = [
        (2015, 6494),
        (2016, 6449),
        (2017, 14642),
        (2018, 16510),
        (2019, 17305),
        (2020, 18322),
        (2021, 20149),
        (2022, 25071),
        (2023, 28817),
        (2024, 39962),
        (2025, 48185),
    ]
    max_v = 48185
    baseline = 368
    max_h = 210  # tallest bar nearly fills the top-right section
    bar_w = 28
    gap = 18
    x0 = 672
    reds = [
        "#F4C4CB",
        "#EEB3BB",
        "#E89AA5",
        "#E1818F",
        "#DA6879",
        "#D34F63",
        "#CC364D",
        "#C8102E",
        "#B40E29",
        "#A00C25",
        "#8C0A20",
    ]
    parts = [
        f'  <text x="672" y="122" font-size="12" letter-spacing="1" font-weight="bold" fill="{INK}">VULNERABILITIES DISCLOSED EACH YEAR</text>',
        source_circle(1248, 118, "B"),
        f'  <line x1="672" y1="{baseline}" x2="1218" y2="{baseline}" stroke="{INK}" stroke-width="0.8"/>',
    ]
    for i, (year, val) in enumerate(series):
        h = max(4, int(val / max_v * max_h))
        x = x0 + i * (bar_w + gap)
        y = baseline - h
        parts.append(
            f'  <rect x="{x}" y="{y}" width="{bar_w}" height="{h}" fill="{reds[i]}" stroke="{INK}" stroke-width="0.6"/>'
        )
        # label at the end (top) of each bar; rotate to avoid collisions
        parts.append(
            f'  <text x="{x + bar_w / 2}" y="{y - 6}" text-anchor="start" font-size="8" fill="{INK}" transform="rotate(-65 {x + bar_w / 2} {y - 6})">{val:,}</text>'
        )
        parts.append(
            f'  <text x="{x + bar_w / 2}" y="{baseline + 14}" text-anchor="middle" font-size="9" fill="{MUTED}">{year}</text>'
        )
    return "\n".join(parts)


def slide_02() -> str:
    body = []
    body.append(
        chrome(
            "PROBLEM",
            "Last year cybercrime reports rose 16% and cost per report rose 50%",
            "Cybercrime reports, the business losses caused by each crime, and the number of vulnerabilities discovered all moved the wrong way in 2024–25.",
            21,
        )
    )
    body.append(f'  <line x1="636" y1="108" x2="636" y2="652" stroke="{QUIET}" stroke-width="0.6"/>')
    body.append(f'  <line x1="44" y1="380" x2="624" y2="380" stroke="{QUIET}" stroke-width="0.6"/>')
    body.append(f'  <line x1="648" y1="400" x2="1236" y2="400" stroke="{QUIET}" stroke-width="0.6"/>')

    # left top half (108–380): even vertical rhythm
    body.append(f'  <text x="44" y="140" font-size="12" letter-spacing="1" font-weight="bold" fill="{INK}">THE NUMBER OF HACKS AND VULNERABILITIES ARE INCREASING,</text>')
    body.append(f'  <text x="44" y="158" font-size="12" letter-spacing="1" font-weight="bold" fill="{INK}">AS IS THE COST OF EACH CYBERCRIME</text>')
    body.append(source_circle(52, 500, "A"))

    body.append(f'  <rect x="44" y="188" width="280" height="140" fill="none" stroke="{QUIET}" stroke-width="0.7"/>')
    body.append(f'  <text x="56" y="218" font-size="10" letter-spacing="1.5" fill="{MUTED}">AUSTRALIAN CYBER SECURITY HOTLINE</text>')
    body.append(f'  <text x="56" y="264" font-family="Georgia, serif" font-size="32" fill="{INK}">+16% YoY</text>')
    body.append(f'  <text x="56" y="300" font-size="14" fill="{RED}" font-weight="bold">42,500 calls answered 2024/25</text>')

    body.append(f'  <rect x="336" y="188" width="280" height="140" fill="none" stroke="{QUIET}" stroke-width="0.7"/>')
    body.append(f'  <text x="348" y="218" font-size="10" letter-spacing="1.5" fill="{MUTED}">AVG. COST PER CYBERCRIME REPORT</text>')
    body.append(f'  <text x="348" y="264" font-family="Georgia, serif" font-size="32" fill="{INK}">+50% YoY</text>')
    body.append(f'  <text x="348" y="300" font-size="14" fill="{RED}" font-weight="bold">$80,850 average 2024/25</text>')

    body.append(cost_bars())
    body.append(cve_year_bars())

    # right bottom: 50% wider wrap, centred in the right column (656–1236)
    wrap_chars = 82
    text_x = 682
    bullet_x = 664
    title_x = 664
    body.append(f'  <text x="{title_x}" y="422" font-size="13" letter-spacing="1.2" font-weight="bold" fill="{INK}">Five Line Summary of the Problem</text>')
    lines = [
        "Despite the best efforts of government agencies, the number of cybercrime reports and the cost of each cybercrime are still increasing.",
        "This occurs against a background of significantly increased reported vulnerabilities, and an increasing attack surface.",
        "Nothing is learned from these incidents, and the company just next door is just as likely to be hacked in the exact same way.",
        "With the expected surge in AI-driven attacks, it has never been more difficult for a business to stand alone against the threat.",
        "What can ASD, or any government authority, do to harden its businesses against this escalating threat?",
    ]
    y = 448
    for line in lines:
        body.append(f'  <rect x="{bullet_x}" y="{y - 8}" width="7" height="7" fill="{RED}"/>')
        words = line.split()
        row = ""
        rows = []
        for w in words:
            trial = (row + " " + w).strip()
            if len(trial) > wrap_chars:
                rows.append(row)
                row = w
            else:
                row = trial
        if row:
            rows.append(row)
        for j, r in enumerate(rows):
            body.append(f'  <text x="{text_x}" y="{y + j * 16}" font-size="12.5" fill="{INK}">{r}</text>')
        y += 16 * len(rows) + 10

    body.append(
        footer_ab(
            "https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/annual-cyber-threat-report-2024-2025",
            "https://jerrygamblin.com/2026/01/01/2025-cve-data-review/?_sp=c143f8da-770d-4c5b-9f2e-015fd5540904.1788243130875",
        )
    )
    return wrap_svg("\n".join(body))


def icon_glyph(kind: str, cx: float, cy: float) -> str:
    """Small white icon centred on (cx, cy); fits inside a ~r30 circle."""
    inner = []
    if kind == "hub":
        inner.append('<circle r="2.6" fill="#FFFFFF" stroke="none"/>')
        for dx, dy in [(1, 1), (1, -1), (-1, 1), (-1, -1)]:
            inner.append(f'<line x1="{dx * 3}" y1="{dy * 3}" x2="{dx * 8}" y2="{dy * 8}"/>')
            inner.append(f'<circle cx="{dx * 10}" cy="{dy * 10}" r="2.2" fill="#FFFFFF" stroke="none"/>')
    elif kind == "funnel":
        inner.append('<path d="M-10,-9 H10 L3,0 V8 L-3,10 V0 Z" fill="#FFFFFF" stroke="none"/>')
    elif kind == "venn":
        inner.append('<circle cx="-3.5" r="6.5"/>')
        inner.append('<circle cx="3.5" r="6.5"/>')
    elif kind == "gear":
        inner.append('<circle r="6"/>')
        for k in range(8):
            a = math.radians(k * 45)
            inner.append(
                f'<line x1="{6.5 * math.cos(a):.2f}" y1="{6.5 * math.sin(a):.2f}" x2="{10 * math.cos(a):.2f}" y2="{10 * math.sin(a):.2f}"/>'
            )
        inner.append('<circle r="1.8" fill="#FFFFFF" stroke="none"/>')
    elif kind == "dollar":
        inner.append('<text y="7" text-anchor="middle" font-size="20" font-weight="bold" fill="#FFFFFF" stroke="none" font-family="Segoe UI, Arial, sans-serif">$</text>')
    elif kind == "puzzle":
        inner.append('<rect x="-7" y="-3" width="14" height="10" fill="#FFFFFF" stroke="none"/>')
        inner.append('<circle cy="-5.5" r="3.5" fill="#FFFFFF" stroke="none"/>')
    elif kind == "pointer":
        inner.append('<path d="M-5,-10 L7,1 L1,2 L4,9 L1,10.5 L-2,4 L-5,7 Z" fill="#FFFFFF" stroke="none"/>')
    elif kind == "star":
        inner.append('<polygon points="0,-11 3.2,-3.4 11,-3.4 4.9,1.3 7.6,9 0,4.2 -7.6,9 -4.9,1.3 -11,-3.4 -3.2,-3.4" fill="#FFFFFF" stroke="none"/>')
    elif kind == "sliders":
        inner.append('<line x1="-9" y1="-4" x2="9" y2="-4"/>')
        inner.append('<circle cx="3" cy="-4" r="3" fill="#FFFFFF" stroke="none"/>')
        inner.append('<line x1="-9" y1="4" x2="9" y2="4"/>')
        inner.append('<circle cx="-3" cy="4" r="3" fill="#FFFFFF" stroke="none"/>')
    elif kind == "zigzag":
        inner.append('<polyline points="-9,6 -4.5,-6 0,6 4.5,-6 9,6" stroke-width="2.2"/>')
    elif kind == "megaphone":
        inner.append('<path d="M-9,-3 L4,-9 L4,9 L-9,3 Z" fill="#FFFFFF" stroke="none"/>')
        inner.append('<line x1="6.5" y1="-4" x2="6.5" y2="4"/>')
    elif kind == "padlock_open":
        inner.append('<rect x="-6.5" y="-1" width="13" height="10" rx="1.5" fill="#FFFFFF" stroke="none"/>')
        inner.append('<path d="M-3.5,-1 V-5.5 A4.5,4.5 0 0 1 5.5,-5.5" fill="none"/>')
    elif kind == "plug":
        inner.append('<line x1="-3" y1="-10" x2="-3" y2="-4"/>')
        inner.append('<line x1="3" y1="-10" x2="3" y2="-4"/>')
        inner.append('<rect x="-6" y="-4" width="12" height="7" rx="1.5" fill="#FFFFFF" stroke="none"/>')
        inner.append('<line x1="0" y1="3" x2="0" y2="10"/>')
    elif kind == "chain":
        inner.append('<rect x="-11" y="-4" width="10" height="8" rx="4"/>')
        inner.append('<rect x="1" y="-4" width="10" height="8" rx="4"/>')
        inner.append('<line x1="-2" y1="0" x2="2" y2="0"/>')
    return (
        f'  <g transform="translate({cx},{cy})" stroke="#FFFFFF" fill="none" stroke-width="2" '
        f'stroke-linecap="round" stroke-linejoin="round">{"".join(inner)}</g>'
    )


def vbar_icon_column(cx: float, baseline: float, pct: int, scale: float, color: str, icon: str, desc_lines: list[str]) -> str:
    """Vertical bar with an icon circle (double bar width) on top; % above, description below."""
    bar_w = 30
    r = 30  # circle diameter = 2 × bar width
    h = pct * scale
    top = baseline - h
    parts = [
        f'  <rect x="{cx - bar_w / 2}" y="{top:.0f}" width="{bar_w}" height="{h:.0f}" fill="{color}"/>',
        f'  <circle cx="{cx}" cy="{top:.0f}" r="{r}" fill="{color}"/>',
        icon_glyph(icon, cx, top),
        f'  <text x="{cx}" y="{top - r - 10:.0f}" text-anchor="middle" font-size="16" font-weight="bold" fill="{INK}">{pct}%</text>',
    ]
    for j, line in enumerate(desc_lines):
        parts.append(f'  <text x="{cx}" y="{baseline + 22 + j * 18:.0f}" text-anchor="middle" font-size="15" fill="{INK}">{line}</text>')
    return "\n".join(parts)


def slide_03() -> str:
    body = []
    body.append(
        chrome(
            "IMPLICATION",
            "More than two-thirds of cybersecurity professionals want standards, integration, and platforms",
            "Businesses purchase primarily for integration. Cybersecurity professionals say complexity, hype, and weak standards are holding the stack back.",
            18,
        )
    )
    body.append(f'  <line x1="636" y1="108" x2="636" y2="652" stroke="{QUIET}" stroke-width="0.6"/>')

    # LEFT TOP — how businesses integrate (cool blue: method / structure)
    blues = ["#8FB8D4", "#5B96BB", "#3A7399", "#1E5474"]
    body.append(f'  <text x="44" y="132" font-size="13.5" letter-spacing="1.2" font-weight="bold" fill="{INK}">HOW BUSINESSES SEEK TO INTEGRATE THE STACK</text>')
    top_data = [
        (46, "hub", ["Integrate through", "the SIEM platform"]),
        (46, "funnel", ["Considering", "consolidating", "vendors"]),
        (53, "venn", ["Buy for", "integration with", "other systems"]),
        (53, "gear", ["Buy platforms to", "integrate", "security tech"]),
    ]
    centers = [120, 252, 384, 516]
    for i, (pct, icon, desc) in enumerate(top_data):
        body.append(vbar_icon_column(centers[i], 302, pct, 2.0, blues[i], icon, desc))

    # LEFT BOTTOM — purchase considerations (ochre: commercial / why I buy)
    ambers = ["#E2C17A", "#D0A24A", "#B8842E", "#9A6618", "#7A4C0C"]
    body.append(f'  <text x="44" y="404" font-size="13.5" letter-spacing="1.2" font-weight="bold" fill="{INK}">PURCHASE CONSIDERATIONS (RANKED)</text>')
    body.append(f'  <text x="44" y="422" font-size="12" fill="{MUTED}">Cost still #1; product integration is #2 — the tension behind the NEED.</text>')
    rank_data = [
        (46, "dollar", ["Cost"]),
        (37, "puzzle", ["Product", "integration"]),
        (32, "pointer", ["Ease of use"]),
        (30, "star", ["3rd-party", "ratings"]),
        (27, "sliders", ["Ability to", "customize"]),
    ]
    centers5 = [100, 205, 310, 415, 520]
    for i, (pct, icon, desc) in enumerate(rank_data):
        body.append(vbar_icon_column(centers5[i], 608, pct, 2.35, ambers[i], icon, desc))
    body.append(source_circle(52, 470, "A"))

    # RIGHT — professional consensus (teal: constructive / supports the NEED)
    teals = ["#7DB8AE", "#4F9A8F", "#2F7D73", "#1A6159", "#0D4842"]
    body.append(f'  <text x="656" y="128" font-size="13.5" letter-spacing="1.2" font-weight="bold" fill="{INK}">PROFESSIONALS ON STANDARDS, INTEGRATION, PLATFORMS</text>')
    body.append(source_circle(1248, 124, "A"))
    opinions = [
        (66, "zigzag", "Many security products are too complex to use to their full potential"),
        (73, "megaphone", "Vendors engage in hype over substance"),
        (77, "padlock_open", "Want more support for open standards"),
        (83, "plug", "Future interoperability depends upon established standards"),
        (84, "chain", "A product\u2019s integration capabilities are important"),
    ]
    x0 = 672
    scale = 5.0
    bar_h = 22
    r = 22  # circle diameter = 2 × bar height
    row_ys = [185, 278, 371, 464, 557]
    for i, (pct, icon, desc) in enumerate(opinions):
        yc = row_ys[i]
        w = pct * scale
        tip = x0 + w
        body.append(f'  <rect x="{x0}" y="{yc - bar_h / 2}" width="{w:.0f}" height="{bar_h}" fill="{teals[i]}"/>')
        body.append(f'  <circle cx="{tip:.0f}" cy="{yc}" r="{r}" fill="{teals[i]}"/>')
        body.append(icon_glyph(icon, tip, yc))
        body.append(f'  <text x="{tip + r + 10:.0f}" y="{yc + 6}" font-size="16" font-weight="bold" fill="{INK}">{pct}%</text>')
        body.append(f'  <text x="{x0}" y="{yc + r + 24}" font-size="15" fill="{INK}">{desc}</text>')

    body.append(
        footer_simple(
            "A",
            "ESG/ISSA Research Report — Security Process and Technology Trends (Jul 2022)",
        )
    )
    return wrap_svg("\n".join(body))


SIEMS = [
    "Microsoft Sentinel",
    "Splunk ES",
    "IBM QRadar",
    "Cortex XSIAM",
    "CrowdStrike SIEM",
    "Rapid7 InsightIDR",
    "SentinelOne SIEM",
    "Elastic Security",
    "Google SecOps",
    "NetWitness",
]
MSPS = [
    "Gridware",
    "CyberCX",
    "Macquarie Cloud",
    "Thales ANZ",
    "Interactive",
    "Red Piranha",
    "InfoTrust",
    "AUCyber",
    "Rapid7",
    "Arctic Wolf",
]
STANDARDS = [
    ("STIX/TAXII", "Threat intel"),
    ("CACAO", "Playbooks"),
    ("OpenC2", "Response"),
    ("CSAF", "Vuln"),
    ("VEX", "Vuln"),
    ("OCA Kestrel", "Detection"),
    ("OCA IoB", "Detection"),
    ("CVE/CPE", "Vuln"),
    ("ATT&amp;CK", "Detection"),
    ("CycloneDX", "BOM"),
    ("SPDX 3.0", "BOM"),
]
PAYLOADS = ["Sightings", "Incident reports", "Resources", "Intelligence", "Playbooks"]


def payload_strip(y: int = 112) -> str:
    parts = [f'  <text x="44" y="{y}" font-size="10" letter-spacing="1.2" fill="{MUTED}">PAYLOAD ACROSS BRIDGES:</text>']
    x = 220
    for p in PAYLOADS:
        parts.append(f'  <rect x="{x}" y="{y - 12}" width="{8 * len(p) + 16}" height="18" rx="3" fill="none" stroke="{BLUE}" stroke-width="0.8"/>')
        parts.append(f'  <text x="{x + 8}" y="{y + 1}" font-size="10" fill="{INK}">{p}</text>')
        x += 8 * len(p) + 24
    return "\n".join(parts)


def standards_chips(x0: int, y0: int, title: str = "COMPOSITE OPEN STANDARDS LAYER — ILLUSTRATIVE SUBSET") -> str:
    parts = [f'  <text x="{x0}" y="{y0}" font-size="10" letter-spacing="1" font-weight="bold" fill="{INK}">{title}</text>']
    x, y = x0, y0 + 14
    for i, (name, group) in enumerate(STANDARDS):
        w = max(70, 7 * len(name) + 16)
        if x + w > x0 + 900:
            x = x0
            y += 22
        parts.append(f'  <rect x="{x}" y="{y}" width="{w}" height="16" rx="2" fill="#FFF8E8" stroke="{AMBER}" stroke-width="0.9"/>')
        parts.append(f'  <text x="{x + 6}" y="{y + 12}" font-size="9" fill="{INK}">{name}</text>')
        x += w + 6
    parts.append(f'  <text x="{x + 4}" y="{y + 12}" font-size="9" fill="{MUTED}">+ others</text>')
    return "\n".join(parts)


def chip_grid(names: list[str], x0: int, y0: int, cols: int, w: int, h: int, gap: int, fill: str, stroke: str, extra: str | None = None) -> str:
    parts = []
    for i, name in enumerate(names):
        c = i % cols
        r = i // cols
        x = x0 + c * (w + gap)
        y = y0 + r * (h + gap)
        parts.append(f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="{stroke}" stroke-width="0.8"/>')
        parts.append(f'  <text x="{x + w / 2}" y="{y + h / 2 + 4}" text-anchor="middle" font-size="9.5" fill="{INK}">{name}</text>')
    if extra:
        i = len(names)
        c = i % cols
        r = i // cols
        x = x0 + c * (w + gap)
        y = y0 + r * (h + gap)
        parts.append(f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{PAPER}" stroke="{QUIET}" stroke-width="0.8" stroke-dasharray="3 2"/>')
        parts.append(f'  <text x="{x + w / 2}" y="{y + h / 2 + 4}" text-anchor="middle" font-size="9.5" fill="{MUTED}">{extra}</text>')
    return "\n".join(parts)


def slide_04a() -> str:
    body = []
    body.append(
        chrome(
            "NEED",
            "We need open, standards-based bridges between government and every business silo",
            "Authenticated, encrypted links — built on open source and OASIS cybersecurity standards — to share sightings, incidents, resources, intelligence, and playbooks at speed.",
            18,
        )
    )
    body.append(payload_strip(118))
    body.append(f'  <text x="640" y="148" text-anchor="middle" font-size="11" letter-spacing="1.5" fill="{MUTED}">VARIANT A · HUB-AND-SPOKE</text>')

    # hub
    body.append(f'  <ellipse cx="640" cy="320" rx="110" ry="58" fill="#ede9fe" stroke="{PURPLE}" stroke-width="1.6"/>')
    body.append(f'  <text x="640" y="308" text-anchor="middle" font-size="13" font-weight="bold" fill="{INK}">ASD / GOVERNMENT</text>')
    body.append(f'  <text x="640" y="328" text-anchor="middle" font-size="11" fill="{PURPLE}">OS-Threat (proposed)</text>')
    body.append(f'  <text x="640" y="346" text-anchor="middle" font-size="10" fill="{MUTED}">open-source bridge layer</text>')

    # spokes as lines to clusters
    body.append(f'  <g fill="none" stroke="{BLUE}" stroke-width="1.2">')
    body.append('    <path d="M540,300 C420,260 360,240 280,220"/>')
    body.append('    <path d="M540,340 C420,360 360,380 280,400"/>')
    body.append('    <path d="M740,300 C860,260 920,240 1000,220"/>')
    body.append('    <path d="M740,340 C860,360 920,380 1000,400"/>')
    body.append("  </g>")
    # lock marks on spokes
    for x, y in [(400, 250), (400, 370), (880, 250), (880, 370)]:
        body.append(f'  <circle cx="{x}" cy="{y}" r="10" fill="{PAPER}" stroke="{AMBER}" stroke-width="1.2"/>')
        body.append(f'  <text x="{x}" y="{y + 3}" text-anchor="middle" font-size="7" font-weight="bold" fill="{AMBER}">A/E</text>')
    body.append(f'  <text x="640" y="400" text-anchor="middle" font-size="9" fill="{MUTED}">A/E = authenticated + encrypted bridge</text>')

    body.append(f'  <text x="44" y="175" font-size="11" letter-spacing="1" font-weight="bold" fill="{INK}">TOP SIEM DATA MODELS</text>')
    body.append(chip_grid(SIEMS, 44, 185, 2, 130, 28, 6, "#E8F1F8", BLUE, "+ others"))

    body.append(f'  <text x="980" y="175" font-size="11" letter-spacing="1" font-weight="bold" fill="{INK}">TOP MSP PLATFORMS</text>')
    body.append(chip_grid(MSPS, 980, 185, 2, 120, 28, 6, "#F3F4F6", MUTED))

    body.append(standards_chips(160, 500))
    body.append(f'  <text x="44" y="580" font-size="11" fill="{MUTED}">Authenticated, encrypted bridges into native SIEM/MSP formats — vendor-independent; integrate, do not replace.</text>')
    body.append(f'  <text x="44" y="600" font-size="10" fill="{QUIET}">Vendor/MSP names are illustrative market concentration, not endorsement. SIEM list is open-ended (+ others).</text>')
    body.append(f'  <text x="44" y="630" font-size="10" fill="{QUIET}">Conceptual NEED visualisation — not measured data. Continuity with Slide 1 CTIS / Azure-Sentinel reality.</text>')
    return wrap_svg("\n".join(body))


def slide_04b() -> str:
    body = []
    body.append(
        chrome(
            "NEED",
            "We need open, standards-based bridges between government and every business silo",
            "Authenticated, encrypted links — built on open source and OASIS cybersecurity standards — to share sightings, incidents, resources, intelligence, and playbooks at speed.",
            18,
        )
    )
    body.append(payload_strip(118))
    body.append(f'  <line x1="636" y1="140" x2="636" y2="640" stroke="{QUIET}" stroke-width="0.6"/>')
    body.append(f'  <text x="340" y="155" text-anchor="middle" font-size="12" letter-spacing="1.5" fill="{RED}">BEFORE · TODAY’S BROKEN REACH</text>')
    body.append(f'  <text x="960" y="155" text-anchor="middle" font-size="12" letter-spacing="1.5" fill="{BLUE}">AFTER · BRIDGES AT SCALE</text>')

    # BEFORE panel
    body.append(f'  <ellipse cx="200" cy="260" rx="70" ry="36" fill="#dbeafe" stroke="{BLUE}" stroke-width="1.2"/>')
    body.append(f'  <text x="200" y="256" text-anchor="middle" font-size="12" font-weight="bold" fill="{INK}">ASD</text>')
    body.append(f'  <text x="200" y="274" text-anchor="middle" font-size="10" fill="{MUTED}">gov cloud</text>')
    # tiny purple CTIS touch
    body.append(f'  <rect x="320" y="240" width="70" height="22" rx="3" fill="#ede9fe" stroke="{PURPLE}" stroke-width="1"/>')
    body.append(f'  <text x="355" y="255" text-anchor="middle" font-size="9" fill="{PURPLE}">~450 CTIS</text>')
    body.append(f'  <path d="M270,260 L318,252" fill="none" stroke="{PURPLE}" stroke-width="1" stroke-dasharray="3 2"/>')
    # many silo boxes disconnected
    body.append(chip_grid(SIEMS[:6], 80, 320, 3, 140, 26, 8, PALE_RED, "#B91C1C"))
    body.append(chip_grid(MSPS[:6], 80, 430, 3, 140, 26, 8, "#F3F4F6", QUIET))
    body.append(f'  <text x="80" y="520" font-size="11" fill="{RED}">Most businesses remain stand-alone silos.</text>')
    body.append(f'  <text x="80" y="540" font-size="11" fill="{MUTED}">No common machine-readable bridge.</text>')

    # AFTER panel
    body.append(f'  <ellipse cx="900" cy="250" rx="80" ry="40" fill="#ede9fe" stroke="{PURPLE}" stroke-width="1.5"/>')
    body.append(f'  <text x="900" y="244" text-anchor="middle" font-size="12" font-weight="bold" fill="{INK}">ASD</text>')
    body.append(f'  <text x="900" y="262" text-anchor="middle" font-size="10" fill="{PURPLE}">OS-Threat (proposed)</text>')
    # bridges
    body.append(f'  <g fill="none" stroke="{BLUE}" stroke-width="1.1">')
    for x in range(700, 1180, 90):
        body.append(f'    <path d="M900,290 C900,320 {x},330 {x},360"/>')
    body.append("  </g>")
    body.append(chip_grid(SIEMS, 680, 370, 5, 100, 24, 6, "#E8F1F8", BLUE, "+…"))
    body.append(chip_grid(MSPS, 680, 460, 5, 100, 24, 6, "#EEF7EE", "#65a30d"))
    body.append(f'  <text x="680" y="560" font-size="11" fill="{BLUE}">Authenticated bridges into native SIEM + MSP models.</text>')
    body.append(f'  <text x="680" y="580" font-size="11" fill="{MUTED}">Share sightings, incidents, resources, intel, playbooks at speed.</text>')

    body.append(f'  <text x="44" y="620" font-size="10" fill="{QUIET}">VARIANT B · Before/after twin panel. Conceptual NEED visualisation — not measured data.</text>')
    body.append(f'  <text x="44" y="640" font-size="10" fill="{QUIET}">Composite open standards + open source as the bridge fabric (see Variant C for mechanism).</text>')
    return wrap_svg("\n".join(body))


def slide_04c() -> str:
    body = []
    body.append(
        chrome(
            "NEED",
            "We need open, standards-based bridges between government and every business silo",
            "Authenticated, encrypted links — built on open source and OASIS cybersecurity standards — to share sightings, incidents, resources, intelligence, and playbooks at speed.",
            18,
        )
    )
    body.append(payload_strip(118))
    body.append(f'  <text x="640" y="148" text-anchor="middle" font-size="11" letter-spacing="1.5" fill="{MUTED}">VARIANT C · STANDARDS / PROTOCOL STACK</text>')

    # three layers
    # Layer 1
    body.append(f'  <rect x="80" y="160" width="1120" height="70" rx="6" fill="#dbeafe" stroke="{BLUE}" stroke-width="1.3"/>')
    body.append(f'  <text x="100" y="188" font-size="13" letter-spacing="1" font-weight="bold" fill="{INK}">LAYER 1 · GOVERNMENT AUTHORITY (ASD)</text>')
    body.append(f'  <text x="100" y="210" font-size="12" fill="{MUTED}">Policy, advisories, CTIS, national response — currently reaches only a tiny fraction of businesses</text>')

    body.append(f'  <defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,1 L9,5 L0,9" fill="none" stroke="{INK}" stroke-width="1.1"/></marker></defs>')
    body.append(f'  <path d="M640,230 L640,250" fill="none" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr)"/>')

    # Layer 2
    body.append(f'  <rect x="80" y="250" width="1120" height="110" rx="6" fill="#FFF8E8" stroke="{AMBER}" stroke-width="1.3"/>')
    body.append(f'  <text x="100" y="278" font-size="13" letter-spacing="1" font-weight="bold" fill="{INK}">LAYER 2 · OS-THREAT (PROPOSED) · OPEN-SOURCE + COMPOSITE STANDARDS</text>')
    body.append(f'  <text x="100" y="300" font-size="12" fill="{MUTED}">Authenticated / encrypted translation: many standards woven as one bridge fabric</text>')
    x = 100
    y = 318
    for name, _group in STANDARDS:
        w = max(68, 6 * len(name) + 14)
        if x + w > 1160:
            break
        body.append(f'  <rect x="{x}" y="{y}" width="{w}" height="16" rx="2" fill="{PAPER}" stroke="{AMBER}" stroke-width="0.9"/>')
        body.append(f'  <text x="{x + 5}" y="{y + 12}" font-size="9" fill="{INK}">{name}</text>')
        x += w + 5
    body.append(f'  <text x="{x + 2}" y="{y + 12}" font-size="9" fill="{MUTED}">+ others</text>')

    body.append(f'  <path d="M640,360 L640,385" fill="none" stroke="{INK}" stroke-width="1.2" marker-end="url(#arr)"/>')

    # Layer 3 (taller for two chip rows)
    body.append(f'  <rect x="80" y="385" width="1120" height="200" rx="6" fill="#F3F4F6" stroke="{MUTED}" stroke-width="1.3"/>')
    body.append(f'  <text x="100" y="412" font-size="13" letter-spacing="1" font-weight="bold" fill="{INK}">LAYER 3 · NATIVE BUSINESS DATA SILOS</text>')
    body.append(f'  <text x="100" y="432" font-size="12" fill="{MUTED}">Top SIEM data models + top MSP platforms — integrate with vendors, do not replace them</text>')
    body.append(f'  <text x="100" y="458" font-size="10" letter-spacing="1" font-weight="bold" fill="{INK}">SIEM MODELS</text>')
    body.append(chip_grid(SIEMS + ["+ others"], 100, 468, 6, 165, 24, 8, "#E8F1F8", BLUE))
    body.append(f'  <text x="100" y="540" font-size="10" letter-spacing="1" font-weight="bold" fill="{INK}">MSP PLATFORMS</text>')
    body.append(chip_grid(MSPS, 100, 550, 5, 200, 24, 8, "#EEF7EE", "#65a30d"))

    body.append(f'  <text x="44" y="620" font-size="10" fill="{QUIET}">VARIANT C · Mechanism view. Groups: Threat intel · Playbooks/response · Vulnerability/BOM · Detection.</text>')
    body.append(f'  <text x="44" y="640" font-size="10" fill="{QUIET}">Caption: Composite open standards layer — illustrative subset. Vendor names illustrative, not endorsement.</text>')
    return wrap_svg("\n".join(body))


def main() -> None:
    mapping = {
        "slide-02.svg": slide_02(),
        "slide-03.svg": slide_03(),
        "slide-04a.svg": slide_04a(),
        "slide-04b.svg": slide_04b(),
        "slide-04c.svg": slide_04c(),
    }
    for name, svg in mapping.items():
        path = OUT / name
        path.write_text(svg, encoding="utf-8")
        print("wrote", path)


if __name__ == "__main__":
    main()
