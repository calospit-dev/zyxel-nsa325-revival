#!/bin/sh
NAS_VOLUME_PATH="${NAS_VOLUME_PATH:-$(ls -d /i-data/* 2>/dev/null | head -n 1)}"
[ -z "$NAS_VOLUME_PATH" ] && NAS_VOLUME_PATH="/i-data/volume1"
LOGFILE="$NAS_VOLUME_PATH/Google-Drive/.logs/auto_reboot.log"
echo "[$(date)] Watchdog di riavvio automatico post-download ATTIVATO." >> "$LOGFILE"

while true; do
    RCLONE_COUNT=$(ps | grep '[r]clone' | wc -l)
    if [ "$RCLONE_COUNT" -eq 0 ] && [ ! -d /proc/4011 ] && [ ! -d /proc/16597 ]; then
        echo "[$(date)] Tutti i download Google Drive sono COMPLETATI AL 100%!" >> "$LOGFILE"
        echo "[$(date)] Svuotamento cache di scrittura disco SATA (sync)..." >> "$LOGFILE"
        sync
        sleep 5
        sync
        sleep 5
        echo "[$(date)] Riavvio pulito del NAS in esecuzione (attendi ~1m 45s)..." >> "$LOGFILE"
        sync
        reboot
        exit 0
    fi
    sleep 20
done
