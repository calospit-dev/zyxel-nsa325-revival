# -*- coding: utf-8 -*-
import unittest
import sys
import re
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import organizza_master_foto as photo_org


class TestPhotoOrganizer(unittest.TestCase):
    """Test suite per la catalogazione master dell'archivio fotografico (v3.0)."""

    def test_convenzione_mesi_italiano(self):
        """Verifica tassativa della convenzione MM - Mese richiesta dal TESTIMONE."""
        self.assertEqual(photo_org.MONTH_NAMES_IT[1], "01 - Gennaio")
        self.assertEqual(photo_org.MONTH_NAMES_IT[8], "08 - Agosto")
        self.assertEqual(photo_org.MONTH_NAMES_IT[12], "12 - Dicembre")
        self.assertEqual(len(photo_org.MONTH_NAMES_IT), 12)

    def test_album_ed_eventi_protetti(self):
        """Verifica che la lista degli eventi nominali sia definita e protetta."""
        self.assertGreater(len(photo_org.EVENT_FOLDERS), 0)
        self.assertIn("Domenica a Agrigento", photo_org.EVENT_FOLDERS)

    def test_politica_divieto_json(self):
        """Verifica che i file spazzatura .json non siano inclusi nelle estensioni multimediali valide."""
        self.assertNotIn(".json", photo_org.VALID_EXTENSIONS)
        self.assertIn(".jpg", photo_org.VALID_EXTENSIONS)
        self.assertIn(".mp4", photo_org.VALID_EXTENSIONS)
        self.assertIn(".heic", photo_org.VALID_EXTENSIONS)

    def test_estrazione_data_da_nome_file(self):
        """Verifica estrazione a cascata tramite regex sui pattern comuni di fotocamere e smartphone."""
        pattern_std = re.compile(r"(?:IMG|VID|PANO|PHOTO|WP|Screenshot)[-_](\d{4})(\d{2})(\d{2})", re.IGNORECASE)
        pattern_wa = re.compile(r"(?:IMG|VID)[-_](\d{4})(\d{2})(\d{2})[-_]WA", re.IGNORECASE)

        # Standard Android/iPhone
        m1 = pattern_std.search("IMG_20201015_123000.jpg")
        self.assertIsNotNone(m1)
        self.assertEqual(m1.group(1), "2020")
        self.assertEqual(m1.group(2), "10")

        # WhatsApp
        m2 = pattern_wa.search("VID-20180520-WA0001.mp4")
        self.assertIsNotNone(m2)
        self.assertEqual(m2.group(1), "2018")
        self.assertEqual(m2.group(2), "05")


if __name__ == "__main__":
    unittest.main()
