# Slide 1 - Refinement

Youve made a really good start, and i want to improve on some of your ideas, and refine the layout to tell the story better, and then you can re-produce the svg and png. 

## Rule -> There are 8 sections on this slide, numbered 1 to 8

In order to achieve a consistent definition of the context for my chnages we break the layout into 6 numbered sections, with a title as 1 and footer as 8. Then we can refer to the sections by number, if we assume that the rest of the page is split in half vertically, with the left top 2/3rds containing the government and business bar charts, and then the right top 2/3rds containing the government only services at the top, and then the bottom 2/3rds containing the common services for both business and government. Finally, the right bottom 1/3rd contains the Exploded View, and the left bottom 1/3rd contains the the situtation in five lines.

In short, the 8 sections are:
1. Title - Top, full width
2. Government Bar Charts - Top 1/3rd, left side
3. ASD Services to Government Only - Top 1/3rd, right side
4. Business Bar Charts - Middle 1/3rd, left side
5. ASD Services to Business and Government - Middle 1/3rd, right side
6. Exploded View - Bottom 1/3rd, left side
7. Situation in Five Lines - Bottom 1/3rd, right side
8. Footer, bottom full width

We make a separate section for each of the 8 sections below to gather all of the refinements for that section.

## 1. Title - Top, full width

This is excellent, do not change it.

## 2. Government Bar Charts - Top 1/3rd, left side

Firstly, there is a Title for section 2 and 4, which is "The Entities ASD is Responsible for Protecting". Thjis is a powerful statement but it is too small to see, it is approximately the same size as the heading for section 2, and the heading for section 4, but since it is the title for the section, it should be much larger, and more obvious.

The subheading currently says "GOVERNMENT - < 1,000 ENTITIES, ALL ONE ONE MICROSOFT CLOUD", delete the word "ONE" so it says **"GOVERNMENT - < 1,000 ENTITIES, ALL ON MICROSOFT Azure/Sentinel"**, they are on a common vendor, but different  customers, so it is not correct to say "ON ONE MICROSOFT CLOUD" instead it should be "ON MICROSOFT Azure/Sentinel".
Apart from that, the rest of the section is excellent, except that it has insufficent vertical height, and should be stretched out so that the bar charts should share the full vertical height of the left top 2/3rds evenly. Thus, Section 2 should be stretched so it matches the size of Section 3 to its right. If the content is stretched with the updated title to cover the proper height of the top left 1/3rd, then it will be excellent

Initially, the first time the bars are shown, they are all just grey with labels. The source for the bar chart numbers is "A" in the footer.

LAter in the slides, animation the data from source "B" is used to colour the bars into  level 0, 1, 2 maturity levels. So if the final state of the svg is shown, then the bars should be coloured accordingly, with the source A for the bar chart numbers and B for the levels and colours. Later on during the pptx slide generation, then both before and after colours can be setup and animated.

## 3. ASD Services to Government Only - Top 1/3rd, right side

Firstly, there is a Title for section 3 and 5, which is "ASD Services Delivered in 2024/2025". This is a powerful statement but it is too small to see, it is approximately the same size as the heading for section 3, and the heading for section 5, but since it is the title for the section, it should be much larger, and more obvious. Make it identical to the Title on the left

The ASD Services to Government Only are the same as the original, but we need to change the title to **"ASD Services to Government Only, all on Microsoft Azure/Sentinel"**.

Halve the current line thickness for the four rounded rectangles, so that they are thinner and more elegant. Make them thinner by half the current thickness.

## 4. Business Bar Charts - Middle 1/3rd, left side

The business bar charts look a much better scale now, even though they need to cover more of the vertical height of the middle 1/3rd, but you were right, it makes more sense to add back in the missing 1-4 emplyee business category bar on the top of the business bar chart,
* **1–4 employees**:                  ████████████ 693,558

Lets do this by reducing the current width of all current bars by 33%, so they are now 66% of their previous width. Then add the above bar, but put two vertical jagged lines through the last third of the bar, with some space between them, so that it is clear that the bar is missing a section. This enables us to keep the benefits of the current scale, but also accomodate the much lionger bar. Over all this means that the title is now perfectly aligned with the new bars, and the bars are now all the same width, and the title is much larger and more obvious. 

