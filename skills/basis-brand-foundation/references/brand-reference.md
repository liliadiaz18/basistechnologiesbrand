# Basis Brand Reference (2026 Brand Guidelines)

Contents: Color, Typography, Logo, B-Hex, Voice, Mission and Vision, Founding Principles, Gaps

For color roles, gradients, buttons, and imagery, see `color-roles-gradients-imagery.md`. For the full Figma design system (every scale step, type scale, spacing, radii, grid, shadows, components), see `website-design-system.md`.

The Figma file "Basis Website Design System" is the source of truth. Where it differs from the 2026 guideline PDFs, Figma wins for all materials (Lilia, December 2026). This file already reflects that.

## Color

Main colors

| Name | Hex |
|---|---|
| Basis Blue | `#0158FF` |
| Ultra Violet | `#C700FF` |
| Crimson Red | `#E8341B` |

Each main color has a 50 to 900 scale, with the brand color at 500. Steps 400, 300, 200, and 100 are the 80, 60, 40, and 20 percent tints. All steps are in `website-design-system.md`.

Supporting colors

| Name | Hex |
|---|---|
| BlueBlack | `#0A0D10` (headlines, body text, nav, footer; never a background) |
| Marigold | `#FFBF3D` (supporting accent, warning) |
| Light Blue | `#E6EEFF` (Blue/50) |
| Lightest grey | `#EEEEEE` (alternate background) |

Also approved: the neutrals (`#FFFFFF`, `#EEEEEE`, `#CCCCCC`, `#AAAAAA`, `#666666`, `#444444`, `#222222`, `#000000`) and the success, warning, error, and info colors. Retired: Black `#000514`, Dark Anchor `#292521`, and Grey `#F0F0F0`. Replace them with BlueBlack and Lightest grey.

CSS tokens:

```css
:root {
  --basis-blue: #0158FF;
  --ultra-violet: #C700FF;
  --crimson-red: #E8341B;
  --light-blue: #E6EEFF;
  --grey: #EEEEEE;
  --blueblack: #0A0D10;
  --marigold: #FFBF3D;
}
```

## Typography

One family for everything: web, marketing, PowerPoint, Word, and any file others will edit. Franklin Gothic is no longer used (Lilia, December 2026).

| Family | Headline | Label | Body |
|---|---|---|---|
| Inter (H1 in Inter Tight) | Semi Bold Display to H3, Medium H4 to H6 | Tagline: Semi Bold, uppercase, 10% letter spacing | Regular |

- Fonts are bundled in `assets/fonts/`: Inter 24pt (`Inter_24pt-*.ttf`) and Inter Tight (`InterTight-*.ttf`), each in Light, Regular, Medium, SemiBold, Bold, and ExtraBold, with their OFL licenses.
- In PowerPoint and Word, the bundled files show as **Inter 24pt** (with Medium, SemiBold, and other weights as separate entries such as Inter 24pt SemiBold) and **Inter Tight** (Inter Tight SemiBold for titles). They are not part of Microsoft Office, so tell the user to install them from `assets/fonts/` and to share finished files as PDF or with fonts embedded. Never swap in another font silently.
- Sample headline from the guidelines: "Bold. Robust. Declarative."
- For Inter work, use the Figma type scale in `website-design-system.md` (Display 96, H1 64, H2 48, H3 40, H4 32, H5 24, H6 20, body 20/18/16/14/12 px). Headings are sentence case. For slides, convert on a 1280 x 720 px frame at 0.75 pt per px (the `basis-deck` skill has the full table: titles 36pt Inter Tight SemiBold, body 15pt Inter 24pt, taglines 12pt SemiBold). For Word, use the same 0.75 factor.

HTML/CSS pattern for Inter:

```css
@font-face { font-family: "Inter"; font-weight: 300; src: url("fonts/Inter_24pt-Light.ttf"); }
@font-face { font-family: "Inter"; font-weight: 400; src: url("fonts/Inter_24pt-Regular.ttf"); }
@font-face { font-family: "Inter"; font-weight: 500; src: url("fonts/Inter_24pt-Medium.ttf"); }
@font-face { font-family: "Inter"; font-weight: 600; src: url("fonts/Inter_24pt-SemiBold.ttf"); }
@font-face { font-family: "Inter"; font-weight: 700; src: url("fonts/Inter_24pt-Bold.ttf"); }
@font-face { font-family: "Inter"; font-weight: 800; src: url("fonts/Inter_24pt-ExtraBold.ttf"); }
@font-face { font-family: "Inter Tight"; font-weight: 600; src: url("fonts/InterTight-SemiBold.ttf"); }
h1 { font-family: "Inter Tight", "Inter", sans-serif; font-weight: 600; }
h2, h3 { font-weight: 600; }
h4, h5, h6 { font-weight: 500; }
body { font-weight: 400; }
.label { font-weight: 600; text-transform: uppercase; letter-spacing: 0.1em; }
```

