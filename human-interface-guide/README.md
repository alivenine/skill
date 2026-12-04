# human-interface-guide

The thinking behind Apple's **Human Interface Guidelines**, turned into design rules for **any product**: websites, web apps, desktop software, mobile apps, slides, posters, infographics, dashboards and report templates.

Distilled in Dec 2026 from 38 HIG pages (design principles, foundations, patterns and components).

## What's inside
- The eight HIG principles (Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity, Craft, Delight), each with a test question
- Ten ideas that run through the whole HIG: defer to content, hierarchy, consistency, proportionate feedback, progressive disclosure, forgiveness and more
- Foundations with real numbers: layout and spacing, a type scale for screen and print, colour and contrast (4.5:1 / 3:1 / 7:1), icons, motion, writing, charts, interaction patterns, accessibility
- A nine-step approach to any design task
- Playbooks for each medium and a review checklist
- **Declutter review:** measures UI text against word budgets and counts visible buttons, mocks up a cleaner before/after version (less text, related actions grouped into menus within Apple's rules), and asks before applying. Includes `ui_text_audit.py` for web pages. Tested on a cluttered page: 180 → 27 visible words, 11 → 4 header buttons, every function still reachable.

![Declutter review: before and after](examples/declutter_before_after.png)

- **Project mode:** inside a project, it asks once whether to add (1) a short design note to `AGENTS.md` / `CLAUDE.md`, so other agents follow the guide, and (2) a consistency kit: `DESIGN.md` with tokens, a component inventory, a word list, a decisions log and a consistency check with ready-to-run commands. Tested with separate agents: a fresh agent with no skill picked up the note and kept to the tokens and components.

Works on its own and with any visual style. Optional companion: [liquid-glass-style](../liquid-glass-style/), if you want the Liquid Glass look on top.

## Install
- **Claude.ai / Claude app:** zip this folder and upload it under Settings → Capabilities → Skills.
- **Claude Code:** copy this folder to `~/.claude/skills/human-interface-guide/`.

Then ask Claude to design or review something (a page, a deck, a report template), or say "review this against the human interface guide".

## Credit
Based on Apple's [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines). The guidance is paraphrased and adapted. Print and web values (pt/px conversions, report margins, Thai spacing) are adaptations, not Apple's rules. Not affiliated with or endorsed by Apple.
