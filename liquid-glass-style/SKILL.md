---
name: liquid-glass-style
description: Apply the Liquid Glass look (floating glass controls, borrowed colour, soft top light, capsule shapes) to any product, including web, apps, slides, posters, infographics and report covers, with tested CSS and SVG recipes.
---

# Liquid Glass style (universal)

A visual style based on Apple's Liquid Glass (iOS 26 / macOS Tahoe, 2025-26), adapted for any product: websites, web apps, software, slides, posters, infographics, report covers and dashboards. **Self-contained:** everything needed for the look and for legible, accessible glass is in this skill. For broader usability rules (layout, writing, forms, charts), the separate `human-interface-guide` skill is an optional companion, not a requirement.

**North star: content is the hero, and controls float above it on a thin layer of light-bending glass.** The glass has no colour of its own. It borrows colour from what lies behind it, catches a soft light from above, and moves fluidly between states.

---

## 1. Five properties of Liquid Glass, and how to show them in any medium

| Property | On Apple platforms | Translation for web, print and static graphics |
| --- | --- | --- |
| **Lensing** | Bends and concentrates the light behind it, rather than only blurring it | Blur and saturate the background inside the shape (backdrop blur, or a blurred copy clipped to the shape). Add a brighter rim along the edges. |
| **Light** | Specular highlights that respond to motion, adaptive shadows | One soft key light from above: a top rim highlight, a sheen fading downward, a faint bounce light at the bottom edge, and a soft shadow underneath. |
| **Adaptivity** | Turns light or dark to match the content beneath | Choose light or dark glass from the background beneath, not from the theme. Light content → light glass, dark content → dark glass. |
| **Fluidity** | Gel-like, responds instantly to touch | Press feedback by scaling to 0.96, springy settles (about 380 ms), capsule shapes. |
| **Morphing** | Controls merge and split as states change | Related controls sit in one group and expand from or collapse into a single anchor. In static media, show one shape for the group. |

## 2. Layer model (the rule that matters most)

1. **Content layer (bottom):** photos, text, lists, tables, charts, backgrounds. **No glass here.** It is flat, legible and runs edge to edge.
2. **Navigation / control layer (middle):** toolbars, tab bars, sidebars, menus, sheets, floating buttons, chips, cover title panels, callouts over imagery. **This is the only glass layer.**
3. **Overlay (top):** text, icons and one tinted primary action on the glass.

Never stack glass on glass. Group neighbouring glass elements into one shape or container. Glass is for the most important functional elements only. If everything is glass, nothing stands out.

## 3. Glass variants

| Variant | Look | Use | Rule |
| --- | --- | --- | --- |
| **Regular** | Blur 20-24 px, fill ~58% white (light) / ~52% charcoal (dark), saturation +80% | Default for bars, menus, panels, buttons, anything with text | Use whenever legibility matters |
| **Clear** | Blur ~10 px, fill ~8-16% | Small controls over photos or video only | Bold white labels. Add a **35% black dimming layer** (or a gradient scrim) under it when the media is bright |
| **Prominent / tinted** | Opaque accent fill, white label, inner top highlight | **One** primary action per view (Done, Buy, Submit) | Tint the background, never just the icon. Never tint several controls in one bar |
| **Off (identity)** | Plain surface | Reduced-transparency mode, print body pages, dense data | Same shape and position, no effect |

## 4. Colour

- **Glass is neutral.** Its colour comes from the background, so put the brand's colour in the content and ambient backgrounds, not on the glass.
- **One accent:** default Apple blue `rgb(0 136 255)` (light) / `rgb(0 145 255)` (dark), or the brand colour if the content is mostly neutral. Over colourful content, keep the glass labels monochrome.
- **Status:** green `52 199 89`, orange `255 141 40`, red `255 56 60` (light). Dark: `48 209 88`, `255 146 48`, `255 66 69`.
- **Neutrals:** light background `242 242 247`, surface `255 255 255`; dark background `0 0 0`, surface `28 28 30`. Text: primary 88-92% opacity, secondary 60-62%.
- **Ambient backgrounds** (covers, posters, hero sections, slide backgrounds): 2-4 large, soft colour fields (blurred circles or radial gradients) in analogous hues on a pale or deep base, for example sky blue, violet and pink on `#eef1ff`. Keep them soft: the fields feed the glass, they don't compete with the text.
- **Contrast:** text on glass must reach 4.5:1 against the *worst* part of the background beneath it. Check the brightest and the busiest spot.

