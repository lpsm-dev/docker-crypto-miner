"""Keep the image publishing workflow on supported platforms and a token that does not expire."""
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

    def test_registry_login_uses_the_workflow_token(self):
        workflow = Path(".github/workflows/ci-build.yaml").read_text()
        build = re.search(r"^  build:\n(.*?)(?=^  \w)", workflow, re.MULTILINE | re.DOTALL).group(1)
        self.assertEqual(
            re.findall(r"^\s+password: (.+)$", workflow, re.MULTILINE),
            ["${{ secrets.GITHUB_TOKEN }}"],
            "Log in to GHCR with GITHUB_TOKEN: a stored personal token expires and stops publishing",
        )
        self.assertEqual(
            re.findall(r"^    permissions:\n((?:      .+\n)+)", build, re.MULTILINE),
            ["      contents: read\n      packages: write\n"],
            "The build job needs packages: write to push the image, and nothing more",
        )


if __name__ == "__main__":
    unittest.main()
