from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RELEASE_CONTRACT = (
    ROOT / "release-manifests" / "v1.0.3" / "RELEASE_ASSETS.json"
)


class MediaContractTests(unittest.TestCase):
    def test_v103_media_release_contract_is_exact(self) -> None:
        contract = json.loads(RELEASE_CONTRACT.read_text(encoding="utf-8"))
        self.assertEqual(contract["tag"], "v1.0.3")
        assets = contract["assets"]
        names = [item["name"] for item in assets]
        self.assertEqual(len(names), 13)
        self.assertEqual(len(names), len(set(names)))
        self.assertIn("00-full-demo-privacy-sanitized.mp4", names)
        self.assertFalse(any(name.endswith(".zip") or "team-photo" in name for name in names))
        self.assertIn("SHA256SUMS.txt", names)
        for item in assets:
            self.assertGreater(item["bytes"], 0)
            self.assertRegex(item["sha256"], r"^[0-9a-f]{64}$")
            self.assertTrue(item["media_type"])
            self.assertTrue(item["role"])


if __name__ == "__main__":
    unittest.main()
