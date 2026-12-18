import json
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from peregrinacao.core import DEMO_INPUT, grafico_svg, plan
from peregrinacao.server import health
from peregrinacao.web import I18N, PAGINA

ROOT = os.path.join(os.path.dirname(__file__), "..")


class TestCore(unittest.TestCase):
    def test_demo_summary(self):
        result = plan(DEMO_INPUT)
        self.assertEqual(result["summary"]["total_km"], 174.0)
        self.assertEqual(result["summary"]["total_days"], 8)
        self.assertEqual(result["warnings"], ['long_stage', 'lodging_gap', 'no_water'])
        self.assertEqual(len(result["items"]), 7)

    def test_chart_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg())
        self.assertIn("ARA 1858", grafico_svg())

    def test_health(self):
        self.assertEqual(health(), {"ok": True, "agente": "ara1858", "porta": 18580})


class TestTrilingual(unittest.TestCase):
    def test_equal_i18n_keys(self):
        keys = {lang: sorted(d) for lang, d in I18N.items()}
        self.assertEqual(keys["pt"], keys["en"])
        self.assertEqual(keys["es"], keys["en"])
        self.assertGreaterEqual(len(keys["en"]), 20)

    def test_page_selector_and_saved_preference(self):
        for want in ("localStorage", 'data-lang="en"', 'data-lang="pt"', 'data-lang="es"'):
            self.assertIn(want, PAGINA)

    def test_readmes_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("README.pt-BR.md", text)
            self.assertIn("README.es.md", text)
            self.assertIn("assets/demo.gif", text)


if __name__ == "__main__":
    unittest.main()
