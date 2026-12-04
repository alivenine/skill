---
name: human-interface-guide
description: Universal design thinking distilled from Apple's Human Interface Guidelines, for any product (website, web app, software, slides, graphics, infographics, reports, documents). Use when designing, reviewing or critiquing any interface or visual deliverable.
---

# Human Interface Guide (universal)

Apple's Human Interface Guidelines (HIG), translated from Apple platforms into rules that work for any product: websites, web apps, desktop software, slides, posters, infographics, charts and report templates. Distilled Dec 2026 from the HIG pages on design principles, foundations, patterns and components.

Use it in two ways:
- **When making something:** follow sections 1-4, then the playbook for the medium (section 5).
- **When reviewing something:** run the checklist (section 6) and report problems by severity, most serious first.
- **When a UI feels busy or wordy, or before finishing any screen:** run the declutter review (section 8). It measures the text and the controls, mocks up a cleaner version, and asks before changing anything.
- **When working inside a project that will continue** (a repo, a website, an app, a document or slide set): check section 7 once. It asks the user whether to add a design note for other agents and a consistency kit, so the guide outlives this session.

**Style-neutral and self-contained.** This guide makes any look usable and humane, whether flat, glass, editorial or brand-led. It needs no other skill. If the project also uses a visual style skill (for example `liquid-glass-style`), apply this guide underneath it. The style decides how things look, and this guide decides how they work and read.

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
- **Big text must still work:** support text enlarged to at least 200%. Let rows grow, stack side-by-side items, and avoid truncation. On the web, set type sizes (and the spacing around text) in `rem`, not `px`, so browser text settings scale them.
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
- **Dialogs and alerts:** use them sparingly, only for critical, actionable information, and never at startup. The title says what happened (no "Error"). Up to three buttons with specific verbs ("Delete", not "OK"). Cancel is never the default (Return-key) button. For a destructive confirmation, it is fine, and safer, for initial keyboard focus to sit on Cancel.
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
8. **Test like the real world:** smallest and largest sizes, dark mode, greyscale, 200% text, keyboard only, bright sunlight or a projector, printed on paper. For web pages, a headless browser covers most of it: with Playwright, screenshot at 390 px and 1280 px wide, with `color_scheme="dark"`, with `html { filter: grayscale(1) }` injected and with `html { font-size: 200% }` injected, then look at each shot. Run axe-core (`@axe-core/playwright`) for contrast and labels, and press Tab through the page to check focus order. For documents and slides, export to PDF and look at each page in greyscale. Say which checks you could not run.
9. **Review** with the checklist (section 6). Fix the most serious problems first.

**When a request conflicts with a guideline,** the person's explicit request wins. Do it in the way that fits the guideline best, and mention the trade-off in one line. Example: the guide says to follow the system's light/dark setting, but the person asks for a dark-mode toggle. Build a three-way control (System / Light / Dark) with System as the default, and save the override.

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
- [ ] No string over its word budget, no instruction that states the obvious, no more than about 5 visible actions per bar (section 8)

Craft
- [ ] Aligned to a grid, consistent spacing, nothing clipped or truncated at extremes
- [ ] Tested in real conditions (device, projector, print)

## 7. Bring the guide into the project (ask first)

A guide only works if everyone who touches the project follows it, including other AI agents in later sessions who never saw this one. Two additions make that happen: a **design note for agents** and a **consistency kit**.

### 7.1 When and how to ask
- **When:** the first time this skill is used inside a project that will continue (it has a repo, a folder of files, a site, a template set), or when you notice elements drifting apart.
- **First check what exists.** Look for `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, `DESIGN.md`, a tokens or theme file (CSS variables, Tailwind config, a `theme.ts`), a component library, a Word or slide template. Build on what is there. Never create a second source of truth.
- **Ask once, with one question** (a multiple-choice question tool if available, otherwise plain words). Example: *"Do you want me to add the Human Interface Guide to this project, so other agents and collaborators follow it and elements stay consistent?"* with the options:
  1. **Both (recommended):** the agent design note and the consistency kit
  2. **Agent design note only**
  3. **Consistency kit only**
  4. **Not now**
- Say which files you would add or change, in one line, before they answer.
- **Never write these files without a yes.** If the answer is "Not now", don't ask again in this session. If a note already exists, propose an update instead of a new file.
- Unattended run (no one to ask): don't add the files. Mention in the final report that they would help.

### 7.2 The agent design note
Agents read `AGENTS.md` (most coding agents) and `CLAUDE.md` (Claude Code). Put the note in whichever the project already uses. If both exist, write it in one and point to it from the other. If neither exists, create `AGENTS.md` and a one-line `CLAUDE.md` that says "See AGENTS.md". For a non-code project (documents, slides, graphics), put it at the top of `DESIGN.md` or in a `README` in the shared folder.

Keep it short (agents skim). Template:

```markdown
## Design and UI rules (Human Interface Guide)

