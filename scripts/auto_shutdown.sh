#!/bin/sh
NAS_VOLUME_PATH="${NAS_VOLUME_PATH:-$(ls -d /i-data/* 2>/dev/null | head -n 1)}"
[ -z "$NAS_VOLUME_PATH" ] && NAS_VOLUME_PATH="/i-data/volume1"
LOGFILE="$NAS_VOLUME_PATH/Google-Drive/.logs/auto_shutdown.log"
echo "[$(date)] Watchdog spegnimento automatico attivato. Monitoraggio download rclone in corso..." >> "$LOGFILE"

while true; do
    RCLONE_COUNT=$(ps | grep '[r]clone' | wc -l)
    if [ "$RCLONE_COUNT" -eq 0 ] && [ ! -d /proc/4618 ] && [ ! -d /proc/4685 ]; then
        echo "[$(date)] Tutti i download di Google Drive sono COMPLETATI!" >> "$LOGFILE"
        echo "[$(date)] Sincronizzazione filesystem e svuotamento cache disco (sync)..." >> "$LOGFILE"
        sync
        sleep 5
        sync
        sleep 5
        echo "[$(date)] Spegnimento pulito del NAS in corso via /sbin/poweroff..." >> "$LOGFILE"
        sync
        /sbin/poweroff
        exit 0
    fi
    sleep 30
done
