# Distribution and release

## Omarchy compatibility target

This theme's shell override schema and install/update guidance are reviewed
against the Omarchy source snapshot:

- Branch: `quattro`
- Commit: [`aae6cbc561c2224c3af1e0255a10a70373c82ff2`](https://github.com/omacom/omarchy/commit/aae6cbc561c2224c3af1e0255a10a70373c82ff2)

The validator schema in `scripts/theme_schema.py` is derived from the shell
template and runtime token handling in that source snapshot. The theme
overrides seven supported shell sections: controls, lock, menu, notifications,
polkit, popups, and tooltip.

This is a pinned schema/reference target, not a declared minimum Omarchy
version and not a guarantee for later or older revisions. If Omarchy changes
its shell token names, value constraints, section files, or theme installer,
review the upstream changes and update the schema target deliberately.

The install behavior was checked against
[`bin/omarchy-theme-install`](https://github.com/omacom/omarchy/blob/aae6cbc561c2224c3af1e0255a10a70373c82ff2/bin/omarchy-theme-install),
[`bin/omarchy-theme-update`](https://github.com/omacom/omarchy/blob/aae6cbc561c2224c3af1e0255a10a70373c82ff2/bin/omarchy-theme-update),
and [`cmd/omarchy-theme/set.go`](https://github.com/omacom/omarchy/blob/aae6cbc561c2224c3af1e0255a10a70373c82ff2/cmd/omarchy-theme/set.go).

## Install and update

Install from an Omarchy session:

```bash
omarchy theme install https://github.com/EdTosoy/omarchy-github-dark-dimmed-theme
```

The installer derives the theme name from the repository name by stripping
the `omarchy-` prefix and `-theme` suffix. It clones this repository into
`~/.config/omarchy/themes/github-dark-dimmed` and activates that theme.

To activate it again later:

```bash
omarchy theme set github-dark-dimmed
```

To update installed Git themes and apply this one:

```bash
omarchy theme update
omarchy theme set github-dark-dimmed
```

Omarchy's update command pulls all user-installed Git themes. Reselect the
theme after the pull so the updated files are staged and applied. Theme
background choices include packaged backgrounds and user backgrounds under
`~/.config/omarchy/backgrounds/github-dark-dimmed/`; adding user images can
change the background cycling order.

## License and asset notices

| Material | License / status |
| --- | --- |
| Project-authored source, validator, tests, theme configuration, and documentation | MIT, as stated in the root [LICENSE](LICENSE), where copyright applies |
| NixOS logo and wordmark elements used in the wallpapers | CC BY 4.0; attribution is in [BACKGROUNDS.md](BACKGROUNDS.md) |
| Complete `nixos-wallpaper.png` and `omarchy-nix.png` compositions | No separate composition license or rights holder is established in the repository; do not assume the full images are covered by MIT or CC BY 4.0 |

The CC BY 4.0 license for NixOS branding does not automatically license the
complete composed wallpapers. The repository does not grant additional reuse
rights in those complete compositions. Obtain permission from the relevant
rights holder before adapting or redistributing either complete image outside
the repository. See [background attribution and license scope](BACKGROUNDS.md).

This theme is an independent community project. It is not affiliated with or
endorsed by Omarchy, GitHub, or the NixOS Project.

## Automated release checks

Run from the repository root with Python 3.13 or newer:

```bash
python3 -m unittest discover -s tests -v
python3 scripts/validate_theme.py
```

GitHub Actions runs these same commands for relevant pushes and pull requests.
Both workflow triggers watch the same paths: theme palette and shell files,
background assets, all files under `scripts/` and `tests/`, the workflow,
the root license, and release/design documentation.

The validator checks repository integrity and the pinned shell-token schema.
It does not launch Omarchy or replace a clean desktop install/activation test.

## Release gate

Before describing a distribution as fully cleared:

- [ ] Regression tests pass.
- [ ] Theme validator passes.
- [ ] Push and pull-request Actions runs pass on the release commit.
- [ ] Install, update, and theme-selection instructions still match the pinned
      Omarchy implementation.
- [ ] Rights to distribute the complete wallpaper compositions are confirmed,
      or those assets are given explicit terms by their rights holder.
- [ ] A real `preview.png` is captured from a running Omarchy desktop before
      marketplace submission.

A passing CI run establishes automated repository checks; it does not by
itself prove the desktop has been freshly installed and visually exercised.
