# Design system

## Intent

**GitHub Dark Dimmed for Omarchy** is a quiet workspace for focused engineering.

The theme brings the palette and visual character of GitHub Dark Dimmed into an Omarchy desktop. GitHub Dark Dimmed supplies the product identity; GitHub Primer Product UI supplies the reference for semantic color roles, surface hierarchy, and interaction behavior. GitHub's 2026 Brand Guidelines inform the personality and craft of the experience.

This is an independent desktop interpretation, not an attempt to reproduce every GitHub web component or claim official GitHub affiliation.

## Design references and how to use them

The references have distinct responsibilities:

1. **GitHub Dark Dimmed — identity.** This is the source of the recognizable palette and cool charcoal character. Preserve its blue interaction accent. It takes precedence over GitHub's broader marketing palette when deciding the desktop's visual identity.
2. **Primer Product UI — product design.** Use its semantic color-role thinking, accessibility guidance, typography, layout, and component-state principles to make the desktop coherent. Primer's base colors are raw ingredients, not component styling instructions; define roles first, then map those roles to the color values Omarchy actually accepts.
3. **GitHub 2026 Brand Guidelines — personality and craft.** All five brand attributes matter, and the guidelines allow one or two to lead depending on context. For this developer workspace:
   - **Nerdy leads:** technical precision, code-native details, and care for implementation.
   - **Authentic leads:** an uncluttered, honest presentation that respects the product and developer community.
   - **Confident supports:** dependable patterns, consistent quality, and clear hierarchy.
   - **Empathetic supports:** readable content, accessible states, and low-friction interaction.
   - **Imaginative is restrained:** thoughtful polish and small moments of delight, never novelty that competes with the work.

   This is our contextual interpretation, not an official ranking of GitHub's attributes. The guidelines' broader brand palette, expressive campaign visuals, mascots, and event treatments do not redefine this product theme or justify a green rebrand.
4. **Omarchy theming documentation — implementation.** This is the authority for supported theme files, section names, and token keys. A visual idea is not implemented until it maps cleanly to the supported schema.

When references appear to conflict, use these rules:
- Readability and accessibility take priority over preserving a muted color in an unsuitable text role.
- GitHub Dark Dimmed's product identity takes priority over general GitHub marketing treatments.
- Primer informs design decisions, but its CSS token names are not assumed to be valid Omarchy TOML keys.
- Omarchy's supported schema takes priority over an implementation copied from another platform.

