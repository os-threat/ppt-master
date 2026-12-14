---
deck_id: os-threat-use-case-briefing
kind: deck
category: scenario
summary: Recurring OS Threat briefing of who installs the tool and who uses it regularly.
keywords: [use-cases, adoption, scoring, briefing, editorial]
primary_color: "#1C1C1C"
canvas_format: ppt169
canvas_width: 1280
canvas_height: 720
canvas_viewbox: "0 0 1280 720"
replication_mode: standard
native_structure_mode: structured
page_count: 7
placeholders:
  01_cover: ["{{TITLE}}", "{{SUBTITLE}}", "{{AUTHOR}}", "{{DATE}}"]
  02_toc: ["{{TOC_ITEM_1_TITLE}}", "{{TOC_ITEM_2_TITLE}}", "{{TOC_ITEM_3_TITLE}}", "{{TOC_ITEM_4_TITLE}}"]
  03_chapter: ["{{CHAPTER_NUM}}", "{{CHAPTER_TITLE}}"]
  04a_content_use_case: ["{{PAGE_TITLE}}", "{{INSTALL_SCORE}}", "{{USE_SCORE}}", "{{WHO}}", "{{REGULAR_USE}}", "{{ALTERNATIVE}}", "{{PROBLEM}}", "{{PATH}}", "{{PAGE_NUM}}"]
  04b_content_summary: ["{{PAGE_TITLE}}", "{{INSTALL_SHARE}}", "{{USE_SHARE}}", "{{COMPARISON}}", "{{PAGE_NUM}}"]
  04c_content_overview: ["{{PAGE_TITLE}}", "{{SCOPE}}", "{{CATEGORY_COUNT}}", "{{PRO_COUNT}}", "{{EDU_COUNT}}", "{{ENT_COUNT}}", "{{INSTALL_AXIS}}", "{{USE_AXIS}}", "{{PAGE_NUM}}"]
  04d_content_intro: ["{{PAGE_TITLE}}", "{{STANDFIRST}}", "{{ITEM_1_ID}}", "{{ITEM_1_NAME}}", "{{ITEM_1_WHO}}", "{{ITEM_1_USE}}", "{{ITEM_1_STAY}}", "{{PAGE_NUM}}"]
---

# OS Threat use-case briefing — Design Specification

## I. Template Overview

| Application context | Definition |
|---|---|
| Recurring presentation family | A briefing that reads one OS Threat use-case report per page, then compares install and regular-use scores by category and across the scored set. |
| Intended audiences and outcomes | People deciding where OS Threat is taken up first. They can name the categories, the two scores, and who leads each axis. |
| Delivery and reading assumptions | Presented live while the pages are still being refined, then left as a readable deck. |
| Representative narrative/page roles | Cover, contents, section opener, scope overview, one use-case page, one summary page with two charts. |

Light paper, black text, one red accent. Serif headlines, sans-serif figures and body. Wide margins. The chart is the evidence on the summary page.

## II. Color Scheme

| Role | Hex | Use |
|---|---|---|
| Primary | `#1C1C1C` | Ink for headlines, body, and the install series |
| Accent | `#B23A2E` | Top rule and the regular-use series |
| Background | `#F4F0E6` | Page paper |
| Panel | `#EFEAE0` | Score, count, and axis panels |
| Rule | `#D9D2C5` | Footer rule and panel stroke |
| Muted | `#5C5852` | Labels, page numbers, chart category names |

## III. Typography

| Role | Stack |
|---|---|
| Display and page titles | Georgia, Times New Roman, serif |
| Body, labels, charts, and the footer mark | Calibri, Arial, sans-serif |

Body baseline on content pages is 16px. Score and count figures are 28px.

## IV. Signature Design Elements

- One master, Editorial Paper. Paper field, a 6px red rule on the top edge, a hairline above the footer, and the fixed mark OS THREAT at the lower left.
- Content pages keep a 64px side margin. Section openers use a large serif numeral and one title line.
- The use-case page places Will install and Will use in two panels, then five labeled rows: Who, Regular use, Already in use, Problem, OS Threat path. Row labels are layout text. The values are the slots.
- The summary page places the equal-weight shares above two horizontal bar charts, install then regular use. Each chart is one series. Category names sit on the left of the bars.
- The overview page places four counts in a row, then two axis panels.
- The introduction page titles the category, states the shared facts, then lists every persona in that intro as one row: who, regular use, and what they already use.
- Score figures, share figures, and count figures are centered in their panels. Other text starts at the upper left of its frame and aligns left.

## V. Page Roster

| File | Layout key | Picker name | What the page holds |
|---|---|---|---|
| `01_cover.svg` | `cover` | Cover | Serif title, subtitle, author, and date on the paper field. |
| `02_toc.svg` | `toc` | Contents | Four numbered contents lines. |
| `03_chapter.svg` | `chapter` | Section | Large section numeral and section title. |
| `04a_content_use_case.svg` | `use_case` | Use case | Persona title, two score panels, and the five extraction rows. |
| `04b_content_summary.svg` | `summary_comparison` | Summary | Two share figures, two single-series bar charts, and a comparison line. The drawn sample is the thirteen professional personas. |
| `04c_content_overview.svg` | `scope_overview` | Scope overview | Scope line, four counts, and the two score-axis panels. |
| `04d_content_intro.svg` | `category_intro` | Category introduction | Category title, shared standfirst, and one row per persona: who, regular use, and what they already use. |

## VII. Placeholder Overrides

The `placeholders` map is the vocabulary for these pages. Use-case rows, score figures, counts, and the two axes use names that match the extraction fields. Contents lines use the indexed contents form.
