"""Check device matching and the package list for Snapdragon laptops."""

from pathlib import Path
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]


class SnapdragonProfiles(unittest.TestCase):
    def test_x_series_tuning_only_applies_to_supported_x_series_boards(self):
        platform = tomllib.loads((ROOT / "platform.toml").read_text())
        self.assertEqual(platform["arch"], "aarch64")
        profiles = platform["profiles"]
        baseline = platform["baseline"]
        self.assertEqual(profiles[baseline], "baseline")
        self.assertEqual(profiles["snapdragon-x"], "oryon_1")
        boards = platform["device_tree"]
        self.assertEqual(set(boards), set(profiles))
        tuned = set(boards["snapdragon-x"])
        self.assertEqual(tuned, {"qcom,x1e80100", "qcom,x1p42100"})
        self.assertLess(tuned, set(boards[baseline]))
        self.assertIn("qcom,sc8280xp", boards[baseline])
        self.assertTrue(all(board.startswith("qcom,") and "*" not in board for board in boards[baseline]))

    def test_the_board_keeps_its_graphics_drivers_and_boot_manager(self):
        lines = (ROOT / "config/exclude-packages.list").read_text().splitlines()
        excluded = {line.strip() for line in lines if not line.lstrip().startswith("#")}
        self.assertLessEqual({"refind", "vulkan-intel", "vulkan-radeon", "vulkan-nouveau"}, excluded)
