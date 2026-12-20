"""Keep release tags independent from the reviewed changelog commit."""
import json
import re
import unittest
from pathlib import Path


class ReleasePolicy(unittest.TestCase):
    def test_generated_changes_require_review(self):
        config = json.loads(Path(".github/config/.releaserc.json").read_text())
        plugins = dict(config["plugins"])
        self.assertNotIn("@semantic-release/git", plugins)
        self.assertEqual(plugins["@semantic-release/changelog"]["changelogFile"], "CHANGELOG.md")
        self.assertFalse(any(r.get("type") == "chore" and r.get("release")
                             for r in plugins["@semantic-release/commit-analyzer"].get("releaseRules", [])))
        workflow = Path(".github/workflows/release.yaml").read_text()
        actions = re.findall(r"uses: lpsm-dev/lpsm-dev/.github/actions/propose-generated@([a-f0-9]{40})", workflow)
        self.assertEqual(len(actions), 2)
        self.assertEqual(actions[0], actions[1])
        self.assertEqual(workflow.count("kind: changelog"), 2)
        self.assertLess(workflow.index("preflight: 'true'"), workflow.index("semantic-release --extends"))
        self.assertLess(workflow.index("semantic-release --extends"), workflow.index("Queue changelog"))
        self.assertIn("persist-credentials: false", workflow)
        self.assertIn("github.ref == 'refs/heads/main'", workflow)
        self.assertIn("permissions: {}", workflow)
        self.assertIn("timeout-minutes:", workflow)
        self.assertNotIn("git push", workflow)
        self.assertNotIn("pull_request_target", workflow)


if __name__ == "__main__":
    unittest.main()
