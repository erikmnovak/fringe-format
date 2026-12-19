"""Cross-check the documentation, figures and public command line."""
import json
from pathlib import Path
import re
import shlex
import subprocess
import sys
import unittest
import xml.etree.ElementTree as xml

from reference.fringe import read_text

ROOT = Path(__file__).resolve().parents[1]
DOCS = (list(ROOT.glob("*.md")) +
        [p for dirname in ("examples", "guide", "conformance", "reference", "spec")
         for p in (ROOT / dirname).rglob("*.md")])


def run_cli(args):
    return subprocess.run([sys.executable, "-m", "reference", *args],
                          capture_output=True, text=True, cwd=ROOT, timeout=90)


class Documentation(unittest.TestCase):
    def test_links_and_anchors(self):
        linked = set()
        for doc in DOCS:
            text = doc.read_text(encoding="utf-8")
            self.assertEqual(text.count("```") % 2, 0, doc)
            for url in re.findall(r"\[[^]\n]+\]\(([^)\n]+)\)", text):
                if url.startswith("https://"):
                    continue
                path, _, anchor = url.partition("#")
                target = (doc.parent / path).resolve() if path else doc
                self.assertTrue(target.is_relative_to(ROOT), url)
                self.assertTrue(target.is_file(), f"{doc}: {url}")
                if anchor:
                    headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                    self.assertIn(anchor, [re.sub(r"[^\w -]", "", h).lower().replace(" ", "-")
                                           for h in headings])
                linked.add(target)
        self.assertFalse(set((ROOT / "examples").rglob("*.fringe")) - linked)
        self.assertFalse(set((ROOT / "diagrams").glob("*.svg")) - linked)
        self.assertFalse(set(DOCS) - {ROOT/"README.md"} - linked)

    def test_examples_in_prose(self):
        files = {p.read_text(encoding="utf-8") for p in (ROOT / "examples").rglob("*")
                 if p.suffix in (".fringe", ".scc")}
        for doc in DOCS:
            text = doc.read_text(encoding="utf-8")
            for language, body in re.findall(r"```(\w+)\n(.*?)```", text, re.S):
                if language == "json":
                    json.loads(body)
                elif body.startswith(("fringe\n", "fringe ")) and body.endswith("end\n"):
                    self.assertEqual(body.splitlines()[0], "fringe")
                    read_text(body)
                    self.assertIn(body, files)
                elif body.startswith("scc2020\n"):
                    self.assertIn(body, files)

    def test_figures(self):
        ns = "{http://www.w3.org/2000/svg}"
        for path in (ROOT / "diagrams").glob("*.svg"):
            svg = xml.parse(path).getroot()
            self.assertTrue(svg.findtext(ns+"title"))
            self.assertTrue(svg.findtext(ns+"desc"))
            self.assertIn("viewBox", svg.attrib)
            self.assertIsNone(svg.find(".//"+ns+"script"))

    def test_documented_commands(self):
        for doc in DOCS:
            for line in doc.read_text(encoding="utf-8").splitlines():
                if not line.startswith("python3 -m reference "):
                    continue
                with self.subTest(command=line):
                    args = shlex.split(line)[3:]
                    result = run_cli(args)
                    expected = int(args[0] == "compare" and args[-1] == "1/25")
                    self.assertEqual(result.returncode, expected, result.stderr)
                    if args[0] in ("format", "from-json"):
                        read_text(result.stdout)
                    else:
                        data = json.loads(result.stdout)
                        if args[0] in ("compare", "claim"):
                            self.assertEqual(data["matched_regions"], not expected)

    def test_supported_syntax_and_unsupported_semantics(self):
        file = "examples/subanalytic/projected-arc.fringe"
        result = run_cli(["parse", file])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["language"], "RestrictedAnalytic")
        for action in (["check", file], ["to-json", file], ["at", file, "0,1"]):
            refusal = run_cli(action)
            self.assertEqual(refusal.returncode, 3)
            self.assertFalse(refusal.stdout)
            self.assertTrue(refusal.stderr.startswith("unsupported:"))
        limited = run_cli(["at", "examples/basic/interval.fringe", "1"*257])
        self.assertEqual(limited.returncode, 3)
        self.assertTrue(limited.stderr.startswith("unresolved:"))

    def test_cli_errors(self):
        for args, code in [
            (["check", "conformance/invalid/not-up.fringe"], 1),
            (["parse", "conformance/invalid/duplicate-entry.fringe"], 1),
            (["parse", "conformance/unsupported/required-extension.fringe"], 3),
            (["parse", "conformance/unsupported/future-language.fringe"], 3),
            (["at", "examples/basic/interval.fringe"], 2),
        ]:
            result = run_cli(args)
            self.assertEqual(result.returncode, code, result.stderr)
            self.assertFalse(result.stdout)
            self.assertTrue(result.stderr)
            self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
