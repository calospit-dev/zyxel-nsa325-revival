[Leggi in Italiano](README.it.md)

# Zyxel NSA325 Revival

![Preview](docs/images/preview.jpg)

Tools, scripts, and web gateway interfaces to modernize and extend end-of-life Zyxel NSA325 v2 NAS devices.

## Features

- **Unified Web Gateway (`Deploy_NAS/`):** Clean web portal unifying TrueNAS-style UI, Google Drive sync, Piwigo gallery, and WP-Vault backup views.
- **Google Drive Hybrid Sync (`tools_gdrive/`, `scripts/`):** Automated rclone-based sync scripts and setup helper (`COLLEGA_GOOGLE_DRIVE.py`).
- **NAS Optimization & Telemetry (`scripts/`):** Persistent startup optimization (`Ottimizza_NAS_persistent.sh`), SMB configuration fixes (`fix_smb_conf.py`), and hardware telemetry (`telemetria.py`).
- **Safe Shutdown (`safe_shutdown.sh`):** Cleanly unmounts and powers down the NAS volume.

## Requirements

- Zyxel NSA325 (or compatible ARMv5/Debian-based NAS) with SSH access
- Python 3.8+ (for management and setup scripts)

## Setup

1. Copy `.env.example` to `.env` and set `NAS_HOST`, `NAS_SSH_USER`, `NAS_SSH_PASS`, and `NAS_VOLUME_PATH`.
2. Run `python tools_gdrive/COLLEGA_GOOGLE_DRIVE.py` to configure Google Drive sync.
3. Run tests:
   ```bash
   pytest tests/
   ```

## License

MIT

## Evolution & Changelog

- **Phase 1 — Hardware & OS Optimization:** Startup tuning scripts (`Ottimizza_NAS_persistent.sh`), SMB fixes, and hardware telemetry for EOL Zyxel NSA325 v2.
- **Phase 2 — Google Drive Hybrid Sync:** Integrated `rclone` automation and guided setup (`COLLEGA_GOOGLE_DRIVE.py`).
- **Phase 3 — Unified Web Gateway (`v1.0.0`):** Added unified web portal (`Deploy_NAS/`) combining storage, sync, gallery, and backup views.
