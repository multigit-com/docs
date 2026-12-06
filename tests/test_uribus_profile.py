from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class DocsUribusProfileTests(unittest.TestCase):
    def test_uribus_profile_and_mkdocs_config(self) -> None:
        self.assertTrue((ROOT / "mkdocs.yml").is_file())
        profile_path = ROOT / ".governance" / "uribus-autonomy.profile.v1.json"
        self.assertTrue(profile_path.is_file())
        profile = json.loads(profile_path.read_text(encoding="utf-8"))
        self.assertEqual(profile["schema"], "wellmanifest.logs/uribus-autonomy-profile/v1")
        self.assertEqual(len(profile["routeFamilies"]["requiredFamilies"]), 12)
        self.assertIn("proc://uribus/brief/get", profile["routeFamilies"]["forbiddenBusRoutes"])
        boundaries = profile["autonomyBoundaries"]
        self.assertFalse(boundaries["busGrantsExecutionAuthority"])
        self.assertFalse(boundaries["busGrantsLeaseAuthority"])
        self.assertFalse(boundaries["busGrantsMergeAuthority"])


if __name__ == "__main__":
    unittest.main()