## 5. Lighting recipe (light mode / dark mode)

| Layer | Light mode | Dark mode |
| --- | --- | --- |
| Fill | white 58% | rgb(40 40 44) 52% |
| Backdrop | blur 22 px + saturate 180% | same |
| Sheen (top → 55% down) | white 28% → 0 | white 7% → 0 |
| Top rim (1 px inner line) | white 75% | white 22% |
| Bottom bounce (1 px inner line) | white 6% | white 6% |
| Outer hairline | black 8% | white 8% |
| Shadow | 0 8 24 black 12% + 0 1 2 black 8% | 0 8 28 black 45% + 0 1 2 black 40% |

Light always comes from above. Shadows fall straight down and are soft and short. These are tuned starting values, not Apple specifications.

## 6. Shape, spacing and type

- **Shapes:** capsule (pill) for buttons, chips, tab bars and toolbars; circle for icon-only buttons; rounded rectangles for panels. Radius scale 8 / 12 / 16 / 22 / 28 / pill. **Concentric corners:** inner radius = outer radius − padding.
- **Targets:** at least 44 px. Icon buttons 44 px, cluster actions 48 px, a floating primary 56 px.
- **Spacing:** 4/8 rhythm. Controls float **inset** from the edges (about 16 px on mobile, 24 px or more on desktop and print) rather than touching them.
- **Type:** SF Pro / -apple-system, falling back to Inter (Latin) and Noto Sans Thai (Thai). Semibold or Bold on glass, never Light. Titles tight (letter-spacing −0.4 px at 34 px), uppercase kickers at 11-13 px with +0.12 em tracking.
- **Icons:** SF Symbols (Apple) or a matching rounded set (Lucide, Phosphor). Filled icons for selected states.

## 7. Motion

- Pressed: scale to 0.96 and brighten slightly. Release: spring back (`cubic-bezier(0.34, 1.36, 0.64, 1)`, about 380 ms).
- Expand and collapse: related controls grow out of one anchor button and merge back into it. Content fades, glass morphs.
- Glass comes to rest. No looping shimmer, no rotating highlights.
- Reduced motion: replace movement with a cross-fade.

## 8. Recipes

### 8.1 Web / web app (tested in Chrome, light and dark)

Use the CSS below as a token file. Mark up glass elements as `.lg-glass` (+ `.lg-glass--panel`, `.lg-glass--clear`), one primary action as `.lg-prominent`, buttons as `.lg-btn`. Put `.lg-on-light` / `.lg-on-dark` on glass whose background doesn't match the theme. Testing showed this is essential: dark glass over light artwork turns muddy.

