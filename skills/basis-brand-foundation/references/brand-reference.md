# Basis Brand Reference (2026 Brand Guidelines)

Contents: Color, Typography, Logo, B-Hex, Voice, Mission and Vision, Founding Principles, Gaps

For color roles, gradients, buttons, and imagery, see `color-roles-gradients-imagery.md`.

## Color

Main colors

| Name | Hex |
|---|---|
| Basis Blue | `#0158FF` |
| Ultra Violet | `#C700FF` |
| Crimson Red | `#E8341B` |

Each main color has tints at 100, 80, 60, 40, and 20 percent. Calculate a tint by mixing the color with white at that percentage.

Supporting colors

| Name | Hex |
|---|---|
| Light Blue | `#E6EEFF` |
| Grey | `#F0F0F0` |
| Dark Anchor | `#292521` |
| Black | `#000514` |

CSS tokens:

```css
:root {
  --basis-blue: #0158FF;
  --ultra-violet: #C700FF;
  --crimson-red: #E8341B;
  --light-blue: #E6EEFF;
  --grey: #F0F0F0;
  --dark-anchor: #292521;
  --black: #000514;
}
```

## Typography

Two families, chosen by where the work will live.

| Situation | Family | Headline | Label | Body |
|---|---|---|---|---|
| Website and marketing collateral | Inter | Semibold | Semibold, uppercase | Regular |
| Editable collateral (Word, PowerPoint, files others will edit) | Franklin Gothic | Medium | Medium, uppercase | Book |

- Inter files are bundled in `assets/fonts/` (Inter 24pt Regular and SemiBold). The guidelines point to the free Google Fonts download for Inter.
- Franklin Gothic is not bundled. It is expected to be installed on the user's machine (it ships with Microsoft Office). If it is missing, tell the user instead of swapping in another font silently.
- Sample headline from the guidelines: "Bold. Robust. Declarative."
- The guidelines give no type sizes, line heights, or letter spacing. Pick sensible values and say so.

HTML/CSS pattern for Inter:

```css
@font-face { font-family: "Inter"; font-weight: 400; src: url("fonts/Inter_24pt-Regular.ttf"); }
@font-face { font-family: "Inter"; font-weight: 600; src: url("fonts/Inter_24pt-SemiBold.ttf"); }
h1, h2, h3 { font-weight: 600; }
body { font-weight: 400; }
.label { font-weight: 600; text-transform: uppercase; }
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

The guidelines are silent on gradient angles and positions, photography of people, layout and grid, type sizes, color proportions and pairings, contrast, icons, charts, co-branding, taglines, and legal use of the registered mark. Do not invent rules. State the gap and recommend confirming with the brand design team.
