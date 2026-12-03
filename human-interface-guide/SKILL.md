---
name: human-interface-guide
description: Universal design thinking distilled from Apple's Human Interface Guidelines, for any product (website, web app, software, slides, graphics, infographics, reports, documents). Use when designing, reviewing or critiquing any interface or visual deliverable.
---

# Human Interface Guide (universal)

Apple's Human Interface Guidelines (HIG), translated from Apple platforms into rules that work for any product: websites, web apps, desktop software, slides, posters, infographics, charts and report templates. Distilled Dec 2026 from the HIG pages on design principles, foundations, patterns and components.

Use it in two ways:
- **When making something:** follow sections 1-4, then the playbook for the medium (section 5).
- **When reviewing something:** run the checklist (section 6) and report problems by severity, most serious first.

For the visual style (glass, light, colour), pair this with the `liquid-glass-style` skill. This guide is the thinking. That skill is one look built on top of it.

---

## 1. The mind of the HIG: eight principles

Each principle comes with what it means for any medium and a question to test it.

| Principle | Meaning for any product | Test question |
| --- | --- | --- |
| **Purpose:** make something meaningful | Know what the product or page is for, and make that thing great. Cut features and elements that don't serve it. | Can I state the purpose in one sentence, and does every element serve it? |
| **Agency:** let people do things their own way | Get people straight to the task or content. Don't lock them into flows. Let them undo and recover. | Can a person skip, go back or undo without losing work? |
| **Responsibility:** act in people's best interest | Be transparent, collect only what is needed, never manipulate. | Would this hold up if the person saw exactly why we did it? |
| **Familiarity:** build on what people know | Use the conventions of the medium (web, desktop, report, chart). Stay consistent within the product. | Will someone who has never seen this know what to do? |
| **Flexibility:** adapt to contexts and needs | Work across sizes, devices, languages, light and dark, and abilities. | Does it still work at 200% text, in dark mode, in another language, in greyscale print? |
| **Simplicity:** be clear and direct | Simplicity is not minimalism. Keep what matters close and let the rest fall away. Choose exact words. | What can be removed without losing meaning? |
| **Craft:** care about every detail | Alignment, spacing, wording, motion and edge cases all signal care. Prototype, test in real conditions, iterate. | Would a demanding expert hand this over as it stands? |
| **Delight:** make it human | Decide the feeling you want (calm, energy, trust) and let it shape the choices. Delight is not decoration. | Does every flourish also help the task? |

## 2. Ten ideas that run through the whole HIG

1. **Defer to content.** Content is the hero. Chrome, branding and decoration step back. Put brand colour in the content, not across every control.
2. **Hierarchy first.** The most important thing is the most prominent, top and leading (top-left in left-to-right languages). Use size, weight, colour and position, in that order of strength.
3. **Consistency builds trust.** Once an element looks or behaves a certain way, keep it that way everywhere. Never use one colour for two meanings.
4. **Clear, proportionate feedback.** Every action gets a response, sized to its importance: quiet status for small things, an interruption only for data loss. Use more than one channel (text plus colour plus icon).
5. **Progressive disclosure.** Show the essentials first and reveal detail on demand: menus, expanding sections, appendices, drill-down charts.
6. **Forgiveness.** Make actions reversible (undo, autosave, version history). Confirm only irreversible, unexpected losses.
7. **Respect people's settings.** Follow the system's light/dark mode, text size, reduced motion, reduced transparency and contrast preferences. Don't override them with app-only switches.
8. **Plain, honest, inclusive language.** Lead with the most important information, say "you", put verbs on buttons, and never blame the reader.
9. **Perceivable by everyone.** Never rely on one channel alone (colour, sound, motion, hover). Meet contrast and size minimums.
10. **Minimise effort and interruption.** Fill in what you already know, validate as people type, load in the background, and restore the previous state.

## 3. Foundations (medium-agnostic)

### 3.1 Layout and hierarchy
- **Reading order:** put the most important item first (top, leading side). Align items to make them easy to scan, and indent to show that one item sits under another.
- **Group, then separate.** Use space and container shapes first. Add lines only when space isn't enough.
- **Spacing:** keep to a 4/8 rhythm (screen: 4, 8, 12, 16, 24, 32, 48 px; print: 2, 4, 6, 8, 12, 18, 24 pt). Use generous padding around controls: about 12 pt around bordered elements and 24 pt around borderless ones.
- **Separate controls from content.** Controls float above content or sit in their own layer. Don't put content behind a solid bar when a fade will do.
- **Adapt to the space available, not the device.** Narrow layouts stack, wide layouts add a sidebar. The features stay the same and only how much is visible changes.
- **Safe margins:** keep critical content away from edges, cut lines and trim. On TV and projection, inset content about 60 px top and bottom and 80 px at the sides.

