# Gaps and Open Questions

## What the guidelines do not cover

The 2026 guidelines are silent on these. Do not invent rules. Ask Lilia (Brand Design).

- Type sizes, line heights, and letter spacing outside the website (the website scale is in [Website Design System](website-design-system.md))
- Layout and grid outside the website (the website grid is in [Website Design System](website-design-system.md))
- Color proportions, pairings, and contrast thresholds
- Gradient angles and stop positions
- Photography of people
- Icons
- Charts and data visualization
- Co-branding and partner logos
- Taglines
- Legal use of the registered mark

## Open questions

- Which dark is the official CTA button color: `#292521` (written) or about `#0A0E11` (in the button mock)? The website Figma file uses BlueBlack `#0A0D10` for dark text and UI, which matches the mock.
- Are the three gradients limited to shape fills, and are there angle or stop-position rules?
- Is the glass and light imagery cleared for external use, or inspiration only?
- Are there approved overlays or scrims for text over imagery? (The faded-corner background in [Design Direction](design-direction.md) keeps text off imagery. This question only matters for text directly on an image.)
- Are higher-resolution versions of `glass-hexagon-grid` and `glass-sphere` available?

### Website design system (Figma) and the brand guidelines

The [Website Design System](website-design-system.md) from Figma differs from the brand guidelines on these points. For now, website work follows Figma and everything else follows the guidelines.

- **Corner radius.** Figma uses a 4, 8, 16, 24 px scale with nesting. The guidelines say 10pt on every box. Should the 10pt rule stay for slides, documents, and print only?
- **Dark color.** Figma uses BlueBlack `#0A0D10`. The guidelines use Black `#000514` and Dark Anchor `#292521`. Is BlueBlack a new official color, or should the website move to Black and Dark Anchor?
- **Marigold `#FFBF3D`.** In Figma as a secondary color and the warning status color. It is not in the brand palette. Is it approved outside the website?
- **Extended scales, neutrals, and status colors.** Figma has 50 to 900 scales (including 600 to 900 shades), eight neutrals, and success, warning, error, and info colors. Are these approved outside the website?
- **Primary button.** Figma: Basis Blue, 8 px corners, Inter Medium, no shadow. Guidelines: Blue or dark, 10pt corners, soft shadow, Inter Regular. Which applies to emails and other HTML?
- **Inter Tight.** Figma sets H1 in Inter Tight. The guidelines name only Inter. Is Inter Tight approved, and should the repo ship it?
- **Red to Violet to Black gradient.** In the guidelines but not in the Figma file. Is it still in use on the website?
- **Missing components.** Figma has a Missing Components page. Which components are planned next?

Answer a question by opening a pull request that updates the relevant guideline file and removes it from this list.
