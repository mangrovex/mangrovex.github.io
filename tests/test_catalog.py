import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import yaml

SPEC = importlib.util.spec_from_file_location("build_projects", Path(__file__).resolve().parents[1] / "scripts/build_projects.py")
module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(module)


class CatalogTests(unittest.TestCase):
    def test_only_explicitly_allowed_private_repositories_are_published(self):
        repos = [
            {"name": "public-new", "private": False, "html_url": "https://github.com/mangrovex/public-new", "archived": False},
            {"name": "approved", "private": True, "description": "Approved"},
            {"name": "unapproved-secret", "private": True, "description": "Hidden"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / "data/projects.yml").write_text(yaml.safe_dump({"private_allowlist": ["APPROVED"]}))
            with patch.object(module, "ROOT", root), patch.object(module, "fetch_repos", return_value=repos):
                module.main()
            output = json.loads((root / "data/projects.json").read_text())
        self.assertEqual([p["name"] for p in output["projects"]], ["public-new", "approved"])
        self.assertEqual(output["projects"][1], {"name": "approved", "desc": "Approved", "vis": "private"})
        self.assertEqual(output["counts"], {"active": 2, "public": 1, "private": 1})
        self.assertNotIn("unapproved-secret", json.dumps(output))

    def test_missing_allowlist_does_not_replace_catalog(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "data").mkdir()
            (root / "data/projects.yml").write_text("{}")
            dest = root / "data/projects.json"
            dest.write_text("existing")
            with patch.object(module, "ROOT", root), self.assertRaises(ValueError):
                module.main()
            self.assertEqual(dest.read_text(), "existing")


if __name__ == "__main__":
    unittest.main()
