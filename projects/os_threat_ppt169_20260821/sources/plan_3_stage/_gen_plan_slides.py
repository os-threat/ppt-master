"""Science-editorial chrome for the three PLAN stage slides (empty figure band)."""
from __future__ import annotations

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent

INK = "#1A1A1A"
MUTED = "#5A5F66"
QUIET = "#8A8F98"
RED = "#C8102E"
PAPER = "#FFFFFF"


def esc(s: str) -> str:
    return escape(s, quote=True)


def chrome(kicker: str, title: str, standfirst: str, page: str, title_size: int = 17) -> str:
    return f"""  <rect width="1280" height="720" fill="{PAPER}"/>
  <text x="44" y="30" font-size="12" letter-spacing="3" fill="{RED}" font-weight="bold">{esc(kicker)}</text>
  <line x1="44" y1="38" x2="{44 + 12 * len(kicker)}" y2="38" stroke="{RED}" stroke-width="2"/>
  <text x="44" y="64" font-family="Georgia, 'Times New Roman', serif" font-size="{title_size}" fill="{INK}">{esc(title)}</text>
  <text x="44" y="88" font-family="Georgia, serif" font-size="13" font-style="italic" fill="{MUTED}">{esc(standfirst)}</text>
  <line x1="44" y1="100" x2="1236" y2="100" stroke="{QUIET}" stroke-width="0.6"/>
  <line x1="44" y1="656" x2="1236" y2="656" stroke="{QUIET}" stroke-width="0.6"/>
  <text x="44" y="678" font-size="9.5" fill="{QUIET}">Plan · Three Stages of Herd Defence</text>
  <text x="1236" y="710" text-anchor="end" font-size="9.5" letter-spacing="1" fill="{QUIET}">{esc(page)}</text>"""


def wrap_svg(body: str) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1280 720" font-family="Segoe UI, Arial, Helvetica, sans-serif">
{body}
</svg>
"""


def slide_seed() -> str:
    return wrap_svg(
        chrome(
            "SEED",
            "At launch, native apps and third-party tools become one open-source platform",
            "The existing 3-layer OS-Threat platform plus API-integrated third-party apps — the leading open-source cybersecurity launch stack.",
            "5",
        )
    )


def slide_stage1() -> str:
    return wrap_svg(
        chrome(
            "STAGE 1",
            "Encrypted ASD services and native SIEM/MSP bridges enter the platform",
            "TypeDB-native third-party apps, ASD backend services to business, and mini-apps that plug into the top 10 SIEMs and top 10 MSPs.",
            "6",
        )
    )


def slide_stage2() -> str:
    return wrap_svg(
        chrome(
            "STAGE 2",
            "Level-2 advisories plus device, patch, and vulnerability management",
            "ASD collects and disseminates unified intel, then CSAF advisories drive playbooks, incidents, and patches across the national stack.",
            "7",
        )
    )


def main() -> None:
    mapping = {
        "slide-01.svg": slide_seed(),
        "slide-02.svg": slide_stage1(),
        "slide-03.svg": slide_stage2(),
    }
    for name, svg in mapping.items():
        path = OUT / name
        path.write_text(svg, encoding="utf-8")
        print("wrote", path)


if __name__ == "__main__":
    main()
