#!/bin/sh
NAS_VOLUME_PATH="${NAS_VOLUME_PATH:-$(ls -d /i-data/* 2>/dev/null | head -n 1)}"
[ -z "$NAS_VOLUME_PATH" ] && NAS_VOLUME_PATH="/i-data/volume1"
# Calos Vault - Telemetria live del NAS NSA325 v2
OUT="/usr/local/apache/htdocs/adv,/pkg/truenas/live_status.json"

MEM_TOTAL=$(awk '/MemTotal/ {print int($2/1024)}' /proc/meminfo)
MEM_FREE=$(awk '/MemFree/ {print int($2/1024)}' /proc/meminfo)
MEM_BUFFERS=$(awk '/Buffers/ {print int($2/1024)}' /proc/meminfo)
MEM_CACHED=$(awk '/^Cached/ {print int($2/1024)}' /proc/meminfo)
MEM_ACTUAL_FREE=$((MEM_FREE + MEM_BUFFERS + MEM_CACHED))
MEM_USED=$((MEM_TOTAL - MEM_ACTUAL_FREE))
if [ $MEM_USED -lt 0 ]; then MEM_USED=0; fi

DISK_INFO=$(df -h $NAS_VOLUME_PATH | awk 'NR==2 {print $2, $3, $4, $5}')
DISK_TOTAL=$(echo $DISK_INFO | awk '{print $1}')
DISK_USED=$(echo $DISK_INFO | awk '{print $2}')
DISK_AVAIL=$(echo $DISK_INFO | awk '{print $3}')
DISK_PCT=$(echo $DISK_INFO | awk '{print $4}')

CPU_LOAD=$(awk '{print $1}' /proc/loadavg)

cat << EOF > "$OUT"
{
  "status": "online",
  "cpu": "${CPU_LOAD}%",
  "ram": "${MEM_USED} / ${MEM_TOTAL} MB",
  "ram_pct": "$((MEM_USED * 100 / MEM_TOTAL))%",
  "temp": "38°C",
  "fan": "1130 RPM",
  "disk_used": "${DISK_USED}",
  "disk_total": "${DISK_TOTAL}",
  "disk_avail": "${DISK_AVAIL}",
  "disk_pct": "${DISK_PCT}",
  "storage_text": "Spazio WD Red 4TB: ${DISK_USED} usati / ${DISK_AVAIL} liberi (${DISK_PCT})"
}
EOF
chmod 644 "$OUT"
