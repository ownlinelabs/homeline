import json
import py_compile
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class HomelineSmokeTest(unittest.TestCase):
    def test_python_files_compile(self):
        py_files = [p for p in ROOT.rglob("*.py") if ".git" not in p.parts]
        self.assertTrue(py_files, "Expected at least one Python file")
        for path in py_files:
            with self.subTest(file=path.relative_to(ROOT)):
                py_compile.compile(str(path), doraise=True)

    def test_shell_scripts_syntax(self):
        sh_files = [p for p in ROOT.rglob("*.sh") if ".git" not in p.parts]
        for path in sh_files:
            with self.subTest(file=path.relative_to(ROOT)):
                result = subprocess.run(
                    ["bash", "-n", str(path)], capture_output=True, text=True
                )
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_shopping_manifest_valid_json(self):
        manifest = ROOT / "shopping-pwa" / "manifest.json"
        data = json.loads(manifest.read_text(encoding="utf-8"))
        self.assertIn("name", data)

    def test_required_assets_exist(self):
        for rel in (
            "dashboard/build.py",
            "shopping-pwa/index.html",
            "shopping-pwa/server.py",
            "docs/index.html",
        ):
            with self.subTest(file=rel):
                path = ROOT / rel
                self.assertTrue(path.is_file(), f"Missing {rel}")
                self.assertGreater(path.stat().st_size, 0, f"Empty {rel}")

    def test_no_stale_personal_org_urls(self):
        stale = (
            "github.com/jackberrycarter/homeline",
            "raw.githubusercontent.com/jackberrycarter/",
            "jackberrycarter.github.io/",
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.name == "test_smoke.py":
                continue
            if path.suffix not in {".md", ".py", ".sh", ".ps1", ".html"}:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            for pattern in stale:
                with self.subTest(file=path.relative_to(ROOT), pattern=pattern):
                    self.assertNotIn(pattern, text)


if __name__ == "__main__":
    unittest.main()