```css
/* Liquid Glass style — portable CSS tokens and recipes (v1, 2026-12-03)
   Glass belongs to the floating control layer only. Content stays flat. */

:root {
  /* Shape: capsule for controls, concentric radii for panels */
  --lg-r-xs: 8px; --lg-r-sm: 12px; --lg-r-md: 16px; --lg-r-lg: 22px; --lg-r-xl: 28px; --lg-r-pill: 999px;
  --lg-space: 8px;                      /* 4/8 rhythm */
  --lg-target: 44px;                    /* minimum hit target */

  /* Type */
  --lg-font: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Inter", "Noto Sans Thai", system-ui, sans-serif;

  /* Accent (Apple system blue) and status, light */
  --lg-accent: rgb(0 136 255);
  --lg-good: rgb(52 199 89); --lg-warn: rgb(255 141 40); --lg-bad: rgb(255 56 60);

  /* Content layer (flat) */
  --lg-bg: rgb(242 242 247);
  --lg-surface: rgb(255 255 255);
  --lg-ink: rgb(0 0 0 / 0.88);
  --lg-ink-2: rgb(60 60 67 / 0.62);
  --lg-separator: rgb(60 60 67 / 0.18);

  /* Glass: regular (legible) */
  --lg-glass-fill: rgb(255 255 255 / 0.58);
  --lg-glass-blur: 22px;
  --lg-glass-sat: 180%;
  --lg-glass-rim: rgb(255 255 255 / 0.75);    /* top specular edge */
  --lg-glass-sheen: rgb(255 255 255 / 0.28);  /* soft top-down light across the surface */
  --lg-glass-edge: rgb(0 0 0 / 0.08);         /* outer hairline for definition */
  --lg-glass-shadow: 0 8px 24px rgb(0 0 0 / 0.12), 0 1px 2px rgb(0 0 0 / 0.08);
  /* Glass: clear (over media only) */
  --lg-clear-fill: rgb(255 255 255 / 0.16);
  --lg-clear-blur: 10px;
  --lg-dim: rgb(0 0 0 / 0.35);                /* dimming layer under clear glass on bright media */

  --lg-ease: cubic-bezier(0.34, 1.36, 0.64, 1); /* bouncy settle */
  --lg-dur: 380ms;
}

@media (prefers-color-scheme: dark) {
  :root {
    --lg-accent: rgb(0 145 255);
    --lg-good: rgb(48 209 88); --lg-warn: rgb(255 146 48); --lg-bad: rgb(255 66 69);
    --lg-bg: rgb(0 0 0);
    --lg-surface: rgb(28 28 30);
    --lg-ink: rgb(255 255 255 / 0.92);
    --lg-ink-2: rgb(235 235 245 / 0.6);
    --lg-separator: rgb(84 84 88 / 0.6);
    --lg-glass-fill: rgb(40 40 44 / 0.52);
    --lg-glass-rim: rgb(255 255 255 / 0.22);
    --lg-glass-sheen: rgb(255 255 255 / 0.07);
    --lg-glass-edge: rgb(255 255 255 / 0.08);
    --lg-glass-shadow: 0 8px 28px rgb(0 0 0 / 0.45), 0 1px 2px rgb(0 0 0 / 0.4);
    --lg-clear-fill: rgb(255 255 255 / 0.08);
  }
}

/* ---- Recipes ---- */
.lg-glass {                     /* regular glass: bars, menus, sheets, buttons */
  background:
    linear-gradient(180deg, var(--lg-glass-sheen) 0%, transparent 55%), /* soft key light from above */
    var(--lg-glass-fill);
  -webkit-backdrop-filter: blur(var(--lg-glass-blur)) saturate(var(--lg-glass-sat));
  backdrop-filter: blur(var(--lg-glass-blur)) saturate(var(--lg-glass-sat));
  border: 1px solid var(--lg-glass-edge);
  box-shadow: inset 0 1px 0 var(--lg-glass-rim),       /* key light catching the top edge */
              inset 0 -1px 0 rgb(255 255 255 / 0.06), /* faint bounce light at the bottom */
              var(--lg-glass-shadow);
  border-radius: var(--lg-r-pill);
  color: var(--lg-ink);
}
/* Glass follows the content beneath it, not the app theme.
   Put .lg-on-light on glass that sits over bright content (photos, light covers),
   .lg-on-dark over dark content. Without either, glass follows the colour scheme. */
.lg-on-light { --lg-glass-fill: rgb(255 255 255 / 0.58); --lg-glass-rim: rgb(255 255 255 / 0.75);
  --lg-glass-sheen: rgb(255 255 255 / 0.28); --lg-glass-edge: rgb(0 0 0 / 0.08);
  --lg-ink: rgb(0 0 0 / 0.88); --lg-ink-2: rgb(60 60 67 / 0.62);
  --lg-glass-shadow: 0 8px 24px rgb(0 0 0 / 0.12), 0 1px 2px rgb(0 0 0 / 0.08); }
.lg-on-dark { --lg-glass-fill: rgb(40 40 44 / 0.52); --lg-glass-rim: rgb(255 255 255 / 0.22);
  --lg-glass-sheen: rgb(255 255 255 / 0.07); --lg-glass-edge: rgb(255 255 255 / 0.08);
  --lg-ink: rgb(255 255 255 / 0.92); --lg-ink-2: rgb(235 235 245 / 0.6);
  --lg-glass-shadow: 0 8px 28px rgb(0 0 0 / 0.45), 0 1px 2px rgb(0 0 0 / 0.4); }

.lg-glass--clear {              /* clear glass: small controls over photos/video */
  background: var(--lg-clear-fill);
  -webkit-backdrop-filter: blur(var(--lg-clear-blur)) saturate(160%);
  backdrop-filter: blur(var(--lg-clear-blur)) saturate(160%);
  color: #fff;
}
.lg-glass--panel { border-radius: var(--lg-r-xl); }  /* sheets, sidebars, popovers */
.lg-prominent {                 /* tinted glass: ONE primary action per view */
  background: var(--lg-accent);
  color: #fff;
  border: 1px solid rgb(255 255 255 / 0.18);
  box-shadow: inset 0 1px 0 rgb(255 255 255 / 0.35), 0 6px 18px color-mix(in srgb, var(--lg-accent) 35%, transparent);
  border-radius: var(--lg-r-pill);
}
.lg-btn {
  min-height: var(--lg-target); min-width: var(--lg-target);
  padding: 0 18px; display: inline-flex; align-items: center; justify-content: center; gap: 6px;
  font: 600 15px/1 var(--lg-font); cursor: pointer;
  transition: transform var(--lg-dur) var(--lg-ease), filter 200ms;
}
.lg-btn:active { transform: scale(0.96); filter: brightness(1.06); }
.lg-btn--icon { padding: 0; width: var(--lg-target); }
.lg-dim { position: absolute; inset: 0; background: var(--lg-dim); pointer-events: none; }

/* Scroll edge effect: fade content under a floating bar instead of a solid strip */
.lg-edge-top { -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 72px); mask-image: linear-gradient(to bottom, transparent 0, #000 72px); }

/* ---- Accessibility fallbacks ---- */
@media (prefers-reduced-transparency: reduce) {
  .lg-glass, .lg-glass--clear { background: var(--lg-surface); -webkit-backdrop-filter: none; backdrop-filter: none; }
}
@media (prefers-contrast: more) {
  .lg-glass { background: var(--lg-surface); border: 1.5px solid var(--lg-ink); }
}
@media (prefers-reduced-motion: reduce) {
  .lg-btn { transition: none; }
}
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  .lg-glass { background: var(--lg-surface); }
  .lg-glass--clear { background: rgb(0 0 0 / 0.55); }
}
```

