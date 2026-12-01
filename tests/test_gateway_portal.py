# -*- coding: utf-8 -*-
import unittest
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent


class TestGatewayPortal(unittest.TestCase):
    """Test suite per la validazione delle interfacce web e del Quadruplo Portale Gateway."""

    def test_quadruplo_portale_cards(self):
        """Verifica che il portale principale contenga tutte e 4 le schede di accesso."""
        portal_html = ROOT_DIR / "Deploy_NAS" / "portal" / "index.html"
        self.assertTrue(portal_html.exists(), "Il file del portale deve esistere")
        content = portal_html.read_text(encoding="utf-8")

        self.assertIn("TrueNAS SCALE", content)
        self.assertIn("Google Drive", content)
        self.assertIn("Piwigo", content)
        self.assertIn("Zyxel", content)

    def test_responsive_mobile_meta_tags(self):
        """Verifica presenza dei tag viewport corretti per display smartphone (Samsung Galaxy S23 Ultra)."""
        portal_html = ROOT_DIR / "Deploy_NAS" / "portal" / "index.html"
        content = portal_html.read_text(encoding="utf-8")
        self.assertIn('name="viewport"', content)
        self.assertIn("width=device-width", content)

    def test_scripts_revival_esistono(self):
        """Verifica che gli script principali di ottimizzazione e backend siano presenti."""
        self.assertTrue((ROOT_DIR / "scripts" / "Ottimizza_NAS_persistent.sh").exists())
        self.assertTrue((ROOT_DIR / "scripts" / "nas_backend.py").exists())
        self.assertTrue((ROOT_DIR / "Deploy_NAS" / "truenas" / "index.html").exists())


if __name__ == "__main__":
    unittest.main()