The source for the bar chart numbers is "C" in the footer. Initially, the first time the bars are shown, they are all just grey with labels. 

As with Section2, make sure this is the full vertical height of the middle 1/3rd, so that it matches the size of Section 5 to its right. 

Initially,staart with the bars in grey, with the source of the data being "C" in the footer.

Later, in the animation, when the exploded view is shown then we should colour these bars according to the following rule, based on the data from source "D" in the footer. The rule is that the 3,900 businesses covered bty scanning is not much, and really only the 450 CTIS customers are the ones ASD can share with in Businesses. 

Thus, the colouring rule for the data in source D, is that when the eploded view is being shown, then the bars in the middle 1/3rd, left side, should be coloured into two groups:

1. "Stand Alone Silo" - use a pale shade of a negative colour, like red for ecverything outside of the 450 CTIS customers.
2. "ASD Collaborates with Business" - use a darker shade of a positive colour, like mid to dark blue for the 450 CTIS customers, in the 200+ employees bar, which is 5,180 long. Only that small part of the bar should be coloured good, which is the dark orange of the line around the cyber threat intelligence sharing service, and the rest should be coloured negatively to represent the negative impact of the stand alone silo, such as light red, like in the immature L0 in the bar  chart above, as should be the first three bars in the middle 1/3rd, left side.

Make sure this two-state colour scale is refreenced as based on source "D" in the footer. Leave the arrow pointing from the Exploded View to the good coloured section, 450 out of 5,180, of the bottom bar in the bar chart in the middle 1/3rd, left side.

## 5. ASD Services to Business and Government - Middle 1/3rd, right side

We need to change the order of the rectangles in the Business and Government Services (i.e. the middle 1/3rd of the right hand side, where the Government only rectangles are in the top right 1/3rd). This order has been updated and saved in line 85 in the projects\os_threat_ppt169_20260821\sources\first_4_slides.md file, where it issues the markdown rectangles as  
```mermaid
    E --- F --- G --- H --- DIV --- D --- C --- B --- A
```

Also, with this list of services, we need to change the title from "Shared with Business - Thin Services Across Vendor Silos" to "ASD Services to Both Business and Government"

Halve the current line thickness for the four rounded rectangles, so that they are thinner and more elegant. Make them thinner by half the current thickness. Leave the current colours as they are.

## 6. Exploded View - Bottom 1/3rd, left side

I want to change the left, bottom 1/3rd, Exploded View from a stacked bar, to a series of four, centrally aligned bars, that touch each other like a centrally aligned pancake stack, in the order given above and using the same colours. So at the top is "D"=8, then below it is "C"=12, then below it is "B"=450, then at the bottom is "A" = 3,900. The A bar is obviously much longer, and should be almost the full width of that bottom 1/3rd, so make the title of the bar inside the bar. the other bars are not very wide, and assuming they are all centrally aligned, make the rest of the labels for the bars left aligned and outside the bars. Make sure there is also the label of the number of business represented by the bars, make it the same colour as the outline, whereas the label is black.

Keep the title of the Exploded View as "Exploded View - ASD Services to Business in 2024/2025"

Remove the sub title of the Exploded View, as it is not needed, and remove the text at the bottom of the rectangle surrounding this section as it wastes vertical real estate and is not needed. Just use all of the remaining space for the four bar, centrally-aligned, pancake stack chart, with labels and numbers. Note that the source for this pancake bars is "D" in the footer.


## 7. Situation in Five Lines - Bottom 1/3rd, right side

The situation in five lines is the same as the original, but we need to change the title to "Five Line Summary of the Situation", but with the existing five lines without changes

## 8. Footer, bottom full width

The footer is the same size as the original, but we need to change the title to "Sources", and then have four labels; A, B, C and D, with circles around them
**Sources:**

A.  https://www.finder.com.au/credit-cards/business-credit-cards/business-statistics-australia, 
B.  https://en.wikipedia.org/wiki/List_of_Australian_Government_entities
C. https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/the-commonwealth-cyber-security-posture-in-2025?ref=search
D. https://www.cyber.gov.au/about-us/view-all-content/reports-and-statistics/annual-cyber-threat-report-2024-2025