### 3.2 Typography
- **Use at most two typefaces.** A system or neutral sans (SF Pro, Inter, Noto Sans Thai for Thai) for the interface and body, plus an optional serif (New York, or a brand face) for headlines or editorial text.
- **Weights:** Regular, Medium, Semibold, Bold. Avoid Thin, Light and Ultralight at small sizes.
- **A type scale borrowed from iOS** (default sizes in pt, roughly px on the web):

| Role | iOS style | Screen | Report or print |
| --- | --- | --- | --- |
| Display / cover | Large Title 34 Bold | 34-48 | 28-40 pt |
| Section title | Title 1 28 / Title 2 22 | 28 / 22 | 18-22 pt |
| Sub-section | Title 3 20 Semibold | 20 | 14 pt |
| Emphasised line | Headline 17 Semibold | 17 | 11-12 pt bold |
| Body | Body 17 | 16-17 | 11-12 pt |
| Secondary | Callout 16 / Subhead 15 | 15-16 | 10 pt |
| Notes | Footnote 13 | 13 | 9 pt |
| Captions, axis labels | Caption 12 / 11 | 11-12 | 8 pt minimum |

- **Minimum readable sizes:** iOS 11 pt, macOS 10 pt, visionOS and watchOS 12 pt, TV 23 pt, web 12 px, print 8 pt (captions only).
- **Line height:** about 1.3x for body, tighter (1.1-1.2x) for headings. Never tighten three or more lines in a row.
- **Big text must still work:** support text enlarged to at least 200%. Let rows grow, stack side-by-side items, and avoid truncation.
- **Non-Latin scripts:** the HIG sets Arabic and Hebrew about 2 pt larger than Latin text of the same role. The same treatment suits Thai (an adaptation, not Apple's rule): set it slightly larger and give it looser line spacing (1.5x or more) for its marks above and below the line.

### 3.3 Colour
- **Meaning before mood.** Each colour has one job: accent (interactive or primary), status (good, warning, critical), data categories, or neutral.
- **One accent colour.** Use it for the primary action and selected states only. One or two prominent buttons per view.
- **Semantic, adaptive palettes.** Define each colour by its role (text-primary, text-secondary, separator, background, elevated background), with light, dark and increased-contrast variants. Dark mode is not an inversion.
- **Contrast:** at least **4.5:1** for text up to 17 pt, **3:1** for 18 pt and larger or bold text, and aim for **7:1** for small custom-coloured text. Check light and dark.
- **Never colour alone:** pair colour with a label, icon or shape. Test in greyscale and with colour-blindness simulators.
- **Culture:** red can mean danger or good fortune, and white can mean purity or grief. Check the meaning for the audience.
- **Reference palette (Apple system, sRGB, light/dark):** blue 0,136,255 / 0,145,255; green 52,199,89 / 48,209,88; red 255,56,60 / 255,66,69; orange 255,141,40 / 255,146,48; yellow 255,204,0 / 255,214,0; purple 203,48,224 / 219,52,242; gray 142,142,147.
- **Colour management:** embed colour profiles. Use sRGB for general screens and P3 only where wide colour matters, with an sRGB fallback.

### 3.4 Iconography and imagery
- **Icons:** simple, familiar metaphors with consistent stroke, size and perspective. Match the icon weight to the adjacent text and centre it optically. Use one icon set (SF Symbols on Apple, Lucide/Phosphor/Material Symbols elsewhere).
- **Standard meanings:** check = done, × = close or cancel, trash = delete, plus = add, ellipsis = more, magnifier = search, square-with-arrow = share, curved arrow = undo. Don't reassign them.
- **Variants:** outline in toolbars and lists, filled for selected states, slashed for unavailable.
- **Text in icons only when it is essential**, and localise it. Give custom icons alt text.
- **Images:** use vector for flat art and correctly scaled raster for photos (2x/3x on screens, 300 dpi in print). Never stretch an image to a new aspect ratio; scale and crop. Show diverse people and avoid stereotypes.

### 3.5 Motion
- **Every animation explains a change:** where something came from, where it went, or what changed. If it explains nothing, remove it.
- **Short and precise:** about 150-400 ms, with springy settles for touch and quick fades for state changes. Never make people wait for an animation, and let them interrupt it.
- **Follow the gesture.** Things move the way the hand or cursor moved them.
- **Avoid motion on frequent actions.** No decorative loops, and nothing that stays animated while idle.
- **Reduced motion:** replace slides and zooms with fades, and drop parallax and blur transitions.

### 3.6 Writing
- **Voice and tone:** define a voice once and adjust the tone to the moment (serious for errors and safety, light for success).
- **Most important information first, one idea per screen or slide.** Use plain words, no jargon, short sentences.
- **Buttons start with a verb** ("Save", "Export PDF"), never "Click here" or "Let's go!". Use the same flow labels throughout (Continue / Next / Done).
- **Errors:** place them next to the problem, don't blame the reader, and say how to fix it ("Use at least 8 characters", not "Invalid password"). Skip "Oops".
- **Empty states** give the next step, ideally as a button.
- **Address the reader as "you".** Avoid "we" in interface messages ("Unable to load content"). Use possessives sparingly.
- **Capitalisation:** pick title case or sentence case for each element type and keep to it.

### 3.7 Data and charts
- **Chart or table?** Chart to show a pattern or a message, table to look up values.
- **Choose the mark by the question:** bars to compare categories, lines for trends over time, points for relationships and outliers.
- **Axes:** fix the range when the bounds are meaningful (0-100%, reflectance 0-1). Start bars at zero. Use familiar tick steps (0, 5, 10). Use light gridlines.
- **Say the message.** The title states the finding ("Sales doubled after launch"), not the topic. A subtitle gives scope and units. Annotate the key point.
- **Hierarchy:** the data is the most prominent element, while axes, gridlines and legends stay quiet. Put units in the title or axis label.
- **Consistency:** keep the same colours, chart types and annotations for the same data across every view, page and slide.
- **Accessible:** don't rely on colour alone (use markers and labels), add separators between stacked segments, and use unambiguous formats ("6 June 2026", "60 minutes"). Provide a text summary and alt text.
- **Progressive detail:** overview first, detail on hover, click or in an appendix. Never require interaction to see the critical value.

### 3.8 Interaction patterns
- **Buttons:** hit area at least 44 x 44 pt (28 pt minimum on desktop, 60 pt for gaze or TV), and always a visible pressed state. One primary per view. Never make a destructive action the primary one, because people press the primary button without reading.
- **Menus:** verb-led labels, important items first, related items grouped with separators. One level of submenu at most, with about 5 items. An ellipsis (…) means more input is needed.
- **Dialogs and alerts:** use them sparingly, only for critical, actionable information, and never at startup. The title says what happened (no "Error"). Up to three buttons with specific verbs ("Delete", not "OK"), and Cancel is never the default.
- **Sheets and modals:** for a short, self-contained task. Always an obvious way out, one at a time, and confirm before discarding changes.
- **Forms:** fill in what is known, use pickers instead of typing, validate inline, show example hints (name@example.com), and enable Continue only when the required fields are complete. Never prefill passwords.
- **Search:** in a prominent place, one search for all content, a clear scope, recent searches and suggestions, and history people can clear.
- **Loading:** show something immediately (skeletons), let people keep working, prefer a determinate progress bar, move it at an honest pace, and allow Cancel.
- **Onboarding:** short, optional and skippable. Teach in context (tips) rather than with front-loaded tours. Ask for permissions only when a feature needs them.
- **Settings:** good defaults, few settings, put task options next to the task, and don't duplicate system settings.
- **Undo:** label it ("Undo Typing") and show the result. Autosave so work is never lost.
- **Notifications:** be honest about urgency. Send marketing messages only after explicit opt-in.

### 3.9 Accessibility and inclusion (non-negotiable)
- Meet WCAG AA contrast (above), the target sizes (above), and text enlargement to 200%.
- Make everything reachable by keyboard and screen reader, with logical focus order, visible focus, labels on icons, alt text on images and charts, captions and transcripts for audio and video.
- Offer an alternative to every gesture (a button as well as a swipe). Don't auto-dismiss timed content. Don't autoplay without controls.
- Mirror layouts for right-to-left languages: flip directional arrows and progress, but not logos, checkmarks or numbers.
- Use inclusive language and imagery: gender-neutral figures, people-first language, no "the user".
- Privacy: ask in context, explain the specific purpose, and never use dark patterns.

## 4. How to approach any design task

1. **Purpose:** write one sentence saying who it is for, what they need to do or understand, and the feeling to create.
2. **Content inventory:** list the content and rank it. The rank becomes the visual hierarchy.
3. **Structure:** choose the conventional skeleton for the medium (section 5). Group content and plan progressive disclosure.
4. **Layers:** content at the bottom, then controls and navigation, then transient things (menus, alerts).
5. **Tokens:** set type scale, spacing, radii, a semantic colour palette (light and dark) and an icon set before drawing screens.
6. **Draft, then cut:** remove anything that doesn't serve the purpose sentence.
7. **States:** design empty, loading, error, success, long text and big text, not only the "happy" state.
8. **Test like the real world:** smallest and largest sizes, dark mode, greyscale, 200% text, keyboard only, bright sunlight or a projector, printed on paper.
9. **Review** with the checklist (section 6). Fix the most serious problems first.

## 5. Medium playbooks

**Website or landing page.** Lead with one hero message and one primary call to action. Content drives the page, with navigation in a light floating bar. Sections follow the reading order of importance. Make it responsive by available width (stack at narrow widths). Body text 16-18 px with a 60-75 character line length. Respect `prefers-color-scheme`, `prefers-reduced-motion` and `prefers-contrast`. Load fast and show content first.

**Web app or desktop software.** Primary navigation in a sidebar (wide) or a tab bar (narrow). A toolbar has up to three groups (leading: navigation and title; centre: tools; trailing: search, more, one primary action). Every toolbar action also has a menu command or keyboard shortcut. Settings live in one place. Undo, autosave and restoring the previous state are standard. Status sits near the item it describes. Use dialogs only for destructive or irreversible actions.

**Mobile app.** Bottom tab bar (3-5 tabs, single-word labels, filled icons for the selected tab), primary actions within reach of the thumb, swipe gestures with button alternatives, 44 pt targets, Dynamic Type.

**Slides and presentations.** One idea per slide. The title is the takeaway sentence. Text no smaller than 18 pt (24 pt or more for rooms), high contrast for projectors, one accent colour, a chart only with its message annotated, and the same layout grid on every slide.

**Graphic design (poster, flyer, social post).** One focal point and one message, a clear hierarchy (headline > key visual > details > call to action), lots of space, at most two typefaces, one accent, legible at the viewing distance (thumbnail size for social media), and text kept off busy image areas (or on a scrim or glass panel).

**Infographic.** Start with the takeaway, then the supporting data, then the source. Use a reading path (top to bottom or a numbered flow), one chart type per question, consistent colour coding with a legend, numbers with units, a source and date, and alt text or a text summary. Don't decorate the data.

**Report or document template.** A cover with the title, subtitle, author and date. An executive summary on page 1 with the answer first. Numbered headings (H1-H3 at most), body 11-12 pt with 1.3x leading, figures and tables numbered with captions stating the finding, consistent units, sources and references at the end, and wide margins (20-25 mm). The same styles every time. It must print cleanly in greyscale. For bilingual Thai and English documents, put the English first, give a short Thai summary, and use a Thai-capable font.

**Dashboards.** Put the most important KPI top-left. Every number shows its period, unit and source. Use comparisons (vs target, vs last period) instead of lone numbers. Charts follow section 3.7. Use status colours only for status, and use a filter bar instead of many controls.

## 6. Review checklist

Purpose and hierarchy
- [ ] The purpose fits in one sentence, and the most important thing is the most prominent
- [ ] One primary action or message per view or page
- [ ] Nothing decorative that doesn't serve the purpose

Consistency
- [ ] Same element, same look and behaviour everywhere; one meaning per colour
- [ ] Type scale, spacing and radii come from tokens, not ad-hoc values

Legibility and accessibility
- [ ] Text contrast at least 4.5:1 (3:1 for large or bold text); sizes at or above the minimums
- [ ] Works at 200% text, in dark mode, in greyscale, by keyboard and with a screen reader
- [ ] Colour is never the only signal; images and charts have alt text or a summary
- [ ] Targets are at least 44 pt (28 pt on desktop), with space between them

Feedback and forgiveness
- [ ] Every action responds; loading, empty, error and success states are designed
- [ ] Destructive actions are confirmed or undoable; work is autosaved

Language
- [ ] Verbs on buttons, the most important words first, no blame, no jargon, consistent capitalisation

Craft
- [ ] Aligned to a grid, consistent spacing, nothing clipped or truncated at extremes
- [ ] Tested in real conditions (device, projector, print)

## Sources
Apple Human Interface Guidelines (developer.apple.com/design/human-interface-guidelines), pages read Dec 2026: Design principles (June 2026), Accessibility, Color, Dark Mode, Typography, Layout, Materials, Motion, Writing, Icons, SF Symbols, Images, Branding, Inclusion, Privacy, Right to left, Charting data, Charts, Feedback, Onboarding, Loading, Launching, Modality, Notifications, Entering data, Searching, Settings, Undo and redo, File management, Scroll views, Buttons, Toolbars, Tab bars, Sidebars, Menus, Alerts, Sheets, Progress indicators. Print and web values (pt/px conversions, report margins, Thai spacing) are adaptations, not Apple rules.