Every change that affects what people see or do must follow these rules.
Full guide: the `human-interface-guide` skill. Project specifics: `DESIGN.md`.

1. **Defer to content.** Content is the hero; controls and decoration step back.
2. **One primary action per view**, in the accent colour. Destructive actions are never primary.
3. **Use the tokens, never raw values.** Colours, type sizes, spacing, radii, shadows and motion
   come from `<path to tokens>`. No hex codes, px sizes or font names typed directly in components.
4. **Reuse before you create.** Check the component inventory in `DESIGN.md` first. A new
   component, variant or token is added to `DESIGN.md` in the same change.
5. **Same thing, same look, same name, same words.** Follow the terminology and capitalisation
   lists in `DESIGN.md`. Buttons start with a verb.
6. **Accessible by default:** text contrast 4.5:1 (3:1 for large or bold), targets 44 px minimum,
   keyboard and screen reader support, colour never the only signal, works at 200% text and in dark mode.
7. **Design every state:** empty, loading, error, success, long text.
8. **Before finishing UI work:** render it and look at it (light, dark, narrow, wide, 200% text;
   for example Playwright screenshots), then run the "Consistency check" section of `DESIGN.md`.
   Report anything you could not check.
9. **Unsure?** Follow the existing pattern in the project. If none fits, ask instead of inventing one.
10. **Less text, fewer buttons.** Buttons 1-3 words, tabs 1 word, no instructions that state the obvious.
    Keep the primary action and the 2-3 most used actions visible; put the rest in a More (…) menu.
```

If the person chose **the note only**, there is no `DESIGN.md`: drop the "Project specifics" line and the `DESIGN.md` references in rules 4, 5 and 8, and point rule 3 at the project's existing theme or styles if it has them. Adjust the paths and the rules to the project (for example, add "one Liquid Glass layer only" when the project also uses `liquid-glass-style`, or the report template's style names for a document project).

### 7.3 The consistency kit
One source of truth, which both people and agents read: `DESIGN.md` at the project root (or in the shared folder), plus tokens in the form the medium uses.

**`DESIGN.md` template:**

```markdown
# Design system: <project name>

**Purpose:** <one sentence: who it is for, what they need, the feeling>
**Style:** <Human Interface Guide, plus the visual style if one is used> · **Last updated:** <date>

## Tokens (source: <path to tokens file>)
<!-- The rows below are a menu: define only the roles the project uses now, and add more when they are needed. -->

| Group | Tokens |
| --- | --- |
| Colour roles | accent, text-primary, text-secondary, background, surface, separator, good, warning, critical (light + dark values in the tokens file) |
| Type scale | display, title-1, title-2, title-3, headline, body, callout, footnote, caption |
| Spacing | 4, 8, 12, 16, 24, 32, 48 |
| Radii | 8, 12, 16, 22, 28, pill (nested corners concentric) |
| Elevation | shadow-1, shadow-2 |
| Motion | duration-fast 150 ms, duration 300 ms, ease-standard, ease-spring |

## Components
| Component | Variants | States | Notes / where used |
| --- | --- | --- | --- |
| Button | primary, secondary, destructive, icon | default, hover, pressed, focus, disabled, loading | one primary per view |
| … | | | |

## Patterns
- Forms: labels above fields, inline validation, example hints
- Errors: next to the problem, say how to fix it
- Empty states: short message + one action
- Loading: skeletons, then content

## Words
- Capitalisation: titles in <Title Case / Sentence case>, buttons in <…>
- Terms (use → avoid): <keep the term the project already uses most; record each choice here, e.g. Sign in → Log in>

## Decisions
| Date | Decision | Why |
| --- | --- | --- |

