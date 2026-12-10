# liquid-glass-style

Apple's **Liquid Glass** look (iOS 26 / macOS Tahoe) as a style for **any product**: websites, web apps, software, slides, posters, infographics, report covers and dashboards.

Content is the hero. Controls float above it on a thin layer of glass that borrows colour from behind, catches a soft light from above, and comes to rest.

![App screen and report cover](examples/specimen-light.png)

![SVG glass card for infographics and print](examples/glass-card.png)

## What's inside
- The five properties (lensing, light, adaptivity, fluidity, morphing) and how to show each one in static and print media
- The layer model: glass only on floating controls, never on content
- Glass variants (regular, clear, prominent, off), colour, a lighting recipe for light and dark mode, shapes, type and motion
- Recipes for CSS, SVG (print and PDF safe), design tools and SwiftUI
- When to use [Liquid Glass UI](https://github.com/bilalgursen/liquid-glass) (React + WebGL2) for real refraction and morphing controls, and its limits
- Where glass goes in each medium, accessibility fallbacks, and dos and don'ts

## Files
| File | What |
| --- | --- |
| `SKILL.md` | The skill |
| `liquid-glass.css` | Drop-in CSS tokens and classes (`.lg-glass`, `.lg-prominent`, `.lg-btn`, `.lg-on-light/dark`), with reduced-transparency, contrast and motion fallbacks |
| `examples/specimen.html` | App screen and report cover built with the CSS (open in a browser; try dark mode) |
| `examples/glass-card.svg` | Glass panel built in pure SVG, for infographics, posters and print |

Both recipes were checked by rendering: the CSS in Chrome (light and dark), the SVG in Chrome and `rsvg-convert`.

## Install
- **Claude.ai / Claude app:** zip this folder and upload it under Settings → Capabilities → Skills.
- **Claude Code:** copy this folder to `~/.claude/skills/liquid-glass-style/`.

Then ask for something "in Liquid Glass style". Works on its own. Optional companion: [human-interface-guide](../human-interface-guide/), for broader usability rules.

## Credit
Inspired by Apple's Liquid Glass ([HIG: Materials](https://developer.apple.com/design/human-interface-guidelines/materials)) and Conor's [Liquid Glass SwiftUI reference](https://conor.fyi/writing/liquid-glass-reference). The CSS and SVG values are original approximations, not Apple specifications. Not affiliated with or endorsed by Apple.
