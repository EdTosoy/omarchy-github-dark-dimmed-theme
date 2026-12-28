#!/usr/bin/env python3
"""Validate the GitHub Dark Dimmed Omarchy theme without third-party packages."""

from __future__ import annotations

import math
import re
import struct
import sys
import tomllib
import zlib
from pathlib import Path

try:
    from .theme_schema import (
        NUMBER_RANGES,
        OMARCHY_SUPPORTED_SHELL_SECTIONS,
        REQUIRED_THEME_SHELL_SECTIONS,
        SECTION_FIELD_SCHEMAS,
    )
except ImportError:
    from theme_schema import (
        NUMBER_RANGES,
        OMARCHY_SUPPORTED_SHELL_SECTIONS,
        REQUIRED_THEME_SHELL_SECTIONS,
        SECTION_FIELD_SCHEMAS,
    )

ROOT = Path(__file__).resolve().parents[1]
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
HEX_COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
CSS_WIDTH = re.compile(r"^\s*\d+(?:\.\d+)?(?:\s+\d+(?:\.\d+)?){0,3}\s*$")
HEX_LITERAL = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")

REQUIRED_COLORS = {
    "background", "dark_background", "darker_background", "lighter_background",
    "foreground", "dark_foreground", "light_foreground", "bright_foreground",
    "muted", "accent", "blue", "selection", "red", "yellow", "green", "cyan",
    "orange", "magenta", "brown", "bright_red", "bright_yellow", "bright_green",
    "bright_cyan", "bright_blue", "bright_magenta",
}
BACKGROUND_FILES = (
    "backgrounds/nixos-wallpaper.png",
    "backgrounds/omarchy-nix.png",
)
MARKDOWN_FILES = ("README.md", "DESIGN.md", "BACKGROUNDS.md")
REQUIRED_ATTRIBUTION = (
    "Simon Frankau", "Tim Cuthbertson", "Daniel Baker", "NixOS/branding", "CC BY 4.0",
)