## Consistency check (run before finishing any UI change)
<!-- Copy the commands from the skill's "Consistency check" below, with this project's paths filled in. -->
1. Raw values outside the tokens: `<grep command>`. Every hit becomes a token or a Decisions row.
2. Near-duplicate components: `<class or component list command>`
3. Same control, same place: screenshot the screens at one width and compare them.
4. Words: `<grep for the "avoid" terms>` and `<list button labels>`
5. Render and look: `<how to render this project>` in light, dark, narrow, wide, 200% text. If no browser is available, say so in the report.
```

The check must live in `DESIGN.md` itself, filled in with real commands for the project. An agent that never saw this skill only reads the project files.

**Tokens in the medium's own form:** CSS custom properties or the Tailwind/theme config for web; the theme or style resources for apps; named paragraph and table styles in a Word template; the slide master and layouts for decks; a chart style (palette, fonts, axis rules) shared by every figure; colour and text styles in Figma or Illustrator. Everything references the tokens, never raw values.

**Consistency rules:**
- No raw values outside the tokens file. If a new value is truly needed, add a token and record why.
- Reuse before create. Same job = same component. Two components that do the same job are merged.
- One meaning per colour, one icon per meaning, one word per concept, and the same placement for the same control on every screen or page.
- A one-off exception needs a line in Decisions, or it is a bug.
- **When an existing component breaks the guide** (fails contrast, wrong role, raw values): don't copy it, and don't add a parallel one silently. If your change uses or touches that component and the fix is small, fix it at the source so every use improves ("touches" means your page reuses it or you edit its file). Otherwise add the corrected version, mark the old one "deprecated, replace with X" in the inventory, log it in Decisions, and tell the person. Clean up legacy code outside the task only when asked. List it as debt instead.

**Consistency check** (run before finishing, and as a review step). Example commands assume a web project with sources in `src/` and tokens in `src/tokens.css`; adapt the paths.
1. **Raw values outside the tokens:**
   `grep -rnE "#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(|\b([3-9]|[1-9][0-9]+)(\.[0-9]+)?(px|rem|em|pt)\b|font-family: *[^v ]" src/ --exclude=tokens.css`
   This covers colours, sizes above 2px (hairlines and focus offsets of 0-2px are fine), font names typed directly (not `var(...)`), and inline `style=` attributes in HTML or JSX. Review each hit: move it to a token, or justify it in Decisions. Documents and slides: text not using a named style, colours outside the palette.
2. **Near-duplicate components:** list every class or component name and look for two that do one job:
   `grep -rhoE 'class(Name)?="[^"]+"' src/ | tr ' "' '\n\n' | grep -vE '^(class|className)=?$|^$' | sort | uniq -c | sort -rn`
   Look for pairs like `btn-primary` / `button-main`, or two card styles.
3. **Same thing, same place:** screenshot each screen or page at the same width and compare them side by side. The same control sits in the same place with the same spacing and type roles.
4. **Words:** grep for every "avoid" term in the Words list, and list the button labels to check verbs and capitalisation:
   `grep -rnoiE "log in|remove account" src/` · `grep -rhoE '<button[^>]*>[^<]+' src/ | sed 's/<button[^>]*>//' | sort | uniq -c`
5. **Fix** the findings, or record a justified exception in Decisions. Report what you could not check.

## 8. Declutter review: less text, fewer visible buttons (ask first)

Clean, simple and human-friendly usually means **fewer words and fewer visible controls**, not smaller ones. Run this review when a screen feels busy, when someone asks for a cleaner UI, and before finishing any screen you built. It never changes the product without a yes.

### 8.1 Measure the text
Collect every visible string (labels, buttons, headings, helper text, messages) and compare it with these word budgets. The tab and toolbar-title limits are from the HIG; the rest are this guide's working limits.

| Element | Budget | Notes |
| --- | --- | --- |
| Button, menu item | 1-3 words | starts with a verb ("Add sample", "Export") |
| Tab label | 1 word | HIG |
| Toolbar / page title | under 15 characters | HIG; never the app name |
| Form label | 1-4 words | the noun only ("Email"), with an example hint if needed |
| Table column header | 1-2 words | "Name", "Added"; an actions column needs no header |
| Heading | up to 8 words | says what is here, no "Welcome to…" |
| Helper, empty state, error | 1 sentence, about 20 words | says what to do next |
| Alert title | up to 2 lines | HIG |

Then cut by these rules:
- **Delete instructions that state the obvious:** "Click the button below to…", "This page shows…", "You can…". The layout already says it.
- **Delete filler:** "please", "successfully", "simply", "click here", "Welcome to", exclamation marks, the app or page name repeated in the body.
- **Don't say the same thing twice:** a heading and a paragraph that repeat each other become one heading. A column header like "Actions you can take" becomes nothing, or "Actions".
- **Nouns for labels, verbs for buttons,** with the object only when it isn't obvious ("Delete", not "Delete this sample" when it sits on the row).
- **Move help, don't delete it:** detail that some people need moves behind an info button, a "Learn more" link, a disclosure, or a tooltip. Information needed to avoid a mistake (a price, a deadline, an irreversible effect) stays visible.
- **Numbers and icons over words** where they are unambiguous ("12 samples", a trash symbol with an accessible label), but keep a text label where a symbol alone could be misread.
- Keep the words people need: errors, safety warnings, legal or consent text, and anything whose meaning would change if shortened.
- **Budgets are ceilings, not targets.** Don't compress past meaning. A short status line that saves people a worry ("Changes save automatically") is worth its words. When cutting a sentence, ask what the reader would lose, and keep that part in 2-5 words.

### 8.2 Group or hide controls (within the HIG)
Count the actions visible in each bar, header or row. More than about 5 in one bar, or more than 2 on every list row, usually means grouping will help.

**Always keep visible:** the one primary action; the 2-3 most frequent actions; navigation (Back, Close); search when it is central; every tab (the HIG says never hide or disable tabs); status people must see; and the action a screen exists for (Delete on a delete screen).

**Rare but real actions** (import, print, settings) may go in a menu, as long as they are easy to find there and named the way people would look for them. Judge by how often the people using this screen need the action, not by how important it sounds. If you don't know, keep it visible and ask.

**Group or hide the rest, using standard patterns:**

| Situation | Pattern | HIG notes |
| --- | --- | --- |
| Infrequent actions (print, settings, export variants) | **More (…) menu** at the trailing end of the toolbar | Standard More symbol, labelled "More" for screen readers |
| Variants of one action (Export to Excel / PDF; Import CSV / Excel) | **One menu button** ("Export ▾") | Verb-led items, title case, one submenu level of about 5 items at most |
| Sort and filter controls | **One "Sort & Filter" menu**, with checkmarks for the current choice | Toggled items show a checkmark |
| Mutually exclusive views | **Segmented control** | 2-5 segments |
| Per-row actions | **Row menu (…)**, context menu or swipe actions, with the primary row action (open or edit) on the row itself | Swipe and context menus always need a visible alternative, such as a row menu |
| Advanced or rarely changed options | **Disclosure** ("Advanced"), a medium-height sheet, or the settings screen | Progressive disclosure |
| Bulk or dangerous actions (Delete all) | Inside a menu or a selection mode, **in red, with confirmation** and Cancel | Never the primary button |

Toolbars keep at most about three groups (leading: navigation and title; centre: tools; trailing: search, More, one primary action). On macOS, every toolbar action must also exist in the menu bar. Hidden actions must stay reachable by keyboard and screen reader.

### 8.3 Mock up the cleaner version
Before touching the product, make a **quick before/after mockup** and show it:
- **Web or app:** copy the screen into a standalone HTML file with the revised text and grouping (static is fine), render both versions side by side with a headless browser, and show the image. Keep the same layout, tokens and content, so the person compares only the text and controls.
- **Slides, reports, posters, infographics:** a revised version of the page or slide (an image or a copy of the file) next to the original.
- **Compare closed states side by side,** both versions at the same width with all menus closed, so the person sees the real resting screen. Then add one small shot per new menu, drawn open, below the comparison. Don't draw menus open in the main comparison: they cover content and make it unfair.
- Add a short table: **before → after** for each string, with the word counts, plus the total visible words before and after and the number of visible actions per bar before and after.
- Add a **where-it-went list:** every original action and its new place (visible, which menu, or merged). Nothing may disappear. On the web, the tool's `actions_total` and `actions_in_closed_menus` help check this. The total often goes *up*, because menu buttons are added, so check by name, not by count.

### 8.4 Ask, then apply
Ask once, with one question, for example *"Here's a cleaner version: 180 → 60 visible words and 11 → 4 header buttons. Do you want me to apply it?"* with the options **Text and grouping (recommended)** / **Text only** / **Grouping only** / **Not now**. Apply only what they choose, keep all functions reachable, and re-run the measurement afterwards. If the project has a `DESIGN.md` (section 7), record the new word budgets or terms there.

### 8.5 Measuring tool for web pages
Python with Playwright and Chrome. It prints the visible words, the strings over budget and the actions in each region.

```python
"""UI text and control audit for a web page.
Usage: python3 ui_text_audit.py <url-or-html-file> [width]
Prints visible UI text with word counts, flags strings over budget, checks the page
title, counts visible actions per region and the actions inside closed menus, so you can
spot clutter and prove that a cleaner version still reaches every function."""
import sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright

