"""Keep the published platforms limited to those XMRig can be built for."""
import re
import unittest
from pathlib import Path


class ImagePolicy(unittest.TestCase):
    def test_published_platforms_are_supported_by_xmrig(self):
        workflow = Path(".github/workflows/ci-build.yaml").read_text()
        platforms = re.findall(r"^\s+platforms: (linux/\S+)$", workflow, re.MULTILINE)
        self.assertEqual(len(platforms), 1, "ci-build.yaml must publish one platform list")
        self.assertNotIn(
            "linux/arm/v6", platforms[0].split(","),
            "Remove linux/arm/v6 from ci-build.yaml: XMRig supports ARM from ARMv7, "
            "so the binary built for ARMv6 stops with an illegal instruction",
        )


if __name__ == "__main__":
    unittest.main()
