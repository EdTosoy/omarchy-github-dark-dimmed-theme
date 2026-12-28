# GitHub Dark Dimmed for Omarchy

A quiet, focused Omarchy desktop built around the **GitHub Dark Dimmed** palette, **GitHub Primer** product-design principles, and the personality guidance in GitHub's **2026 Brand Guidelines**.

> A quiet workspace for focused engineering. The desktop should support the work, not compete with it.

The theme uses charcoal surfaces, cool gray text, restrained blue interaction states, and semantic colors with clear roles. It is designed for developers who spend their day writing code, using terminals, reviewing changes, debugging systems, and reading technical documentation.

## Design direction

- **Neutral first:** charcoal surfaces and cool gray text dominate the desktop.
- **Blue means interaction:** focus, links, selection, and active indicators.
- **Semantic colors mean status:** red for danger, yellow for warning, green for success, and cyan for information.
- **Technical hues stay in content:** orange, purple, and brown support syntax highlighting and technical information, not decorative shell accents.
- **Quiet by default:** application content remains the visual focus.
- **Readable by design:** color supports hierarchy but never carries meaning alone.

GitHub Dark Dimmed defines the identity. Primer informs product design. The 2026 Brand Guidelines inform personality and craft. Omarchy's theming documentation defines what can be implemented.

See [DESIGN.md](DESIGN.md) for the design contract, reference hierarchy, decision framework, color roles, interaction behavior, and implementation boundaries.

## Install

Install from GitHub:

    omarchy theme install https://github.com/EdTosoy/omarchy-github-dark-dimmed-theme

Then select **github-dimmed** in the theme switcher with **Super + Ctrl + T**.

To update an installed theme:

    omarchy theme update

## Background

The theme includes two selectable blue-on-black backgrounds:

- `backgrounds/nixos-wallpaper.png` — the NixOS logo and wordmark.
- `backgrounds/omarchy-nix.png` — the combined Omarchy/NixOS emblem.

Both are intentional visual choices for this Omarchy theme. They do not change its GitHub Dark Dimmed identity. Omarchy's native behavior selects `nixos-wallpaper.png` first, then cycles to `omarchy-nix.png` when the same theme is selected again. Users remain free to choose another background afterward. See [BACKGROUNDS.md](BACKGROUNDS.md).

## What's included

- colors.toml — the core GitHub Dark Dimmed palette used by Omarchy's generated application themes.
- shell.*.toml — section-level shell overrides for controls, menus, popups, tooltips, notifications, authentication, and lock-screen surfaces. Each replaces only its named section in Omarchy's generated shell configuration, preserving the unrelated generated sections.
- DESIGN.md — the design contract, reference hierarchy, principles, and review criteria.
- BACKGROUNDS.md — the selectable backgrounds and historical asset archive.
- backgrounds/ — two selectable NixOS and Omarchy/NixOS wallpapers.
- archive/backgrounds/ — historical artwork retained outside the active theme-background collection.

The theme intentionally avoids prescribing a bar layout, dock, font, spacing scale, terminal transparency, cursor theme, or Hyprland window geometry. Those are workstation preferences rather than part of this theme's identity.

## Validation

Run the standard-library integrity checks locally:

    python3 scripts/validate_theme.py

The checks validate the required palette roles, shell TOML, documented contrast pairs, complete PNG chunk integrity and image dimensions, the historical archive, and local documentation links. GitHub Actions runs the same validator for relevant changes.

## Preview and marketplace

A real preview.png is still needed before marketplace submission. It should be a 16:9 screenshot of the theme running on an actual Omarchy desktop, with shell surfaces and applications visible. The preview should demonstrate the color system, the included backgrounds, and working applications without prescribing a bar or dock layout.

## References and credits

- Palette and product identity: [GitHub Dark Dimmed](https://github.com/primer/github-vscode-theme).
- Product-design guidance: [GitHub Primer](https://primer.style/).
- Brand personality and craft: [GitHub Brand Toolkit](https://brand.github.com/guides).
- Desktop theming and implementation: [Omarchy](https://omarchy.org/).
- NixOS logo/logotype elements in the included backgrounds: [NixOS/branding](https://github.com/NixOS/branding), CC BY 4.0; see [background attribution](BACKGROUNDS.md#attribution-and-license).

This is an independent community theme and is not affiliated with or endorsed by GitHub.
