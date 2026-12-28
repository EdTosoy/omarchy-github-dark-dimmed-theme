# Theme backgrounds

## Included backgrounds

This theme intentionally ships with two selectable blue-on-black backgrounds:

| File | Visual identity | Intended use |
| --- | --- | --- |
| `backgrounds/nixos-wallpaper.png` | NixOS logo and wordmark | Original NixOS-branded option |
| `backgrounds/omarchy-nix.png` | Combined Omarchy/NixOS emblem | Omarchy-specific option |

Both images are original uploaded PNG assets and are retained unchanged. They are aesthetic choices for this Omarchy theme; they do not imply that the workstation runs NixOS, and they do not replace the theme's GitHub Dark Dimmed identity. The palette, shell styling, and product-design direction remain GitHub Dark Dimmed.

## Native Omarchy behavior

The top-level `backgrounds/` directory is Omarchy's standard location for active theme backgrounds. Use Omarchy's normal theme installation, preview, and theme-switching workflow. Do not add a custom background-preservation wrapper or set `OMARCHY_THEME_SKIP_BACKGROUND` for this theme.

Both images are available as theme background choices. The current Omarchy theme setter sorts filenames alphabetically: the first activation therefore selects `nixos-wallpaper.png`; selecting the same theme again advances to `omarchy-nix.png`, then cycles back. Users may also choose another wallpaper at any time; the theme does not lock the workstation to either image.

## Attribution and license

The NixOS snowflake/logomark and NixOS wordmark/logotype elements incorporated
in these supplied wallpaper compositions are NixOS branding assets:

> “NixOS Logo” by Simon Frankau, Tim Cuthbertson, and Daniel Baker (maintained
> by the NixOS Marketing Team), from
> [NixOS/branding](https://github.com/NixOS/branding), licensed under
> [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

The supplied images incorporate and adapt those NixOS elements within
independent wallpaper compositions; `omarchy-nix.png` additionally combines
the NixOS mark with Omarchy-related visual identity. These compositions are
not official NixOS wallpapers, and this community theme is not affiliated
with or endorsed by the NixOS Project. The attribution above identifies the
NixOS branding elements, not the authorship of the full wallpaper compositions.

The NixOS branding repository requests attribution, a link to the license, and
an indication when changes are made. See its
[license and attribution guidance](https://github.com/NixOS/branding#license-and-attribution).

## License scope of the complete wallpaper files

The CC BY 4.0 notice above applies to the NixOS branding elements. It does not
by itself license the rest of either composed wallpaper. The repository's
root MIT license is not intended as a blanket license for these two PNG
compositions. The project history and current asset notes do not establish
the complete compositions' author or separate license terms. No additional
reuse, adaptation, or redistribution rights for the complete compositions
are asserted here. Obtain permission from the relevant composition rights
holder before reusing either complete image beyond access to this repository.

This clarification does not change the NixOS attribution or the independent
status of the Omarchy/NixOS composition. It keeps the project's software
license distinct from the third-party branding and from rights in the full
wallpaper artwork.