target = sys.argv[1]
width = int(sys.argv[2]) if len(sys.argv) > 2 else 1280
url = target if "://" in target else Path(target).resolve().as_uri()

JS = r"""
() => {
  const vis = el => { const r = el.getBoundingClientRect(), s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none'; };
  const txt = el => (el.innerText || el.value || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim();
  const kind = el => {
    const t = el.tagName.toLowerCase(), role = el.getAttribute('role') || '';
    if (t === 'button' || t === 'summary' || role === 'button' || role === 'menuitem' || (t === 'input' && ['button','submit'].includes(el.type))) return 'button';
    if (t === 'a') return 'link';
    if (/^h[1-6]$/.test(t)) return 'heading';
    if (t === 'th') return 'column';
    if (t === 'label' || t === 'legend') return 'label';
    if (role === 'tab') return 'tab';
    return 'text';
  };
  const out = [];
  const sel = 'button,summary,[role=button],[role=menuitem],input[type=button],input[type=submit],a,h1,h2,h3,h4,h5,h6,label,legend,[role=tab],p,li,small,span,td,th,figcaption';
  const words = s => (s.match(/[\p{L}\p{N}][\p{L}\p{N}'’.-]*/gu) || []).length;  // symbols like ▾ … × are not words
  const hidden = [];
  for (const el of document.querySelectorAll(sel)) {
    const k = kind(el);
    if (!vis(el)) { if (k === 'button' || k === 'link') { const h = txt(el) || el.textContent.trim(); if (h) hidden.push(h); } continue; }
    // skip wrapper text that just repeats a child we already capture
    if (k === 'text' && el.querySelector(sel)) continue;
    const s = txt(el); if (!s) continue;
    const region = el.closest('header,nav,footer,aside,main,section,form,dialog,[role=toolbar]');
    out.push({kind: k, text: s, words: words(s),
              region: region ? (region.id || region.className || region.tagName).toString().slice(0, 40) : 'body'});
  }
  const h1 = document.querySelector('h1');
  return {items: out, hidden, title: h1 ? txt(h1) : document.title};
}
"""

