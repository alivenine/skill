# skill

A collection of Claude skills. Each folder is one skill with its own `SKILL.md` and README.

| Skill | What it does |
|---|---|
| [deeper](deeper/) | Turns a task or prompt into a deeper, expert-level version (expert moves, raw material, real methods, outside verification) and rewrites the prompt. Works for code, research and everyday tasks. |
| [deeper-literature](deeper-literature/) | The same deeper rewrite, but every expert claim is backed by 5–20 checked sources (Scopus / Web of Science journals first), found in batches of 5. Offers an Excel evidence table and a short Thai summary. |
| [human-interface-guide](human-interface-guide/) | The thinking behind Apple's Human Interface Guidelines as universal design rules for websites, apps, software, slides, graphics, infographics and reports, with a review checklist. |
| [liquid-glass-style](liquid-glass-style/) | Apple's Liquid Glass look for any product, with tested CSS and SVG recipes, a lighting recipe, and accessibility fallbacks. |

## Install a skill
- **Claude.ai / Claude app:** zip the skill's folder and upload it under Settings → Capabilities → Skills.
- **Claude Code:** copy the skill's folder to `~/.claude/skills/<skill-name>/`.

## License
[MIT](LICENSE): free to use, change and share, including commercially. Text quoted from other authors (for example the prompt in `deeper`) belongs to them and is credited where it appears. The design skills paraphrase Apple's Human Interface Guidelines and are not affiliated with or endorsed by Apple.