Notes:
- `backdrop-filter` blurs only what is *behind* the element in the same page. Glass over plain white gives a frosted white panel, which is correct. The effect needs colour behind it.
- Safari needs the `-webkit-` prefix (included). Firefox supports `backdrop-filter` since v103.
- Keep the number of glass elements on screen small: each one costs GPU time.
- In React with Tailwind, Base UI or Kumo, map these variables to theme tokens instead of copying classes. The values carry over.
- If the project is React 19 + Tailwind v4 and the user wants real refraction or morphing controls, see 8.5 before hand-building motion.

### 8.2 SVG: infographics, posters, report covers, print (tested in Chrome and rsvg-convert)

Print and PDF have no backdrop blur, so build the glass from the artwork itself: define the background once, then draw a **blurred, more saturated copy of it clipped to the panel**, and add fill, sheen and rim on top.

```svg
<defs>
  <g id="art"> …background circles / photo… </g>
  <filter id="soft"><feGaussianBlur stdDeviation="70"/></filter>          <!-- ambient field -->
  <filter id="frost" x="0" y="0" width="100%" height="100%">
    <feGaussianBlur stdDeviation="16"/><feColorMatrix type="saturate" values="1.6"/></filter>
  <clipPath id="panel"><rect x="120" y="150" width="560" height="220" rx="28"/></clipPath>
  <linearGradient id="sheen" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".5" stop-color="#fff" stop-opacity=".15"/>
    <stop offset="1" stop-color="#fff" stop-opacity=".5"/></linearGradient>
  <filter id="shadow"><feDropShadow dx="0" dy="14" stdDeviation="18" flood-color="#1b1446" flood-opacity=".18"/></filter>
</defs>
<g filter="url(#soft)"><use href="#art"/></g>                                       <!-- background -->
<rect … rx="28" fill="#fff" fill-opacity=".01" filter="url(#shadow)"/>             <!-- shadow -->
<g clip-path="url(#panel)"><g filter="url(#frost)"><g filter="url(#soft)"><use href="#art"/></g></g></g> <!-- lensing -->
<rect … rx="28" fill="#fff" fill-opacity=".52"/>                                    <!-- fill -->
<rect … rx="28" fill="url(#sheen)"/>                                                <!-- key light -->
<rect x+0.75 … rx="27.25" fill="none" stroke="url(#rim)" stroke-width="1.5"/>      <!-- rim -->
<!-- then text: #000 at 88%, secondary #3c3c43 at 70-75%, bold headline -->
```

