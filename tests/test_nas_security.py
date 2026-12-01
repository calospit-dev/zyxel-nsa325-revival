# -*- coding: utf-8 -*-
import unittest
import sys
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT_DIR / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import nas_backend


class TestNasSecurity(unittest.TestCase):
    """Test suite per la sanitizzazione dei percorsi e la sicurezza del backend NAS."""

    def setUp(self):
        self.base_storage = os.path.abspath(nas_backend.BASE_STORAGE)

    def test_safe_path_legittimo(self):
        """Verifica che un percorso normale rimanga all'interno di BASE_STORAGE."""
        p = nas_backend.safe_path("Foto/Vacanze_2026")
        self.assertTrue(p.startswith(self.base_storage))
        self.assertTrue(p.endswith(os.path.normpath("Foto/Vacanze_2026")))

    def test_safe_path_blocco_traversal_semplice(self):
        """Verifica che tentativi di risalita con ../ non escano mai da BASE_STORAGE."""
        p = nas_backend.safe_path("../../etc/passwd")
        self.assertTrue(p.startswith(self.base_storage))
        self.assertEqual(p, os.path.join(self.base_storage, "etc", "passwd"))

    def test_safe_path_blocco_traversal_profondo(self):
        """Verifica che sequenze ripetute di ../ vengano totalmente neutralizzate."""
        p = nas_backend.safe_path("../../../../../../../../../bin/busybox")
        self.assertTrue(p.startswith(self.base_storage))
        self.assertFalse(p.startswith("/bin"))

    def test_safe_path_blocco_backslash_windows(self):
        """Verifica che percorsi con backslash Windows vengano normalizzati e bloccati."""
        p = nas_backend.safe_path("..\\..\\etc\\shadow")
        self.assertTrue(p.startswith(self.base_storage))
        self.assertNotIn("etc/shadow", p)

    def test_safe_path_vuoto_o_nullo(self):
        """Verifica che una stringa vuota restituisca la radice esatta di BASE_STORAGE."""
        self.assertEqual(nas_backend.safe_path(""), self.base_storage)
        self.assertEqual(nas_backend.safe_path(None), self.base_storage)
        self.assertEqual(nas_backend.safe_path("/"), self.base_storage)


if __name__ == "__main__":
    unittest.main()
