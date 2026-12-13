"""Offline checks for the BlinkyOps package layout and standalone notices."""

import hashlib
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
OPEN_SPEC = {"blinkyops", "blinkyops-explore", "blinkyops-plan", "blinkyops-revise",
             "blinkyops-apply", "blinkyops-sync", "blinkyops-archive"}
SUPERPOWERS = {"blinkyops-debug", "blinkyops-review", "blinkyops-verify"}
EXPECTED = OPEN_SPEC | SUPERPOWERS | {"blinkyops-release"}
DIGESTS = {
    "OpenSpec": "7f478b75fcd5ba243710589e44333520ec1542267193209a17fd57c1e48b05ed",
    "Superpowers": "a37e0e9697144819e1d965176ac4ae5bc3fa02d11e7812036bbcadf6dafe2400",
}


def read(path):
    return path.read_text(encoding="utf-8")


class PackageChecks(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual({p.name for p in SKILLS.iterdir() if p.is_dir()}, EXPECTED)
        for name in EXPECTED:
            with self.subTest(name=name):
                text = read(SKILLS / name / "SKILL.md")
                self.assertTrue(text.startswith("---\n"))
                header, body = text[4:].split("\n---\n", 1)
                self.assertIn(f"name: {name}", header.splitlines())
                self.assertIn("license: MIT", header.splitlines())
                self.assertRegex(header, r"(?m)^description: >-\n  .{1,1024}$")
                self.assertIn("# ", body)

    def test_navigation(self):
        for readme in ("README.md", "README_EN.md"):
            links = set(re.findall(r"\(skills/([^/]+)/SKILL\.md\)", read(ROOT / readme)))
            self.assertEqual(links, EXPECTED)
        route = read(SKILLS / "blinkyops" / "SKILL.md")
        for name in EXPECTED - {"blinkyops"}:
            self.assertIn(chr(96) + name + chr(96), route)

    def test_relative_links(self):
        for page in ROOT.rglob("*.md"):
            if ".git" in page.parts:
                continue
            for link in re.findall(r"\]\(([^)]+)\)", read(page)):
                if link.startswith(("https://", "#")):
                    continue
                target = (page.parent / link.split("#")[0]).resolve()
                base = SKILLS / page.relative_to(SKILLS).parts[0] if page.is_relative_to(SKILLS) else ROOT
                self.assertTrue(target.is_relative_to(base) and target.exists(), (page, link))

    def test_license_snapshots(self):
        for name, digest in DIGESTS.items():
            text = read(ROOT / "licenses" / f"{name}-MIT.txt")
            self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), digest)

    def test_standalone_notices(self):
        notices = read(ROOT / "THIRD_PARTY_NOTICES.md")
        for name in EXPECTED:
            with self.subTest(name=name):
                content = read(SKILLS / name / "LICENSE")
                self.assertIn(read(ROOT / "LICENSE"), content)
                self.assertIn(name, notices)
                if name in OPEN_SPEC | SUPERPOWERS:
                    source = "OpenSpec" if name in OPEN_SPEC else "Superpowers"
                    self.assertIn(read(ROOT / "licenses" / f"{source}-MIT.txt"), content)


if __name__ == "__main__":
    unittest.main(verbosity=2)
