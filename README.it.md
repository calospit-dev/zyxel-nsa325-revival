[Read in English](README.md)

# Zyxel NSA325 Revival

![Preview](docs/images/preview.jpg)

Strumenti, script e gateway web unificato per modernizzare ed estendere la vita dei NAS Zyxel NSA325 v2 fuori supporto.

## Funzionalità

- **Gateway Web Unificato (`Deploy_NAS/`):** portale web che unifica interfaccia stile TrueNAS, sync Google Drive, galleria Piwigo e backup WP-Vault.
- **Sync Ibrida Google Drive (`tools_gdrive/`, `scripts/`):** script automatici basati su rclone e procedura guidata (`COLLEGA_GOOGLE_DRIVE.py`).
- **Ottimizzazione NAS & Telemetria (`scripts/`):** ottimizzazione persistente all'avvio (`Ottimizza_NAS_persistent.sh`), fix configurazione SMB (`fix_smb_conf.py`) e telemetria hardware (`telemetria.py`).
- **Spegnimento Sicuro (`safe_shutdown.sh`):** smontaggio pulito del volume e spegnimento del NAS.

## Requisiti

- Zyxel NSA325 (o NAS compatibile ARMv5/Debian) con accesso SSH
- Python 3.8+ (per gli script di gestione e configurazione)

## Configurazione

1. Copia `.env.example` in `.env` e imposta `NAS_HOST`, `NAS_SSH_USER`, `NAS_SSH_PASS` e `NAS_VOLUME_PATH`.
2. Esegui `python tools_gdrive/COLLEGA_GOOGLE_DRIVE.py` per configurare la sincronizzazione Google Drive.
3. Esegui i test:
   ```bash
   pytest tests/
   ```

## Licenza

MIT
