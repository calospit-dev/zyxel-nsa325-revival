#!/bin/sh
NAS_VOLUME_PATH="${NAS_VOLUME_PATH:-$(ls -d /i-data/* 2>/dev/null | head -n 1)}"
[ -z "$NAS_VOLUME_PATH" ] && NAS_VOLUME_PATH="/i-data/volume1"
# ==============================================================================
# CALOS VAULT - SINCRONIZZAZIONE AUTOMATICA GOOGLE DRIVE MULTI-ACCOUNT (v2.0)
# ==============================================================================
# Garanzia CA certs
if [ ! -f /etc/ssl/certs/ca-certificates.crt ] && [ -f /usr/local/zy-pkgs/etc/ssl/certs/ca-certificates.crt ]; then
    mkdir -p /etc/ssl/certs
    ln -sf /usr/local/zy-pkgs/etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
    ln -sf /usr/local/zy-pkgs/etc/ssl/certs/ca-certificates.crt /etc/ssl/cert.pem
fi

CONF="/root/.config/rclone/rclone.conf"
if [ ! -f "$CONF" ] && [ -f "$NAS_VOLUME_PATH/Google-Drive/.rclone.conf" ]; then
    CONF="$NAS_VOLUME_PATH/Google-Drive/.rclone.conf"
fi
BASE_DIR="$NAS_VOLUME_PATH/Google-Drive"
LOG_DIR="$NAS_VOLUME_PATH/Google-Drive/.logs"
RCLONE="/usr/local/zy-pkgs/bin/rclone"

mkdir -p "$BASE_DIR" "$LOG_DIR"

if [ ! -f "$CONF" ]; then
    echo "[$(date)] Nessun account Google Drive configurato in $CONF" > "$LOG_DIR/status.log"
    exit 0
fi

REMOTES=$(grep '^\[' "$CONF" | tr -d '[]')
TARGET_ACCOUNT="$1"
NORM_TARGET=$(echo "$TARGET_ACCOUNT" | tr -cd 'a-zA-Z0-9' | tr 'A-Z' 'a-z')

for r in $REMOTES; do
    r=$(echo "$r" | tr -d '\r\n ')
    [ -z "$r" ] && continue

    # Estrae email esplicita dal blocco di configurazione
    explicit_email=$(awk -v remote="$r" '$0 == ("[" remote "]") {flag=1; next} /^\[/ {flag=0} flag && /^email/ {sub(/^[^=]+=[ \t]*/, ""); print; exit}' "$CONF")
    if [ -n "$explicit_email" ]; then
        folder="$explicit_email"
    else
        folder=$(echo "$r" | sed 's/^gdrive_//')
    fi
    folder=$(echo "$folder" | tr -d '\r\n ')

    # Filtro account se richiesto
    if [ -n "$NORM_TARGET" ]; then
        NORM_EMAIL=$(echo "$folder" | tr -cd 'a-zA-Z0-9' | tr 'A-Z' 'a-z')
        NORM_REM=$(echo "$r" | tr -cd 'a-zA-Z0-9' | tr 'A-Z' 'a-z')
        case "$NORM_EMAIL" in
            *"$NORM_TARGET"*) ;;
            *)
                case "$NORM_REM" in
                    *"$NORM_TARGET"*) ;;
                    *) continue ;;
                esac
                ;;
        esac
    fi

    target="$BASE_DIR/$folder"
    mkdir -p "$target"
    log_name=$(echo "$folder" | tr '@.' '__')
    log="$LOG_DIR/${log_name}.log"
    
    echo "==================================================" >> "$log"
    echo "[$(date)] Avvio sync incrementale per: $folder (remote: $r)" >> "$log"
    
    $RCLONE --config "$CONF" sync "${r}:" "$target" \
        --transfers 4 \
        --checkers 4 \
        --stats 10s \
        --tpslimit 10 \
        --drive-pacer-min-sleep 200ms \
        --retries 10 \
        --retries-sleep 5s \
        --low-level-retries 10 \
        --drive-export-formats docx,xlsx,pptx,pdf \
        --log-file="$log" \
        --log-level INFO
    
    RC_EXIT=$?
    NOW_STR=$(date '+%d/%m/%Y %H:%M')
    if [ $RC_EXIT -eq 0 ]; then
        echo "[$NOW_STR] Sincronizzazione terminata con successo per: $folder" >> "$log"
        echo "$NOW_STR" > "$LOG_DIR/.last_sync_${log_name}"
    else
        echo "[$NOW_STR] Sincronizzazione completata (codice: $RC_EXIT) per: $folder" >> "$log"
        echo "$NOW_STR" > "$LOG_DIR/.last_sync_${log_name}"
    fi
done

chmod -R 777 "$BASE_DIR" 2>/dev/null
