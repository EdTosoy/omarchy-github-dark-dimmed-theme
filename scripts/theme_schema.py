"""Pinned Omarchy shell token schemas used by the theme validator.

Schema source: Omarchy quattro at aae6cbc561c2224c3af1e0255a10a70373c82ff2.
Reviewed source files:
- default/themed/shell.toml.tpl
- shell/Commons/Color.qml
- shell/Commons/Style.qml
- shell/Commons/Border.qml
- shell/Commons/Shadow.qml

Update this schema deliberately when the theme's supported Omarchy compatibility
target changes. It is intentionally limited to the seven shell sections this
theme overrides; it does not claim to describe every Omarchy shell section.
"""

from __future__ import annotations

from typing import Final

OMARCHY_SCHEMA_COMMIT: Final = "aae6cbc561c2224c3af1e0255a10a70373c82ff2"

OMARCHY_SUPPORTED_SHELL_SECTIONS: Final = frozenset(
    {
        "bar", "hyprland", "controls", "spacing", "font", "popups",
        "dock", "tooltip", "notifications", "launcher", "menu",
        "polkit", "lock", "image-picker",
    }
)

REQUIRED_THEME_SHELL_SECTIONS: Final = frozenset(
    {"controls", "lock", "menu", "notifications", "polkit", "popups", "tooltip"}
)

# Field kinds are checked by validate_theme.py:
# color/paint/string = non-empty TOML string; alpha = finite number in [0, 1];
# width = non-negative scalar or CSS-style 1-4 value list; shadow-* fields use
# the documented Omarchy bounds.
FieldSchema = dict[str, str]

SURFACE_FIELDS: Final[FieldSchema] = {
    "background": "paint",
    "background-alpha": "alpha",
    "text": "color",
    "border": "paint",
    "border-alpha": "alpha",
    "border-width": "width",
    "border-width-top": "width",
    "border-width-right": "width",
    "border-width-bottom": "width",
    "border-width-left": "width",
    "border-gradient": "paint",
    "background-texture": "string",
    "shadow-color": "color",
    "shadow-alpha": "alpha",
    "shadow-blur": "shadow-blur",
    "shadow-spread": "shadow-spread",
    "shadow-offset-x": "shadow-offset",
    "shadow-offset-y": "shadow-offset",
}


def _surface(*extra: tuple[str, str]) -> FieldSchema:
    fields = dict(SURFACE_FIELDS)
    fields.update(extra)
    return fields


MENU_FIELDS: Final[FieldSchema] = _surface(
    ("scrim", "color"),
    ("scrim-alpha", "alpha"),
    ("selected-background", "paint"),
    ("selected-background-alpha", "alpha"),
    ("selected-text", "color"),
    ("selected-border", "paint"),
    ("selected-border-alpha", "alpha"),
    ("selected-border-width", "width"),
    ("selected-border-width-top", "width"),
    ("selected-border-width-right", "width"),
    ("selected-border-width-bottom", "width"),
    ("selected-border-width-left", "width"),
    ("selected-border-gradient", "paint"),
)

POLKIT_FIELDS: Final[FieldSchema] = _surface(
    ("text-error", "color"),
    ("border-error", "paint"),
    ("scrim", "color"),
    ("scrim-alpha", "alpha"),
    ("accent", "color"),
)

LOCK_FIELDS: Final[FieldSchema] = _surface(
    ("placeholder", "color"),
    ("text-error", "color"),
    ("border-active", "paint"),
    ("border-error", "paint"),
    ("selection", "color"),
    ("selection-alpha", "alpha"),
)

NOTIFICATION_FIELDS: Final[FieldSchema] = _surface(
    ("countdown", "color"),
)

CONTROLS_FIELDS: Final[FieldSchema] = {}

for _state in ("normal", "hover-cursor", "focus", "selected", "pressed"):
    CONTROLS_FIELDS[f"{_state}-color"] = "color"
    CONTROLS_FIELDS[f"{_state}-fill-alpha"] = "alpha"
    CONTROLS_FIELDS[f"{_state}-border"] = "paint"
    CONTROLS_FIELDS[f"{_state}-border-gradient"] = "paint"
    CONTROLS_FIELDS[f"{_state}-border-width"] = "width"
    for _side in ("top", "right", "bottom", "left"):
        CONTROLS_FIELDS[f"{_state}-border-width-{_side}"] = "width"

for _state in ("normal", "hover-cursor", "focus", "selected"):
    CONTROLS_FIELDS[f"{_state}-border-alpha"] = "alpha"

CONTROLS_FIELDS.update(
    {
        "selection-color": "color",
        "selection-fill-alpha": "alpha",
        "field-border": "paint",
        "field-focus-border": "paint",
        "pressed-border": "paint",
        "field-border-gradient": "paint",
        "field-focus-border-gradient": "paint",
        "pressed-border-gradient": "paint",
        "field-background": "paint",
        "normal-background": "paint",
    }
)

SECTION_FIELD_SCHEMAS: Final[dict[str, FieldSchema]] = {
    "controls": CONTROLS_FIELDS,
    "lock": LOCK_FIELDS,
    "menu": MENU_FIELDS,
    "notifications": NOTIFICATION_FIELDS,
    "polkit": POLKIT_FIELDS,
    "popups": dict(SURFACE_FIELDS),
    "tooltip": dict(SURFACE_FIELDS),
}

NUMBER_RANGES: Final[dict[str, tuple[float, float]]] = {
    "shadow-blur": (0.0, 128.0),
    "shadow-spread": (-64.0, 64.0),
    "shadow-offset": (-128.0, 128.0),
}
