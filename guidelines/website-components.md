# Website Components

Source: the **Form elements** reference sheet and the **Form elements — Master components** frame on the Styles & Components page of the Figma file **Basis Website Design System** ([open in Figma](https://www.figma.com/design/5XPddVzqFYLvzwF4MfwTfR/Basis-Website-Design-System?node-id=9-4756)). Read on 2026-12-10. Figma is the source of truth.

Token names below (`Blue`, `BlueBlack`, `Neutral/Light`, `radius/08`, `spacing/16`) are defined in [Website Design System](website-design-system.md) and [`tokens/website.css`](../tokens/website.css). Every component has an SVG of all its variants in [`figma/components/`](../figma/components), and the full sheet is in [`form-elements.png`](../figma/reference-sheets/form-elements.png).

## Shared field anatomy

Text input, password, search, textarea, and select all share this structure, top to bottom with an 8 px gap:

1. **Label.** Text/M/Medium (Inter Medium 16 px), BlueBlack `#0A0D10`. Mark required fields with ` *` after the label, and add a "* Required field" note to the form.
2. **Field.** White fill, 1 px Neutral/Light `#AAAAAA` border, radius/08 (8 px), 48 px tall, 16 px side padding, 8 px gap between the value and any icon.
3. **Helper text.** Text/S/Regular (Inter Regular 14 px), Neutral/Medium `#666666`.

Value text is Text/M/Regular (16 px) in BlueBlack. Placeholder text is the same size in Neutral/Medium `#666666`. Icons are 20 px.

### Field states

| State | Border | Fill | Text | Helper |
|---|---|---|---|---|
| Default | 1 px Neutral/Light `#AAAAAA` | White | Placeholder in `#666666` | `#666666` |
| Hover | 1 px BlueBlack `#0A0D10` | White | Placeholder in `#666666` | `#666666` |
| Focus | **2 px** Basis Blue `#0158FF` | White | Value in BlueBlack, 1 px Basis Blue caret | `#666666` |
| Filled | 1 px Neutral/Light `#AAAAAA` | White | Value in BlueBlack | `#666666` |
| Error | 1 px Red `#E8341B` | White | Value in BlueBlack, `circle-alert` icon at the right | Error message in Red `#E8341B` |
| Disabled | 1 px Neutral/Light `#AAAAAA` | Neutral/Lightest `#EEEEEE` | Label and value in `#666666` | `#666666` |

Error messages say what to do: "Enter a valid email address." Disabled helper text says how to get the value changed: "Contact your administrator to update."

## Text input

`Form / Text input` · States: Default, Hover, Focus, Filled, Error, Disabled · [`text-input.svg`](../figma/components/text-input.svg)

The shared field with no icon.

## Password input

`Form / Password input` · Same six states · [`password-input.svg`](../figma/components/password-input.svg)

The shared field with an `eye-off` icon at the right to show or hide the value. Helper text gives the rule, for example "Use at least 12 characters."

## Search input

`Form / Search input` · Same six states · [`search-input.svg`](../figma/components/search-input.svg)

The shared field with a `search` icon at the right. Placeholder says what can be found, for example "Find a team member."

## Textarea

`Form / Textarea` · Same six states · [`textarea.svg`](../figma/components/textarea.svg)

- The shared field at 192 px tall, with 16 px padding on all sides. Text wraps from the top left.
- A 16 px `grip` resize handle sits in the bottom right corner.
- Below the field, helper text on the left and a character counter on the right, both Text/S/Regular in `#666666`, for example "Optional · up to 500 characters" and "64 / 500".

## Select

`Form / Select` · States: Default, Hover, Focus, Expanded, Error, Disabled · [`select.svg`](../figma/components/select.svg)

- The shared field with a chevron at the right. The chevron points up when the menu is open.
- **Expanded:** the field takes the focus style (2 px Basis Blue border). The option list opens below it.
- **Option list:** white, 1 px Neutral/Light `#AAAAAA` border, radius/08, 8 px padding.
- **Option:** 40 px tall, 8 px side padding, radius/04 (4 px), Text/M/Regular in BlueBlack.
- **Selected option:** Blue/50 `#E6EEFF` fill, Text/M/Medium in Basis Blue, and a `check` icon at the right.

## Checkbox

`Form / Checkbox` · Selection: Unchecked, Checked, Indeterminate · State: Default, Hover, Focus, Disabled · Label can be hidden · [`checkbox.svg`](../figma/components/checkbox.svg)

- Row 40 px tall: a 24 px control, a 16 px gap, then the label in Text/M/Regular BlueBlack.
- Box: 20 px, radius/04, 1.5 px border. Unchecked is white with a Neutral/Light `#AAAAAA` border. Hover darkens the border to BlueBlack.
- Checked and Indeterminate: Basis Blue fill with a white check or dash. Hover adds a BlueBlack border.
- Focus: a 3 px Blue/100 `#CCDEFF` ring, 32 px with radius/08, around the control.
- Disabled: the control at 40 percent opacity and the label in `#666666`.
- Use checkboxes to choose several options. A parent "All" option shows Indeterminate when only some children are checked.

## Radio

`Form / Radio` · Selection: Unselected, Selected · State: Default, Hover, Focus, Disabled · Label can be hidden · [`radio.svg`](../figma/components/radio.svg)

- Same 40 px row and 24 px control as the checkbox.
- Unselected: white circle with a Neutral/Light `#AAAAAA` border. Selected: Basis Blue ring with a Basis Blue center dot.
- Hover: the outer ring turns BlueBlack.
- Focus: the same 3 px Blue/100 `#CCDEFF` rounded-square ring as the checkbox. Disabled: the control at 40 percent opacity and the label in `#666666`.
- Use radios to choose exactly one option.

## Toggle

`Form / Toggle` · Selection: Off, On · State: Default, Hover, Focus, Disabled · Label can be hidden · [`toggle.svg`](../figma/components/toggle.svg)

- Same 40 px row. The track is 40 × 24 px with a white knob.
- Off: Neutral/Light `#AAAAAA` track, knob on the left. On: Basis Blue track, knob on the right.
- Focus: a Blue/100 `#CCDEFF` ring around the track. Disabled: the control at 40 percent opacity and the label in `#666666`.
- Use a toggle for a setting that takes effect immediately, such as notifications.

## Button

`Form / Button` · Appearance: Primary, Secondary · State: Default, Hover, Disabled · Editable label · [`button.svg`](../figma/components/button.svg)

| | Primary | Secondary |
|---|---|---|
| Fill | Basis Blue `#0158FF` | White |
| Label | White, Text/M/Medium (Inter Medium 16 px) | Basis Blue, Text/M/Medium |
| Icon | 22 px arrow after the label | 22 px arrow after the label |
| Hover | The diagonal arrow ↗ turns into a right arrow → in a small white rounded square | Looks the same as Default in the Figma master |
| Disabled | 40 percent opacity | 40 percent opacity |

- Padding 8 px top and bottom, 16 px left and right. 4 px gap between label and icon. Corners radius/08 (8 px). No shadow.
- Labels are short actions, for example "Request a Demo".
- The Secondary hover state has no visible change in Figma yet. Ask Lilia (Brand Design) before inventing one.
- The arrow icons are two stacked 22 px frames in Figma so the hover can slide one in. In code, swap or slide the icon on hover.

## Link

`Form / Link` · State: Default, Hover, Disabled · Editable label · [`link.svg`](../figma/components/link.svg)

- Text/M/Regular (Inter Regular 16 px) in BlueBlack `#0A0D10`, followed by a 20 px arrow.
- A 1 px BlueBlack line runs under the full width of the link. 8 px padding top and bottom, 4 px gap.
- Hover: the diagonal arrow ↗ becomes a right arrow →.
- Disabled: 40 percent opacity.
- Example label: "Let's Talk".

## Not yet in the file

The Figma file also has a **Missing Components** page. This repo only documents the components on Styles & Components. Ask Lilia (Brand Design) before building a component that is not listed here, such as navigation, cards, or modals.
