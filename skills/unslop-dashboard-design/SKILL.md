---
name: Unslop dashboard design
description: >-
  Use when building or polishing any dashboard, tracker, Page, or data UI so it
  looks professionally designed instead of generic AI-generated.
---
# Unslop dashboard design

Rules for making a dashboard or data UI look deliberately designed instead of generic AI output. Use them on every new build and check them before shipping.

## 1. Colour carries meaning, not decoration
- Use one neutral base: a near-white or near-black background and one ink colour. No gradients, glows, neon, or tinted backgrounds.
- Keep structure (headers, nav, logo, labels) monochrome.
- Use colour only for data (chart series, positive or negative deltas) and status (small dots). If removing a colour loses no information, remove it.
- Text uses two or three greys for hierarchy: primary values in full ink, secondary context muted.

## 2. Flat layout, no card soup
- Remove borders, background fills, and shadows from containers. Group content with whitespace and proximity instead.
- Use thin hairline dividers only where rows have to scan as a table.

## 3. Tight, strict spacing
- Use a 4px or 8px spacing scale. Cut airy padding, especially between list and nav items, so the layout is denser.
- Left-align everything to a few strict vertical axes, with no stray indents. Right-align numbers in columns.

## 4. Typography
- Use sentence case for headers and labels, never shouty ALL CAPS.
- Use one sans family plus tabular or monospaced figures for numbers. Make hierarchy come from size and weight, not colour.
- Make the headline useful, for example the date or the scope ("October 2026", "445 accounts"), not a greeting.

## 5. Copy
- Don't use emojis, exclamation marks, buzzwords ("AI", "PRO", "✨ New"), or hype.
- Give every metric context: "+12% vs last month", not "+12%!!".
- Keep placeholders short ("Search") and use correct grammar ("3 fewer").

## 6. Badges, chips, counts
- Show counts as plain, muted, right-aligned text, not coloured pills.
- Use a small coloured dot plus a text label for status or tier instead of big filled badges.
- Use chips sparingly, outlined or neutral, and keep the strongest colour for the one thing that needs attention.

## 7. Charts and icons
- Prefer precise charts (thin lines, real axes with labels, a small legend) over glowing generic bars.
- Use fine outline icons or none at all. Don't use decorative clip art.

## Final check
Before shipping, go through the UI element by element and ask whether it carries information. Remove whatever doesn't: colours, boxes, badges, emojis, and words.
