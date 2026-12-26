---
name: Tangguo Candy Studio
description: Warm, rounded, hand-made personal showcase for Tangguo的Blog — cream paper, candy-warm orange, berry and mint pastel note cards.
version: alpha
colors:
  primary: "#C2410C"
  primary-hover: "#A3370A"
  on-primary: "#FFF9F3"
  paper: "#FFF8F0"
  paper-2: "#FFF1E3"
  surface: "#FFFFFF"
  surface-2: "#FFFBF7"
  ink: "#2B1C16"
  ink-2: "#684F44"
  ink-3: "#775E53"
  orange: "#B4431D"
  mint: "#0D7863"
  berry: "#AA315B"
  sky: "#1A6A9E"
  honey: "#875607"
  peach-soft: "#FFEADB"
  mint-soft: "#DEF5EB"
  honey-soft: "#FFF0C8"
  berry-soft: "#FFE3EB"
  sky-soft: "#DFF0FD"
  live: "#0C6B46"
  dark-paper: "#161015"
  dark-surface: "#241920"
  dark-ink: "#FFF2E8"
  dark-ink-2: "#D8C1B4"
  dark-primary: "#FF8E63"
  dark-primary-hover: "#FFA784"
  dark-on-primary: "#2B130A"
typography:
  display:
    fontFamily: '"SF Pro Display", "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 6.35rem
    fontWeight: 850
    lineHeight: 0.98
    letterSpacing: -0.045em
  hero-greeting:
    fontFamily: '"Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 1.8rem
    fontWeight: 750
    lineHeight: 1.3
    letterSpacing: -0.005em
  heading:
    fontFamily: '"SF Pro Display", "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 2.6rem
    fontWeight: 850
    lineHeight: 1.15
    letterSpacing: -0.035em
  card-title:
    fontFamily: '"SF Pro Display", "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 1.56rem
    fontWeight: 850
    lineHeight: 1.28
    letterSpacing: -0.025em
  lede:
    fontFamily: '"Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 1.14rem
    fontWeight: 400
    lineHeight: 1.9
    letterSpacing: 0em
  body:
    fontFamily: '"Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.65
    letterSpacing: 0em
  body-small:
    fontFamily: '"Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 0.95rem
    fontWeight: 400
    lineHeight: 1.75
    letterSpacing: 0em
  label:
    fontFamily: '"Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 0.90625rem
    fontWeight: 750
    lineHeight: 1.2
    letterSpacing: 0.01em
  kicker:
    fontFamily: '"Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif'
    fontSize: 0.78125rem
    fontWeight: 800
    lineHeight: 1.2
    letterSpacing: 0.16em
rounded:
  xs: 8px
  sm: 13px
  md: 18px
  lg: 24px
  xl: 30px
  2xl: 36px
  pill: 999px
spacing:
  2xs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 56px
  3xl: 92px
motion:
  feedback:
    duration: 220ms
    delay: 0ms
    timingFunction: cubic-bezier(0.22, 0.61, 0.36, 1)
  hover-lift:
    duration: 300ms
    delay: 0ms
    timingFunction: cubic-bezier(0.22, 0.61, 0.36, 1)
  ambient-float:
    duration: 7000ms
    delay: 0ms
    timingFunction: ease-in-out
  twinkle:
    duration: 3400ms
    delay: 0ms
    timingFunction: ease-in-out
  candy-sway:
    duration: 5600ms
    delay: 0ms
    timingFunction: ease-in-out
  honey-sway:
    duration: 6400ms
    delay: 0ms
    timingFunction: ease-in-out
  gem-glint:
    duration: 4800ms
    delay: 0ms
    timingFunction: ease-in-out
  bubble-float:
    duration: 4600ms
    delay: 0ms
    timingFunction: ease-in-out
  parallax:
    duration: 280ms
    delay: 0ms
    timingFunction: cubic-bezier(0.22, 0.61, 0.36, 1)
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 20px"
    height: 44px
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
    textColor: "{colors.on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 20px"
    height: 44px
  button-ghost:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 20px"
    height: 44px
  button-ghost-hover:
    backgroundColor: "{colors.surface-2}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 20px"
    height: 44px
  button-primary-dark:
    backgroundColor: "{colors.dark-primary}"
    textColor: "{colors.dark-on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 20px"
    height: 44px
  button-primary-dark-hover:
    backgroundColor: "{colors.dark-primary-hover}"
    textColor: "{colors.dark-on-primary}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 20px"
    height: 44px
  quick-link:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "0 17px"
    height: 46px
  project-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  project-card-dark:
    backgroundColor: "{colors.dark-surface}"
    textColor: "{colors.dark-ink}"
    typography: "{typography.body}"
    rounded: "{rounded.xl}"
    padding: "{spacing.xl}"
  note-card:
    backgroundColor: "{colors.peach-soft}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  note-card-berry:
    backgroundColor: "{colors.berry-soft}"
    textColor: "{colors.berry}"
    typography: "{typography.body}"
    rounded: "{rounded.lg}"
    padding: "{spacing.xl}"
  card-summary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink-2}"
    typography: "{typography.body-small}"
    rounded: "{rounded.md}"
    padding: "{spacing.md}"
  footer:
    backgroundColor: "{colors.paper-2}"
    textColor: "{colors.ink-3}"
    typography: "{typography.body-small}"
    padding: "{spacing.lg}"
  page-dark:
    backgroundColor: "{colors.dark-paper}"
    textColor: "{colors.dark-ink-2}"
    typography: "{typography.body}"
    padding: "{spacing.lg}"
  game-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.body-small}"
    rounded: "{rounded.md}"
    padding: "{spacing.sm}"
  game-group-sky:
    backgroundColor: "{colors.sky-soft}"
    textColor: "{colors.sky}"
    typography: "{typography.label}"
    rounded: "{rounded.lg}"
    padding: "{spacing.lg}"
  kicker-orange:
    backgroundColor: "{colors.peach-soft}"
    textColor: "{colors.orange}"
    typography: "{typography.kicker}"
    rounded: "{rounded.pill}"
    padding: "4px 10px"
  badge-mint:
    backgroundColor: "{colors.mint-soft}"
    textColor: "{colors.mint}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "5px 11px"
  badge-live:
    backgroundColor: "{colors.mint-soft}"
    textColor: "{colors.live}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "5px 11px"
  badge-self:
    backgroundColor: "{colors.honey-soft}"
    textColor: "{colors.honey}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: "5px 11px"
  section-heading:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.heading}"
    padding: "0"
  display-title:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.display}"
    padding: "0"