For export to PDF or print, rasterise glass areas at 300 dpi if the RIP or PDF viewer drops filters. Keep body pages flat (no glass) so they print cleanly.

### 8.3 Design tools (Figma, Illustrator, Affinity, Canva, PowerPoint/Keynote)

Layer stack for one glass panel, top to bottom:
1. Content: text and icons (bold, high contrast)
2. Rim: 1-1.5 px inside stroke, vertical gradient white 95% → 15% → 50%
3. Sheen: rectangle fill, vertical gradient white 28-45% → 0% at 55%
4. Fill: white 52-58% (light) / charcoal 52% (dark)
5. Lensing: Figma "Background blur" 20-24 (or Glass effect where available). Elsewhere, put a blurred, saturated copy of the background image inside a mask of the panel shape
6. Shadow: y 8-14, blur 24-36, black 12-18%

In PowerPoint or Keynote without background blur, place a pre-blurred copy of the slide background, cropped to the panel, under a 55% white rounded rectangle.

### 8.4 Native Apple (SwiftUI)

Use the real material: `.glassEffect()` (regular), `.glassEffect(.clear)`, `.buttonStyle(.glass)` / `.glassProminent`, `GlassEffectContainer(spacing:)` + `glassEffectID` for morphing, and system bars, tab bars and sheets, which become glass automatically. Don't imitate glass with custom blur on Apple platforms.

### 8.5 React with real refraction (optional engine: Liquid Glass UI)