class ValidationError(Exception):
    """Raised when a theme integrity check fails."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def parse_hex(value: str, label: str) -> tuple[int, int, int]:
    require(
        isinstance(value, str) and HEX_COLOR.fullmatch(value) is not None,
        f"{label} must be a six-digit #RRGGBB color; got {value!r}",
    )
    return tuple(int(value[index:index + 2], 16) for index in (1, 3, 5))


def linear_channel(value: int) -> float:
    normalized = value / 255
    if normalized <= 0.04045:
        return normalized / 12.92
    return ((normalized + 0.055) / 1.055) ** 2.4


def luminance(value: str) -> float:
    red, green, blue = parse_hex(value, "color")
    return (
        0.2126 * linear_channel(red)
        + 0.7152 * linear_channel(green)
        + 0.0722 * linear_channel(blue)
    )


def contrast_ratio(foreground: str, background: str) -> float:
    first = luminance(foreground)
    second = luminance(background)
    lighter, darker = max(first, second), min(first, second)
    return (lighter + 0.05) / (darker + 0.05)


def blend(foreground: str, background: str, alpha: float) -> str:
    fg = parse_hex(foreground, "blend foreground")
    bg = parse_hex(background, "blend background")
    channels = [
        round(front * alpha + back * (1 - alpha))
        for front, back in zip(fg, bg, strict=True)
    ]
    return "#" + "".join(f"{channel:02x}" for channel in channels)


def validate_colors() -> dict[str, str]:
    path = ROOT / "colors.toml"
    require(path.is_file(), "colors.toml is missing")
    with path.open("rb") as source:
        colors = tomllib.load(source)

    require(colors.get("mode") == "dark", 'colors.toml must declare mode = "dark"')
    missing = sorted(REQUIRED_COLORS - colors.keys())
    require(not missing, f"colors.toml is missing required roles: {', '.join(missing)}")

    for key in REQUIRED_COLORS:
        parse_hex(colors[key], f"colors.toml[{key!r}]")

    return colors


def _validate_shell_field(section: str, key: str, value: object, kind: str) -> None:
    label = f"shell.{section}.toml[{key!r}]"

    if kind in {"color", "paint", "string"}:
        require(isinstance(value, str) and bool(value.strip()),
                f"{label} must be a non-empty string")
        if kind in {"color", "paint"} and value.startswith("#"):
            require(HEX_LITERAL.fullmatch(value) is not None,
                    f"{label} has an invalid hexadecimal color: {value!r}")
        return

    if kind == "alpha":
        require(
            isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value) and 0.0 <= value <= 1.0,
            f"{label} must be a finite number from 0 to 1; got {value!r}",
        )
        return

    if kind == "width":
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            require(math.isfinite(value) and value >= 0,
                    f"{label} must be a non-negative width; got {value!r}")
            return
        require(
            isinstance(value, str) and CSS_WIDTH.fullmatch(value) is not None,
            f"{label} must be a non-negative width or a CSS-style list of 1-4 widths; got {value!r}",
        )
        return

    if kind in NUMBER_RANGES:
        low, high = NUMBER_RANGES[kind]
        require(
            isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value) and low <= value <= high,
            f"{label} must be a finite number from {low:g} to {high:g}; got {value!r}",
        )
        return

    raise ValidationError(f"Internal validator schema error: unknown field kind {kind!r}")


def validate_shell_toml() -> dict[str, dict[str, object]]:
    files = sorted(ROOT.glob("shell.*.toml"))
    require(bool(files), "No shell.<section>.toml overrides were found")

    found_sections: set[str] = set()
    parsed: dict[str, dict[str, object]] = {}

    for path in files:
        require(path.is_file(), f"shell override is not a regular file: {path.name}")
        section = path.name.removeprefix("shell.").removesuffix(".toml")
        require(
            section in OMARCHY_SUPPORTED_SHELL_SECTIONS,
            f"{path.name} names an unsupported Omarchy shell section",
        )
        require(
            section in SECTION_FIELD_SCHEMAS,
            f"{path.name} has no validator schema; review the pinned Omarchy schema before adding it",
        )
        require(section not in found_sections, f"duplicate shell section override: {section}")
        found_sections.add(section)

        with path.open("rb") as source:
            values = tomllib.load(source)

        field_schema = SECTION_FIELD_SCHEMAS[section]
        for key, value in values.items():
            require(key in field_schema, f"{path.name} contains unsupported key {key!r}")
            _validate_shell_field(section, key, value, field_schema[key])

        parsed[path.name] = values

    missing = sorted(REQUIRED_THEME_SHELL_SECTIONS - found_sections)
    require(
        not missing,
        f"missing required shell overrides: {', '.join(f'shell.{name}.toml' for name in missing)}",
    )
    return parsed


def validate_contrast(
    colors: dict[str, str],
    shell: dict[str, dict[str, object]],
) -> None:
    required_pairs = (
        ("primary text / main background", colors["foreground"], colors["background"]),
        ("primary text / inset background", colors["foreground"], colors["dark_background"]),
        ("primary text / raised background", colors["foreground"], colors["lighter_background"]),
    )

    for name, foreground, background in required_pairs:
        ratio = contrast_ratio(foreground, background)
        require(ratio >= 4.5, f"{name} fails WCAG AA normal-text contrast: {ratio:.2f}:1")

    menu = shell.get("shell.menu.toml", {})
    selected = menu.get("selected-background")
    selected_alpha = menu.get("selected-background-alpha")
    require(isinstance(selected, str), "shell.menu.toml must define selected-background")
    require(
        isinstance(selected_alpha, (int, float)) and not isinstance(selected_alpha, bool),
        "shell.menu.toml must define selected-background-alpha",
    )
    selected_effective = blend(selected, colors["background"], float(selected_alpha))
    selected_fg = menu.get("selected-text", colors["bright_foreground"])
    ratio = contrast_ratio(str(selected_fg), selected_effective)
    require(ratio >= 4.5, f"selected menu text fails WCAG AA contrast: {ratio:.2f}:1")

    lock = shell.get("shell.lock.toml", {})
    lock_background = str(lock.get("background", colors["dark_background"]))
    for key in ("placeholder", "text-error"):
        value = lock.get(key)
        if value is not None:
            ratio = contrast_ratio(str(value), lock_background)
            require(ratio >= 4.5, f"lock {key} fails WCAG AA contrast: {ratio:.2f}:1")

    notifications = shell.get("shell.notifications.toml", {})
    countdown = notifications.get("countdown")
    notification_bg = notifications.get("background", colors["dark_background"])
    if countdown is not None:
        ratio = contrast_ratio(str(countdown), str(notification_bg))
        require(ratio >= 4.5, f"notification countdown fails WCAG AA contrast: {ratio:.2f}:1")


def validate_png(path: Path) -> tuple[int, int]:
    relative = path.relative_to(ROOT)
    require(path.is_file(), f"required background is missing: {relative}")
    data = path.read_bytes()

    require(data.startswith(PNG_SIGNATURE), f"invalid PNG signature: {relative}")
    offset = len(PNG_SIGNATURE)
    chunk_index = 0
    width = height = bit_depth = color_type = interlace = None
    idat_parts: list[bytes] = []
    seen_iend = False

    while offset < len(data):
        require(offset + 12 <= len(data), f"truncated PNG chunk header: {relative}")
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        chunk_type = data[offset + 4:offset + 8]
        chunk_start = offset + 8
        chunk_end = chunk_start + length
        crc_end = chunk_end + 4
        require(crc_end <= len(data), f"truncated PNG chunk data: {relative}")

        chunk_data = data[chunk_start:chunk_end]
        expected_crc = struct.unpack(">I", data[chunk_end:crc_end])[0]
        actual_crc = zlib.crc32(chunk_type + chunk_data) & 0xFFFFFFFF
        require(actual_crc == expected_crc, f"PNG CRC mismatch in {chunk_type!r}: {relative}")

        if chunk_index == 0:
            require(chunk_type == b"IHDR" and length == 13,
                    f"PNG must start with a valid IHDR: {relative}")
            width, height, bit_depth, color_type, compression, filtering, interlace = struct.unpack(
                ">IIBBBBB", chunk_data
            )
            require(compression == 0 and filtering == 0,
                    f"unsupported PNG compression/filter method: {relative}")
            require(interlace in (0, 1), f"invalid PNG interlace method: {relative}")
            channels_by_type = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
            require(color_type in channels_by_type, f"unsupported PNG color type: {relative}")
            valid_depths = {
                0: (1, 2, 4, 8, 16),
                2: (8, 16),
                3: (1, 2, 4, 8),
                4: (8, 16),
                6: (8, 16),
            }
            require(bit_depth in valid_depths[color_type],
                    f"invalid PNG bit depth: {relative}")
        elif chunk_type == b"IHDR":
            raise ValidationError(f"PNG contains more than one IHDR: {relative}")

        if chunk_type == b"IDAT":
            require(not seen_iend, f"PNG IDAT appears after IEND: {relative}")
            idat_parts.append(chunk_data)
        elif chunk_type == b"IEND":
            require(length == 0, f"PNG IEND chunk must be empty: {relative}")
            seen_iend = True
            offset = crc_end
            require(offset == len(data), f"unexpected data after PNG IEND: {relative}")
            break

        offset = crc_end
        chunk_index += 1

    require(width is not None and height is not None, f"PNG IHDR is missing: {relative}")
    require(width > 0 and height > 0, f"invalid PNG dimensions: {relative}")
    require(bool(idat_parts), f"PNG image data is missing: {relative}")
    require(seen_iend, f"PNG IEND chunk is missing: {relative}")

    try:
        decompressor = zlib.decompressobj()
        decoded = decompressor.decompress(b"".join(idat_parts)) + decompressor.flush()
    except zlib.error as error:
        raise ValidationError(f"PNG image data cannot be decompressed: {relative}: {error}") from error
    require(decompressor.eof, f"PNG image data stream is incomplete: {relative}")
    require(not decompressor.unused_data, f"unexpected trailing compressed data: {relative}")
    require(bool(decoded), f"PNG decoded image data is empty: {relative}")

    if interlace == 0:
        channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color_type]
        row_bytes = (width * channels * bit_depth + 7) // 8
        expected_size = (row_bytes + 1) * height
        require(
            len(decoded) == expected_size,
            f"PNG decoded data size mismatch for {relative}: expected {expected_size}, got {len(decoded)}",
        )

    require(
        math.isclose(width / height, 16 / 9, rel_tol=0, abs_tol=0.01),
        f"{relative} must be approximately 16:9; got {width}x{height}",
    )
    return width, height


def validate_markdown_links() -> None:
    link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for name in MARKDOWN_FILES:
        path = ROOT / name
        require(path.is_file(), f"documentation file is missing: {name}")
        content = path.read_text(encoding="utf-8")
        for target in link_pattern.findall(content):
            target = target.strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            relative = target.split("#", 1)[0]
            if relative:
                require(
                    (ROOT / relative).exists(),
                    f"{name} links to missing repository path: {relative}",
                )


def validate_background_attribution() -> None:
    path = ROOT / "BACKGROUNDS.md"
    require(path.is_file(), "background attribution document is missing: BACKGROUNDS.md")
    content = path.read_text(encoding="utf-8")
    missing = [fragment for fragment in REQUIRED_ATTRIBUTION if fragment not in content]
    require(
        not missing,
        f"BACKGROUNDS.md is missing required NixOS attribution details: {', '.join(missing)}",
    )
    require(
        "creativecommons.org/licenses/by/4.0/" in content,
        "BACKGROUNDS.md must link to the Creative Commons BY 4.0 license",
    )


def main() -> int:
    try:
        colors = validate_colors()
        shell = validate_shell_toml()
        validate_contrast(colors, shell)

        for relative in BACKGROUND_FILES:
            width, height = validate_png(ROOT / relative)
            print(f"OK  {relative} ({width}x{height})")

        validate_markdown_links()
        validate_background_attribution()

        print(f"OK  colors.toml ({len(REQUIRED_COLORS)} required color roles)")
        print(f"OK  {len(shell)} schema-validated shell TOML overrides")
        print("OK  WCAG AA contrast checks")
        print("OK  NixOS background attribution")
        print("OK  internal documentation links")
        print("Theme validation passed.")
        return 0
    except (OSError, tomllib.TOMLDecodeError, ValidationError) as error:
        print(f"Theme validation failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