References:
- [GitHub Dark Dimmed](https://github.com/primer/github-vscode-theme)
- [GitHub Brand Toolkit](https://brand.github.com/guides)
- [GitHub brand attributes](https://brand.github.com/brand-identity/attributes)
- [GitHub brand accessibility](https://brand.github.com/foundations/accessibility)
- [GitHub brand color foundations](https://brand.github.com/foundations/color)
- [Primer Product UI foundations](https://primer.style/product/getting-started/foundations/)
- [Primer color usage](https://primer.style/product/getting-started/foundations/color-usage/)
- [Primer layout](https://primer.style/product/getting-started/foundations/layout/)
- [Primer typography](https://primer.style/product/getting-started/foundations/typography/)
- [Omarchy theming](https://github.com/omacom/omarchy/blob/quattro/docs/theming.md)

## Design decision framework

Every proposed visual change must answer five questions:

1. **Identity:** Does it still look and feel like GitHub Dark Dimmed?
2. **Purpose:** What hierarchy, state, or usability problem does it solve?
3. **Clarity:** Does it improve readability, accessibility, or consistency without adding unnecessary visual noise?
4. **Craft:** Is the treatment precise, restrained, and appropriate to a developer workspace?
5. **Implementation:** Is it supported by Omarchy's current theme schema and isolated to the smallest relevant override?

If a change has no clear purpose, weakens readability, adds decoration without meaning, or requires unsupported configuration, do not add it.

## Principles

### Quiet by default

The desktop should recede behind the work. Large surfaces stay charcoal, borders are restrained, and decoration is used only when it communicates hierarchy or state.

### Clarity over decoration

A user should be able to distinguish the desktop canvas, inset panels, raised surfaces, and active controls without relying on blur, gradients, or bright outlines. Prefer consistent alignment, deliberate spacing, and negative space over boxing every element.

### Purposeful color

Blue is reserved for interaction, focus, links, and selected component states. Text selection inside editable controls is a separate interaction state. Green, yellow, and red retain semantic meaning. Color should explain what is happening, not merely make the interface look active.

GitHub's 2026 brand guidance favors a restricted palette of neutrals and accents, with accent text and accent borders used sparingly. Apply that principle to the desktop: keep ordinary surfaces and borders neutral, make keyboard focus unmistakable, and avoid turning every active or decorative element blue.

### Consistent surfaces

The bar, menus, popup panels, tooltips, notifications, lock screen, terminal, editor, browser, and utilities should look like parts of one environment.

### Respect the workstation

The theme owns colors and visual treatment. It does not impose a bar layout, font choice, spacing scale, terminal opacity, cursor theme, or Hyprland geometry.

### Intentional default backgrounds

The theme includes two approved blue-on-black backgrounds: the NixOS-branded original and an Omarchy/NixOS variant. This is an aesthetic choice for an Omarchy desktop, not a claim that the environment is NixOS. GitHub Dark Dimmed remains the theme's identity; the images are complementary visual backdrops.

Keep both original images in Omarchy's native `backgrounds/` directory:

- `backgrounds/nixos-wallpaper.png`
- `backgrounds/omarchy-nix.png`

This allows Omarchy's standard preview and theme-switching workflow to offer both choices. Users remain free to choose a different background after activation. The theme provides deliberate options; it does not lock the workstation to either image.


### Accessible by default

Important information must remain readable without depending on color alone. Keep normal-size essential text at a contrast ratio of at least 4.5:1 against its actual background, make keyboard focus visible, and distinguish hover, focus, selected, and error states.

The GitHub Dark Dimmed palette deliberately includes muted colors that do not meet normal-text AA contrast on every surface. The following ratios use the colors currently assigned in the shell theme. The selected-row background is the effective result of `#264466` at 92% opacity over the main menu surface `#22272e` (approximately `#264262`).

| Shell text role | Foreground / background | Contrast | Use |
| --- | --- | ---: | --- |
| Primary on main | `#adbac7` / `#22272e` | 7.60:1 | Essential labels and normal copy |
| Primary on inset | `#adbac7` / `#1c2128` | 8.19:1 | Popup, notification, lock and authentication copy |
| Primary on raised | `#adbac7` / `#2d333b` | 6.45:1 | Tooltip copy |
| Bright on selected | `#e6edf3` / `#264262` | 8.72:1 | Selected menu text |
| Lock placeholder | `#8b949e` / `#1c2128` | 5.26:1 | Password-field hint |
| Error text | `#f47067` / `#1c2128` | 5.67:1 | Authentication and lock errors |
| Popup countdown | `#539bf5` / `#1c2128` | 5.68:1 | Countdown indicator |

Supporting foreground `#768390` has 3.88:1 on the main surface, 4.18:1 on the inset surface, and 3.29:1 on the raised surface. Keep it for nonessential metadata and subdued controls, not essential normal-size text. The subtler `#636e7b` is lower still and should remain decorative or otherwise nonessential. Accent and semantic colors must be checked again whenever they are used on a different background.

Use primary or bright foreground for essential normal-size copy. Recheck contrast for each foreground/background pairing; a value that passes on one surface may not pass on another. Never rely on color alone to convey status. These checks cover the shell roles in this theme; application-specific generated palettes still require review in their own contexts.

## Color-use hierarchy

Use color in this order. The neutral foundation should occupy most of the visual field; stronger colors appear only when their role calls for them.

### 1. Neutral colors dominate

Use the charcoal and gray scale for backgrounds, panels, surfaces, borders, normal text, and most icons.

- Deepest and inset surfaces separate layers without introducing new hues.
- Primary and bright foregrounds carry essential text.
- Muted foregrounds are reserved for secondary information.
- Borders describe structure only where separation is needed.

Neutrals establish the workspace. They should remain visually dominant.

### 2. Blue identifies interaction

Use GitHub blue for focus, links, selected component states, text selection, and active indicators. Keep component selection (such as a highlighted menu row) distinct in the documentation from text selection inside an editable field.

- Focus must be distinguishable from ordinary hover.
- Selected rows use the blue selection surface with bright text.
- Do not use blue as a general decorative accent or apply it to every icon and border.
- The ANSI blue slot remains available for terminal compatibility; that does not make blue a decorative shell color.

Blue should help users understand where interaction is happening.

### 3. Semantic colors communicate meaning

Use the existing status colors only for their matching meaning:

| Meaning | Color | Token |
| --- | --- | --- |
| Error / danger | Red | `red` |
| Warning / attention | Yellow | `yellow` |
| Success | Green | `green` |
| Information | Cyan | `cyan` |

Pair status color with text, an icon, or another clear cue. Never communicate meaning through color alone. On emphasized or raised surfaces, verify the actual foreground/background contrast before using a semantic hue as text; primary text should carry the message when contrast is insufficient.

### 4. Additional hues support technical content

Orange, purple/magenta, and brown are supporting hues for syntax highlighting, terminal output, and specialized technical information. They help distinguish code categories and structured content.

They are not additional shell accents. Do not use them to decorate panels, borders, buttons, or ordinary desktop chrome. In particular, the darker orange and brown values are not suitable for essential small text on the main dark surface.

### Bright variants are tonal support, not new roles

Bright ANSI variants preserve legibility and distinction in terminal palettes and syntax contexts. They do not create new semantic meanings or justify additional colored shell elements.

## Color tokens

The core GitHub Dark Dimmed palette is intentionally preserved. The color-use hierarchy governs where each existing color belongs; do not add hues or change values without a demonstrated design or readability need.

### Surface hierarchy

| Role | Hex | Use |
| --- | --- | --- |
| Deepest surface | `#181e25` | Modal scrims and deepest recesses |
| Inset surface | `#1c2128` | Bar popups, notifications, authentication and lock surfaces |
| Main background | `#22272e` | Primary shell and application canvas |
| Raised surface | `#2d333b` | Tooltips and elevated UI |
| Emphasis surface | `#444c56` | Strong separators and high-emphasis boundaries |

The intended hierarchy is:

`#181e25` → `#1c2128` → `#22272e` → `#2d333b` → `#444c56`

These are roles, not a requirement that every adjacent layer must be visible at once.

### Text hierarchy

| Role | Hex | Use |
| --- | --- | --- |
| Primary | `#adbac7` | Body text and normal UI labels |
| On-emphasis | `#cdd9e5` | Text on stronger fills and emphasized content |
| Bright | `#e6edf3` | High-priority emphasis |
| Secondary | `#768390` | Secondary labels and supporting information |
| Subtle | `#636e7b` | Low-priority metadata, subtle icons and decorative details |

Primary text should carry important information. Secondary and subtle colors are intentionally quieter; do not use them for small, essential instructions or critical status copy.

### Borders

| Role | Hex / value | Use |
| --- | --- | --- |
| Quiet surface boundary | `#373e47` | Menu, popup, notification, authentication and lock-card edges |
| Emphasis edge | `#444c56` | Raised tooltip boundary and other places needing clearer separation |
| Subtle separator | `#cdd9e51a` | Low-emphasis dividers only |

Borders should define structure, not decorate every edge. The shell uses quiet boundaries on larger cards and a clearer edge on the smaller raised tooltip. The control system communicates interaction through explicit state borders instead of relying on static card borders. Use thin separators and whitespace before adding another box.

### Interaction

| Role | Hex | Use |
| --- | --- | --- |
| Accent blue | `#539bf5` | Keyboard focus, links, active indicators and interactive emphasis |
| Selected-row / lock text-selection fill | `#264466` | Selected menu rows and selected text in the lock input |

Shared editable controls use the accent blue at a translucent fill for text selection (`selection-color` / `selection-fill-alpha`). This is distinct from the solid menu-row selected background and the lock input's own text-selection fill.

Blue should not be applied to every icon, label, border, or hover state. A visible blue focus state is more useful when ordinary hover remains neutral. Keep accent use intentional so the active state remains easy to find. A selected menu row uses the `#264466` blue fill and bright selected text; it does not need a second blue outline. This component-selected state is not the same as selecting text inside an editable control, which uses that control's text-selection treatment.

### Semantic colors

| Meaning | Hex |
| --- | --- |
| Danger / error | `#f47067` |
| Warning | `#daaa3f` |
| Success | `#57ab5a` |
| Information / cyan | `#39c5cf` |
| Purple | `#b083f0` |
| Orange | `#cc6b2c` |

Use semantic colors only where their meaning applies. Avoid using the semantic palette as a collection of decorative accents. Check contrast before using semantic colors for text on any surface. Orange, magenta/purple, and brown remain supporting technical-content hues rather than shell decoration.

## Shell behavior

### Controls

Omarchy's shared control style uses state-specific color, fill, and border tokens. The theme keeps hover neutral and gives actual focus a distinct accent:

- Normal controls use a restrained muted edge.
- Hover and the panel keyboard cursor use a neutral foreground edge.
- Focus uses GitHub blue with a stronger, two-pixel outline.
- Persistent selected states use a restrained blue fill without an extra border.
- Pressed states briefly strengthen that blue fill.

The `focus-border` token is explicit: `focus-color` alone controls the state fill and does not guarantee an accent-colored outline.

### Surfaces

| Shell surface | Treatment |
| --- | --- |
| Menu | Main charcoal surface, quiet border, dark scrim, blue selection fill and bright selected text without an extra outline |
| Bar popups | Inset charcoal surface with a soft shadow |
| Tooltip | Raised surface with a clear but quiet border |
| Notifications | Inset surface; accent reserved for countdown and interaction |
| Authentication | Inset card; red only for error, blue for accent |
| Lock input | Inset card; neutral idle border, blue active border, red error state |

Shell shadows are deliberately modest. They should separate a card from its surroundings, not create a floating glass interface.

### Section-level overrides

Files named `shell.<section>.toml` replace only their matching section after Omarchy generates the default `shell.toml`. The filename determines the section, so the section header is omitted. Use the official Omarchy theming documentation as the authority for accepted section names and keys.

Do not add a plain `shell.toml` unless the intent is to replace the entire generated shell configuration.

## Visual boundaries

Keep these constraints when extending the theme:

- No absolute-black surfaces as the default.
- No neon blue or green.
- No blue on every component.
- No strong gradients as a substitute for hierarchy.
- No transparency everywhere.
- No decorative borders around every element.
- No arbitrary semantic color usage.
- No forced font, bar layout, spacing, cursor, or window-management preferences.
- Do not import GitHub's marketing green palette wholesale; this is a GitHub Dark Dimmed product-theme interpretation.
- Do not use mascots, campaign-style illustration, or event-branding treatments as desktop decoration.
- Do not sacrifice readability to preserve a dimmed color in a role where it is not legible.
- Do not use orange, purple/magenta, or brown as decorative shell accents.
- Include the approved NixOS and Omarchy/NixOS images as selectable backgrounds without changing the GitHub Dark Dimmed palette or identity.

## Review checklist

Review the theme on a real Omarchy desktop, not from the palette alone:

- [ ] Wallpaper, launcher, and interactive panels feel integrated.
- [ ] Menus and popup panels have clear but restrained edges.
- [ ] Hover is visible without looking like focus.
- [ ] Keyboard focus is unmistakable.
- [ ] Selected menu rows are readable without becoming neon.
- [ ] Tooltips are distinct from their surroundings.
- [ ] Notifications remain readable and do not all look urgent.
- [ ] Lock and authentication states distinguish idle, active, and error.
- [ ] Normal-size essential text meets WCAG AA contrast on its actual surface.
- [ ] Accent use is selective and semantic colors communicate meaning.
- [ ] Ghostty, Neovim, qutebrowser, and shell utilities feel like one family.
- [ ] A 16:9 desktop screenshot is captured for `preview.png`.
