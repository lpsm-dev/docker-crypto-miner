"""Keep the published platforms limited to those XMRig can be built for."""
import re
import unittest
from pathlib import Path


class ImagePolicy(unittest.TestCase):
    def test_published_platforms_are_supported_by_xmrig(self):
        workflow = Path(".github/workflows/ci-build.yaml").read_text()
        platforms = re.findall(r"^\s+platforms: (.+)$", workflow, re.MULTILINE)
        self.assertEqual(
            platforms,
            ["all", "linux/amd64,linux/arm64,linux/arm/v7"],
            "Do not publish ARMv6 from ci-build.yaml: XMRig supports ARM from ARMv7, "
            "so the binary built for ARMv6 stops with an illegal instruction. For another "
            "platform, run its binary on that CPU before adding it here. The first item is "
            "the emulator setup",
        )


if __name__ == "__main__":
    unittest.main()
