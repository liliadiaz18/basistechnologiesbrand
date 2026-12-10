# Basis Claude Skills

Each folder is a complete Claude skill. `SKILL.md` holds the instructions. `references/`, `assets/`, and `scripts/` hold what it needs.

| Skill | Depends on |
|---|---|
| `basis-brand-foundation` | None. This is the base. |
| `basis-brand-review` | `basis-brand-foundation` |
| `basis-brand-voice` | `basis-brand-foundation` |
| `basis-deck` | `basis-brand-foundation` and the built-in `pptx` skill |

## Install

1. Download the `.skill` files from the latest [release](../../../releases).
2. In Claude's Skills settings, upload each file. Start with `basis-brand-foundation`.
3. Ask Claude something like "Make me a Basis deck about Q1 results" or "Is this on brand?"

If your organization manages skills centrally, ask an admin to add them for everyone.

## Package a skill by hand

From the repo root:

```bash
cd skills && zip -r ../basis-brand-foundation.skill basis-brand-foundation
```

## Editing

The rules in `basis-brand-foundation/references/` should match `guidelines/`. When a guideline changes, update both in the same pull request. The skills bundle their own copies of fonts, logos, and compressed imagery so each skill works on its own. The rules in `guidelines/design-direction.md` are mirrored in all three design skills (`basis-brand-foundation`, `basis-deck`, `basis-brand-review`), so update them together. `basis-brand-foundation/references/website-design-system.md` is a copy of `guidelines/website-design-system.md` and `guidelines/website-components.md`, and `basis-brand-foundation/assets/tokens/website.css` is a copy of `tokens/website.css`. Update them whenever the Figma file changes.