[bilalgursen/liquid-glass](https://github.com/bilalgursen/liquid-glass) (MIT) is a set of React controls drawn by a WebGL2 lens with spring physics: real bending at the edges, droplet merge/split, sliding tab lens. Use it only when **all** of these hold; otherwise stay with 8.1.

- The deliverable is a live React app (not slides, print, SVG, static HTML, Vue/Svelte or native Apple).
- The stack is React 19 + Tailwind CSS v4 + an `@/` alias, and the user accepts `@ui-sdk/*` beta dependencies for most components (Button, ActionButton, Card, SlideToConfirm and Badge have none).
- The user wants motion and refraction, not just the look. For a frosted bar or panel, 8.1 is lighter and fully controllable.

How to use it:
- Install the real files: `npx shadcn@4.24.1 add https://liquidglass.onemorethink.dev/r/<item>.json`, or install the kit's own agent skill (`npx skills add bilalgursen/liquid-glass`), which holds the component picker and every prop. Don't rewrite its shader or edit its files; style through props, `className` and `--glass-tint`.
- This skill still decides **where** glass goes and how much: the layer model (section 2), one tinted action, no glass on content, and the medium table (section 9) all apply to the kit's components. A screen built only from glass controls breaks section 2.
- Mixing: use the kit for the interactive controls and 8.1 tokens for static chrome (nav bar, sidebar), with the same light/dark rule so they match.

Known limits to plan around:
- Its clear glass samples the page by repainting the DOM into a canvas: no box-shadows, masks, conic gradients, rotation or `::before/::after`, and cross-origin images or video without CORS are left out of the refraction. Put clear glass over same-origin imagery or simple backgrounds.
- It handles no WebGL2 (CSS fallback) and `prefers-reduced-motion`, but not `prefers-reduced-transparency` or `prefers-contrast`. Add those yourself (opaque surface, 1.5 px border, as in 8.1) and still check 4.5:1 contrast at the worst point.
- One maintainer, fast-moving; pin the versions the installer adds. Every glass surface costs GPU time: keep the count low and test on an older phone.

## 9. Applying it to each medium

| Medium | Where the glass goes | Where it never goes |
| --- | --- | --- |
| Website / landing | Floating nav bar, hero CTA cluster, cookie or consent sheet, a callout over the hero image | Article body, cards in a grid, footer |
| Web app / software | Toolbar, sidebar, command palette, popovers, sheets, floating action button | Tables, editors, canvases, lists |
| Mobile app | Tab bar, top controls, search button, bottom sheets | Feed items, list rows |
| Slides | Title-slide panel over an ambient background, one callout per slide over an image | Body text, charts, tables |
| Poster / social | One headline or CTA panel over the key visual, a chip for date or venue | The whole layout, small text |
| Infographic | The key-number panel, a legend chip floating over a map or photo | Charts, data marks, axes |
| Report / document | Cover title panel and kicker chip, section-opener pages | Body pages, tables, figures (keep them flat and printable) |
| Dashboard | Filter bar, top navigation, detail popovers | KPI tiles and charts (use flat surfaces) |

### Common calls
- **Which action gets the tint?** The single action the view exists for (on a landing page, the hero's main call to action). Secondary calls to action, such as one in the nav, stay neutral glass or a plain link.
- **Cards are content.** Product, article and feature cards use a flat surface (or a standard frosted material), not Liquid Glass, even when they sit on a colourful page.
- **Phone-width navigation:** collapse the nav to one capsule with the logo and a menu button. The menu opens as a glass sheet or popover. On app-like sites, move the main sections to a floating bottom tab bar.
- **Background brightness:** glass reads best over a background that is clearly light or clearly dark. Mid-tone, murky backgrounds (dark brown, khaki) make any glass look muddy. Brighten or deepen the colour fields, and pair them with `.lg-on-light` or `.lg-on-dark`.
- **Warm or dark ambient backgrounds** are fine. Use the same rule: a few soft, saturated fields on a deep base, with dark glass on top.
- **Secondary text on tinted or coloured glass:** if the 60% secondary ink fails 4.5:1, raise it to 75-80% rather than adding a new colour.
- **Contrast targets:** 4.5:1 for normal text and 3:1 for large text (24 px and up, or 19 px bold and up), measured at the worst point under the glass.

## 10. Accessibility and fallbacks (required)

- **Reduced transparency** → opaque surface, same shape. **Increased contrast** → opaque surface plus a 1.5 px border in the text colour. **Reduced motion** → no scale or spring. All three are in the CSS.
- **No backdrop-filter support** → opaque fallback (in the CSS).
- Text contrast is at least 4.5:1 over the worst point beneath the glass. If it fails, switch clear → regular, add the 35% dim layer, or move the panel.
- Targets are at least 44 px (section 6). The accent colour means "interactive or primary" only, and green, orange and red mean status only. Never use colour as the only signal: pair it with an icon or a label.
- Performance: limit the number of glass elements on screen, avoid animating blur, and test on an older phone.

## 11. Do / don't

| Do | Don't |
| --- | --- |
| Glass only on floating controls and title panels | Glass on content, cards, tables or charts |
| One tinted primary action | Tint every button |
| Light glass over light content, dark over dark | Follow the theme blindly (muddy grey glass) |
| Colourful, soft ambient backgrounds behind glass | Glass over flat white and calling it "glass" |
| Capsules and concentric corners | Mix sharp and round corners |
| Bold text on glass | Thin or light weights on glass |
| Glass comes to rest | Looping shimmer, rotating light |
| One glass layer | Glass on glass |

## 12. Quick verification

Render the design and look at it, in light, dark and greyscale, at phone width and desktop width (for print, as a PDF). Check: text contrast at the brightest spot, glass legible over the busiest content, exactly one tinted action, no glass in the content layer, and the fallbacks work (toggle reduced transparency and contrast in the OS or browser devtools).
