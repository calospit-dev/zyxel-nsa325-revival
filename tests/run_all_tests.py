# -*- coding: utf-8 -*-
"""
Esecutore Master Suite Test Automatici Calos Vault / NAS (TrueNAS Edition)
"""
import unittest
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT_DIR / "scripts"
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

if __name__ == "__main__":
    print("=" * 70)
    print("  SUITE DI TEST AUTOMATICI — CALOS VAULT / TRUENAS EDITION (NAS)  ")
    print("=" * 70)

    loader = unittest.TestLoader()
    suite = loader.discover(start_dir=str(Path(__file__).parent), pattern="test_*.py")

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    print("\n" + "=" * 70)
    if result.wasSuccessful():
        print(f"✅ ESITO POSITIVO: Tutti i {result.testsRun} test automatici del NAS hanno avuto SUCCESSO!")
        print("=" * 70)
        sys.exit(0)
    else:
        print(f"❌ ESITO NEGATIVO: {len(result.failures)} fallimenti, {len(result.errors)} errori su {result.testsRun} test.")
        print("=" * 70)
        sys.exit(1)