---

## Overview

**Tangguo Candy Studio** turns a personal blog into a warm little studio: cream-paper ground, a hero anchored by a glossy soft-vinyl candy planet and a single rounded gradient mark, then content carried by real screenshots, pastel note cards and colored game tiles. The previous cold-blue news portal felt both empty and impersonal; this direction uses one big playful gesture per screen (the hero illustration and oversized wordmark) and lets rounded surfaces and honest content do the rest.

The direction fits the name **Tangguo (糖果)** and the site's actual voice: short, plain-spoken, a little playful. It is not a generic SaaS landing page: no purple-blue neon, no glass panels everywhere, no fabricated metrics. Light is primary; a deep warm-plum dark theme is a first-class peer, not an afterthought.

## Colors

- **Primary (#C2410C):** warm chili-orange used only for the main action, active accents and the hero full stop. Dark theme lifts it to #FF8E63 with dark text #2B130A on filled buttons.
- **Paper (#FFF8F0):** warm cream canvas with two soft radial glows (peach at upper right, berry at left); never pure white, so surfaces read as paper.
- **Surface (#FFFFFF):** raised white for project cards, quick links and game tiles; in dark theme #241920.
- **Ink (#2B1C16):** espresso-brown for reading text and headings; secondary #684F44 and tertiary #775E53 stay above 4.5:1 on paper/surface.
- **Pastel family:** orange #B4431D on #FFEADB, mint #0D7863 on #DEF5EB, berry #AA315B on #FFE3EB, sky #1A6A9E on #DFF0FD, honey #875607 on #FFF0C8. Each is the deep-text member of a soft-background pair; use them to separate categories, never as decoration without meaning.
- **Do not** put small orange text on white or peach without checking contrast — small labels use the deep member of each pair.

## Typography

- **Display:** system SF Pro Display / Segoe UI stack at 6.35rem, 850, tight -0.045em tracking. `Tangguo.` is the single oversized typographic moment; only the full stop wears primary orange.
- **Hero greeting:** 1.8rem / 750 in secondary ink above the display; it is the calm lead-in, not a second title.
- **Heading / card-title:** section titles at 2.6rem / 850 and card titles up to 1.56rem / 850, both with negative tracking for an inky, editorial-candy feel.
- **Body:** 1rem / 1.65; ledes 1.14rem / 1.9; summaries 0.95rem / 1.75. Keep paragraphs short; reading measure ≤ 29em in the hero and 40em in About.
- **Label / kicker:** bold sans labels for pills and buttons; numbered section kickers use 0.16em tracking and a soft colored capsule.
- Fonts are always system stacks (zero network fonts). Fallback order: SF Pro Display → Segoe UI → PingFang SC → Microsoft YaHei → sans-serif.

## Layout

- Max content width 1180px with 28px gutters (20px below 700px). Hero is a two-column 1.06fr / 0.94fr split from 900px up; copy left, approximate 560px art right.
- Major sections are separated by 92px of top space (70px on mobile) rather than boxes inside boxes; anchor offsets account for the 72px sticky header.
- **Projects:** 2-column grid of 24px gaps. Two large screenshot cards sit above two horizontal mini cards (190px pastel icon rail + text).
- **Games:** four grouped soft-tinted panels, each containing a 4-column grid of compact white tiles (2-column under 1040px, 1-column under 480px). Group sizes are multiples of four so no orphan tiles.
- **Notes:** 2×2 sticky-note cards, then single column under 700px. Cards may lean ±0.45° at rest and straighten on hover.
- **About:** one soft-gradient card with a rotated logo tile as avatar, copy, and fact chips. Footer is a single quiet row.

## Elevation & Depth

Layered but gentle: page paper → pastel group panels → white tiles/cards. Elevation is a tinted diffusion shadow (no hard black), e.g. project card `0 1px 2px rgba(82,43,20,.04), 0 16px 36px -22px rgba(120,62,28,.28)`; hover deepens and lifts 5px. Dark theme swaps to black diffusion. The hero illustration is the only element with an expressive drop-shadow: the planet/ring carries a warm 26px diffusion, floating candies a smaller 10px one, and a breathing peach glow sits behind the transparent cutout.

## Shapes

Rounded is the brand: logo tile 29/96 corner ratio; buttons and chips fully pill-shaped; project cards 30px; pastel note cards 24px; game tiles 18px; game icon wells and project mini icon tiles 13–14px. Tiny 8px rounding is reserved for focus outlines and inline accents. Avoid square corners on interactive surfaces.

## Motion & Micro-interaction

- Hover feedback uses `220ms cubic-bezier(.22,.61,.36,1)` and only on meaningful affordances: buttons rise 2px, pills/cards rise 3–5px with a slightly deeper shadow, arrows slide 2–4px.
- The hero illustration is a Qwen-Image soft-vinyl candy planet, matted into independent transparent layers: planet + ring bob ±10px and tilt ±0.7° over 7s; strawberry candy sways over 5.6s, honey cube over 6.4s, gold gem glints over 4.8s, mint bubble rises over 4.6s; seven sparkles twinkle and breathe between 0.8× and 1.12× on staggered 3.4s phases. Ambient motion is decorative only and stays small enough that text never competes with it.
- On fine-pointer devices, moving the pointer over the hero adds a tiny depth parallax (planet about ±1px, foreground candies and far stars up to ±7px) using the individual CSS `translate` property so keyframe `transform` is never interrupted; leaving the art eases everything home in 280ms. Touch and `hover: none` devices skip it.
- Theme toggle is instant via `data-theme` with tri-state (auto/light/dark) cycling. `prefers-reduced-motion: reduce` removes all animation, transitions and smooth scrolling, disables pointer parallax in JS, and unrotates note cards.

## Voice & Content Strategy

- First person, short, honest, slightly self-deprecating/fun: “这里放着我自己在用的小东西、写过的几篇小记，还有一堆摸鱼好去处。” No marketing superlatives, no fake counters.
- Sections are named like a person's desk: 做过的 / 累了就摸一会儿 / 随手写过的 / 关于本站. Notes are one paragraph, ≤300 Chinese characters, AI attribution stays visible.
- Facts only: Projects states are 已上线 / 已开源 / 本机自用 / 已归档; archived items carry no fake links. About shows only true counts derived at build time (since 2026-09-26, N projects, N game sites).

## Components

- **Quick links:** white pills with a 30px pastel icon well; 46px tall, 14.5px bold. At most five on the hero; they are real destinations (FocusDesk, CopyFeedback source, GitHub, #games, site source).
- **Project cards (big):** dark screenshot stage (318px) above a white body with status pill and index number, title, one-line summary, then one filled primary action plus ghost secondary. Hover lifts and gently scales the screenshot.
- **Project cards (mini):** same family, horizontal; a pastel gradient rail carries a custom inline SVG (theme colour swatches, a small whale). No external links for self-use/archived projects.
- **Game tiles:** grouped by category; icon emoji in a soft rounded well, bold name, muted one-line description, top-right arrow on hover. Entire tile is a safe external link.
- **Note cards:** pastel paper with faint radial highlight, small date and category pill, heavy title, one-sentence summary, colored “读这篇 →” affordance. Entire card is the link.
- **About card:** gradient paper with soft ring watermark, rotated logo tile, heading/copy and translucent fact chips.
- **Badges/status:** live status uses green-on-mint; self-use honey; archived neutral. Labels never rely on color alone (text always present).

## Do's and Don'ts

- **Do** keep the candy planet and logo as the only large gradient/graphics moment; everything else stays flat paper + white cards. The hero art lives in `media/hero/` as pre-matted WebP sprites; keep the warm apricot → tangerine → coral-berry palette and rounded toy finish when refreshing it.
- **Do** show real product screenshots in dark frames and ensure small warm-palette text passes WCAG AA on both themes.
- **Do** leave breathing room between sections and remove secondary explanatory filler before adding it.
- **Don't** reintroduce news-portal shells (ticker, weather, heatmap, counters, search, tabbed news, platform share rows) or fake social proof.
- **Don't** add external fonts, icon CDNs, animation libraries or extra purple-blue gradients.
- **Don't** over-round everything into pills: only actions, labels and badges are fully rounded; content cards use purposeful 24–36px radii.