LIMITS = {"button": 3, "link": 4, "tab": 1, "label": 4, "column": 2, "heading": 8, "text": 20}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": width, "height": 900})
    pg.goto(url); pg.wait_for_timeout(300)
    res = pg.evaluate(JS)
    items, hidden, title = res["items"], res["hidden"], res["title"]
    b.close()

total = sum(i["words"] for i in items)
flags = [i for i in items if i["words"] > LIMITS[i["kind"]]]
actions = {}
for i in items:
    if i["kind"] in ("button", "link"):
        actions.setdefault(i["region"], []).append(i["text"])
print(json.dumps({
    "visible_words": total,
    "page_title": {"text": title, "chars": len(title), "over_15_chars": len(title) >= 15},
    "strings": len(items),
    "too_long": [{"kind": i["kind"], "words": i["words"], "limit": LIMITS[i["kind"]], "text": i["text"][:120]} for i in flags],
    "actions_per_region": {r: {"count": len(a), "labels": a} for r, a in actions.items()},
    "actions_in_closed_menus": {"count": len(hidden), "labels": hidden},
    "actions_total": sum(len(a) for a in actions.values()) + len(hidden),
}, indent=1, ensure_ascii=False))
```
Run it with `python3 ui_text_audit.py <url-or-file> [width]`, before and after. It counts words (symbols such as ▾ … × are not words), flags strings over budget, checks the page title against 15 characters, counts visible actions per region and lists the actions inside closed menus (`summary`, `role=menuitem`, hidden buttons). Content regions (articles, documentation) are allowed to be long: judge only the interface text around them. Judge the output, don't obey it blindly: a flagged string may be fine, and an unflagged one may still repeat the heading.

## Sources
Apple Human Interface Guidelines (developer.apple.com/design/human-interface-guidelines), pages read Dec 2026: Design principles (June 2026), Accessibility, Color, Dark Mode, Typography, Layout, Materials, Motion, Writing, Icons, SF Symbols, Images, Branding, Inclusion, Privacy, Right to left, Charting data, Charts, Feedback, Onboarding, Loading, Launching, Modality, Notifications, Entering data, Searching, Settings, Undo and redo, File management, Scroll views, Buttons, Toolbars, Tab bars, Sidebars, Menus, Alerts, Sheets, Progress indicators. Print and web values (pt/px conversions, report margins, Thai spacing) are adaptations, not Apple rules.
