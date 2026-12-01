#!/bin/sh
NAS_VOLUME_PATH="${NAS_VOLUME_PATH:-$(ls -d /i-data/* 2>/dev/null | head -n 1)}"
[ -z "$NAS_VOLUME_PATH" ] && NAS_VOLUME_PATH="/i-data/volume1"
# Safe Shutdown Script for ZyXEL NSA325 v2
echo "[$(date)] Arresto programmato richiesto." >> $NAS_VOLUME_PATH/Google-Drive/.logs/shutdown.log

# 1. Ferma watchdog riavvio
killall auto_reboot.sh 2>/dev/null

# 2. Chiudi rclone con grazia (attendi che finisca i blocchi correnti)
killall -TERM rclone 2>/dev/null
sleep 5

# 3. Flush cache disco
sync
sleep 3
sync

echo "[$(date)] Disco sincronizzato. Esecuzione poweroff hardware." >> $NAS_VOLUME_PATH/Google-Drive/.logs/shutdown.log

# 4. Spegni NAS e parcheggia testine HDD
/sbin/poweroff
