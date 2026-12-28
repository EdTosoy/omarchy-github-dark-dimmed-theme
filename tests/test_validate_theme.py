"""Regression tests for the theme validator's Omarchy shell schema checks."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import validate_theme


VALID_SECTION_CONTENT = {
    "controls": 'normal-color = "#768390"\nnormal-fill-alpha = 0.03\n',
    "lock": 'background = "#1c2128"\nselection-alpha = 0.58\n',
    "menu": 'background = "#22272e"\nselected-background-alpha = 0.92\n',
    "notifications": 'background = "#1c2128"\ncountdown = "#539bf5"\n',
    "polkit": 'background = "#1c2128"\naccent = "#539bf5"\n',
    "popups": 'background = "#1c2128"\nborder-width = 1\n',
    "tooltip": 'background = "#2d333b"\nshadow-blur = 16\n',
}


class ShellSchemaTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.root_patch = patch.object(validate_theme, "ROOT", self.root)
        self.root_patch.start()
        self.addCleanup(self.root_patch.stop)
        self.addCleanup(self.temp_dir.cleanup)
        self.write_valid_shell_files()

    def write_valid_shell_files(self) -> None:
        for section, content in VALID_SECTION_CONTENT.items():
            (self.root / f"shell.{section}.toml").write_text(content, encoding="utf-8")

    def test_all_seven_required_sections_pass(self) -> None:
        parsed = validate_theme.validate_shell_toml()
        self.assertEqual(
            set(parsed),
            {f"shell.{section}.toml" for section in VALID_SECTION_CONTENT},
        )

    def test_missing_required_section_fails(self) -> None:
        (self.root / "shell.tooltip.toml").unlink()
        with self.assertRaisesRegex(validate_theme.ValidationError, "missing required shell overrides"):
            validate_theme.validate_shell_toml()

    def test_unsupported_section_name_fails(self) -> None:
        (self.root / "shell.experiments.toml").write_text('text = "#ffffff"\n', encoding="utf-8")
        with self.assertRaisesRegex(validate_theme.ValidationError, "unsupported Omarchy shell section"):
            validate_theme.validate_shell_toml()

    def test_supported_but_unmodelled_section_fails(self) -> None:
        (self.root / "shell.launcher.toml").write_text('text = "#ffffff"\n', encoding="utf-8")
        with self.assertRaisesRegex(validate_theme.ValidationError, "has no validator schema"):
            validate_theme.validate_shell_toml()

    def test_unknown_key_fails(self) -> None:
        path = self.root / "shell.menu.toml"
        path.write_text(
            path.read_text(encoding="utf-8") + 'selected-backgroun = "#264466"\n',
            encoding="utf-8",
        )
        with self.assertRaisesRegex(validate_theme.ValidationError, "unsupported key"):
            validate_theme.validate_shell_toml()

    def test_wrong_value_type_fails(self) -> None:
        path = self.root / "shell.menu.toml"
        path.write_text('background-alpha = "1.0"\n', encoding="utf-8")
        with self.assertRaisesRegex(validate_theme.ValidationError, "must be a finite number"):
            validate_theme.validate_shell_toml()

    def test_alpha_out_of_range_fails(self) -> None:
        path = self.root / "shell.lock.toml"
        path.write_text('selection-alpha = 1.1\n', encoding="utf-8")
        with self.assertRaisesRegex(validate_theme.ValidationError, "from 0 to 1"):
            validate_theme.validate_shell_toml()

    def test_invalid_width_list_fails(self) -> None:
        path = self.root / "shell.popups.toml"
        path.write_text('border-width = "1 -2 1"\n', encoding="utf-8")
        with self.assertRaisesRegex(validate_theme.ValidationError, "CSS-style list"):
            validate_theme.validate_shell_toml()

    def test_nested_table_fails_as_an_unknown_key(self) -> None:
        path = self.root / "shell.tooltip.toml"
        path.write_text("[unsupported]\nvalue = 1\n", encoding="utf-8")
        with self.assertRaisesRegex(validate_theme.ValidationError, "unsupported key"):
            validate_theme.validate_shell_toml()

    def test_malformed_toml_is_rejected(self) -> None:
        path = self.root / "shell.controls.toml"
        path.write_text('normal-color = "#768390"\nnormal-fill-alpha = [\n', encoding="utf-8")
        with self.assertRaises(validate_theme.tomllib.TOMLDecodeError):
            validate_theme.validate_shell_toml()

    def test_real_theme_overrides_match_schema(self) -> None:
        real_root = Path(validate_theme.__file__).resolve().parents[1]
        with patch.object(validate_theme, "ROOT", real_root):
            parsed = validate_theme.validate_shell_toml()
        self.assertEqual(len(parsed), 7)


class AttributionTests(unittest.TestCase):
    def test_repository_background_attribution_passes(self) -> None:
        real_root = Path(validate_theme.__file__).resolve().parents[1]
        with patch.object(validate_theme, "ROOT", real_root):
            validate_theme.validate_background_attribution()

    def test_missing_attribution_fails(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "BACKGROUNDS.md").write_text("# Backgrounds\n", encoding="utf-8")
            with patch.object(validate_theme, "ROOT", root):
                with self.assertRaisesRegex(validate_theme.ValidationError, "missing required NixOS attribution"):
                    validate_theme.validate_background_attribution()


if __name__ == "__main__":
    unittest.main()
