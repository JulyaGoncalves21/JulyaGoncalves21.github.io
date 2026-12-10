"""Static checks: translation parity, references, public-safety boundary (no browser needed).

Run: python tests/test_static.py
"""
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "pt", "es")
FORBIDDEN = [
    r"\\\\vcn", r"vcn\.ds\.volvo", r"volvogroup\.sharepoint", r"sharepoint\.com/sites", r"\ba\d{6}\b",
    r"\bUTMS\b", r"\bCIGAM\b", r"AutoGer[eê]ncia", r"seminovosvolvo", r"gestao\.", r"Mercado Livre",
    r"Caminh[oõ]es e Carretas", r"BRCWBBYD", r"private_key", r"password", r"token\s*[:=]",
]


def load(lang):
    return json.loads((ROOT / "content" / f"{lang}.json").read_text(encoding="utf-8"))


def flatten(obj, prefix=""):
    out = {}
    for key, value in obj.items():
        path = f"{prefix}{key}"
        if isinstance(value, dict):
            out.update(flatten(value, path + "."))
        else:
            out[path] = value
    return out


class Collector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.keys, self.sources, self.ids, self.dialog_targets = set(), set(), set(), set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for name in ("data-i18n", "data-i18n-aria", "data-i18n-alt", "data-i18n-list"):
            if name in a:
                self.keys.add(a[name])
        if "data-i18n-src" in a:
            self.sources.add(a["data-i18n-src"])
        if tag == "img" and a.get("src"):
            self.sources.add(a["src"])
        if "id" in a:
            self.ids.add(a["id"])
        if "data-dialog" in a:
            self.dialog_targets.add(a["data-dialog"])


class StaticChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.copy = {lang: flatten(load(lang)) for lang in LANGS}
        cls.html = (ROOT / "index.html").read_text(encoding="utf-8")
        cls.parsed = Collector()
        cls.parsed.feed(cls.html)

    def test_same_structure_in_all_languages(self):
        for lang in ("pt", "es"):
            self.assertEqual(set(self.copy["en"]), set(self.copy[lang]), f"{lang}.json keys differ from en.json")

    def test_no_empty_or_untranslated_values(self):
        allowed_same = re.compile(r"^(Power BI|Python|PowerShell|Kaizen|NPS|Leads?|Logs?|Quick|Standard|PDCA|.*Market Company.*|Regional|Destino|DAX.*)$")
        for path, value in self.copy["en"].items():
            for lang in ("pt", "es"):
                other = self.copy[lang][path]
                self.assertTrue(isinstance(other, str) and other.strip(), f"{lang}:{path} empty")
                if len(value) > 18 and value == other and not allowed_same.match(value):
                    self.fail(f"{lang}:{path} looks untranslated: {value!r}")

    def test_every_html_key_exists(self):
        for key in self.parsed.keys:
            for lang in LANGS:
                self.assertIn(key, self.copy[lang], f"{key} missing in {lang}.json")
                self.assertIsInstance(self.copy[lang][key], str)

    def test_images_exist_for_every_language(self):
        self.assertGreaterEqual(len(self.parsed.sources), 20)
        for src in self.parsed.sources:
            for lang in LANGS:
                path = ROOT / src.replace("{lang}", lang)
                self.assertTrue(path.exists(), f"missing image {path}")

    def test_dialog_targets_exist(self):
        self.assertEqual(len(self.parsed.dialog_targets), 6)
        for target in self.parsed.dialog_targets:
            self.assertIn(target, self.parsed.ids)

    def test_public_assets_are_safe(self):
        files = [ROOT / "index.html", ROOT / "script.js", *(ROOT / "content").glob("*.json"),
                 *(ROOT / "assets").rglob("*.svg")]
        for file in files:
            text = file.read_text(encoding="utf-8")
            for pattern in FORBIDDEN:
                self.assertIsNone(re.search(pattern, text, re.IGNORECASE), f"{pattern} found in {file.name}")
            if file.suffix == ".svg":
                self.assertNotRegex(text, r"<image|<script|href=\"http|xlink:href|<foreignObject", file.name)
                self.assertNotIn("Volvo", text, file.name)

    def test_case_studies_have_required_sections(self):
        for case in ("pricing", "tower", "publication", "vehicle", "kaizen", "analytics"):
            for field in ("status", "challenge", "contribution", "solution", "value", "methods", "learnings"):
                self.assertIn(f"{case}.{field}", self.copy["en"], f"{case}.{field}")
                self.assertIn(f'data-i18n="{case}.{field}"', self.html, f"{case}.{field} not rendered")


if __name__ == "__main__":
    unittest.main(verbosity=1)