## Logo (wordmark)

- All white over a dark photo or background (shown on Basis Blue, the violet to red gradient, and a dark photo).
- All black over a light photo or background (shown on white, a light blue gradient, and a light image).
- Minimum width: 0.78 inch.
- Minimum clear space around the logo: 0.075 inch.
- Do not modify, skew, stretch, or italicize the logo.
- Do not pair capital letters with the logo. The guidelines show a line of capital-letter text such as "NUMBER ONE DSP" placed above or below the logo as wrong.
- Do not recolor to brand colors. Only white or black.
- Over gradients and imagery, choose white or black by how dark the area under the logo is.
- The full logo library is on the Intranet in the Branding & Design section.

## B-Hex

- The hexagon B may be used sparingly as an alternate to the full Basis logo.
- Two forms: solid and outline.
- Over a light photo or background it is all black. Over a dark background it is all white.
- Do not change the color (blue and violet versions are shown as wrong).
- Do not modify or skew it, and do not add effects such as offsets or outlines.
- Do not use it in close proximity to the full Basis logo.

## Voice

Two voices, chosen by topic.

Employee Brand voice: use for anything about Basis employees and workplace culture, benefits, recruiting and talent, and development (HR).

| Is | Is not |
|---|---|
| Friendly | Informal |
| Impactful | Lazy |
| Dynamic | Stagnant |
| Modern | Corporate |

Example: "We are a team of disruptors, challengers, and thought leaders. Learn more about how we're reshaping an industry and changing the meaning of company culture..."

Business Brand voice: use for Basis, Basis software, service offerings, Basis educational courses, customer marketing, news, PR, and all long or short-form content.

| Is | Is not |
|---|---|
| Intelligent | Pretentious |
| Confident | Ordinary |
| Pioneering | Reactive |
| Experienced | Arrogant |

Example: "Comprehensive. Automated. Intelligent. Meet Basis."

If a piece mixes both topics, lead with the voice that matches the audience and note the choice.

Brand copy sample from the Typography page: "It doesn't matter what your story is. Your stories are what pushed us to make something better. We're making it to improve how we work, day in and day out. To move this industry forward. For all of us."

## Mission and Vision

Vision: To create the most comprehensive automation, intelligence and trading platform that improves the lives of customers and drives optimal outcomes and performance for marketing enterprises.

Mission: To become the global industry standard automation and intelligence platform measured in gross volume transacted with the highest customer satisfaction ratings.

## 11 Founding Principles

1. Self-Improvement: Lasting happiness comes from continuous personal growth. Invest in team growth while each person takes responsibility for their own development and well-being.
2. Do the Right Thing: Guided by moral compasses. Never compromise integrity. High ethical standards.
3. Cultivate Raving Fans: Create raving fans of customers and of each other through constant commitment to service, happiness, and satisfaction.
4. Embrace Change: Change is the only constant. Not evolving means falling behind. No two years look the same at Basis.
5. Uniqueness is Powerful: An inclusive workplace diverse in thought, perspective, and culture. Better together.
6. Believe Impact is Possible: Create lasting, positive impact in the communities and industries where Basis operates. Limited only by imagination and effort.
7. Humility: There is no individual success. Be magnanimous in victory, acknowledge those who helped, check egos at the door.
8. Support Each Other: Build an encouraging, caring, supportive environment and help team members.
9. Work Ethic Wins: Intelligence needs incredible effort. Teams willing to go the extra mile and be held accountable realize their visions.
10. Breathe: Work hard, but keep life in perspective. Stillness and breath support lasting success.
11. Choose Positivity: Build a high-performing, positive culture. Drama, negativity, and gossip are not tolerated. Handle issues proactively and candidly with good intentions.

These are condensed summaries for quick use. For exact wording in published material, use `guidelines/founding-principles.md` in the brand repo (liliadiaz18/basistechnologiesbrand).

## Gaps

Gradient angles, web type sizes, spacing, radii, and web grids are now set by the Figma file (`website-design-system.md`). The guidelines are still silent on photography of people, slide and print grids, slide type sizes, color proportions and pairings, contrast, icons, charts, co-branding, taglines, and legal use of the registered mark. Do not invent rules. State the gap and recommend confirming with Lilia (Brand Design).
