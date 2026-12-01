#!/bin/sh
NAS_VOLUME_PATH="${NAS_VOLUME_PATH:-$(ls -d /i-data/* 2>/dev/null | head -n 1)}"
[ -z "$NAS_VOLUME_PATH" ] && NAS_VOLUME_PATH="/i-data/volume1"
# ==============================================================================
# OTTIMIZZAZIONE DEFINITIVA E PERMANENTE CALOS VAULT ? ZYXEL NSA325 v2 (v1.4.0)
# ==============================================================================
# Eseguito automaticamente all'avvio del NAS tramite /usr/local/zy-pkgs/etc/init.d/ZYPKG_DEPS.
# ==============================================================================

# Disabilita permanentemente dservice su memoria NAND flash
touch /etc/zyxel/dservice.disable 2>/dev/null

# Funzione per terminare un processo per nome o stringa cmdline
termina_processo() {
    pname="$1"
    for pid in $(ps | grep "$pname" | grep -v grep | grep -v "Ottimizza_NAS" | awk '{print $1}'); do
        kill -9 $pid 2>/dev/null
    done
}

# 1. Neutralizza immediatamente i binari inutili nella RAM /bin
cat << 'EOF' > /bin/zyfw_downloader
#!/bin/sh
exit 0
EOF
chmod +x /bin/zyfw_downloader 2>/dev/null

cat << 'EOF' > /bin/query_pkglst.sh
#!/bin/sh
exit 0
EOF
chmod +x /bin/query_pkglst.sh 2>/dev/null

# 2. Sotto-processo asincrono ritardato (attende che Zyxel rcS2 completi il boot)
(
    # Attesa per far completare tutti gli script di boot originali
    sleep 35

    # A. Ferma demoni insicuri, obsoleti e superflui
    /usr/sbin/dropbox.sh disable 2>/dev/null
    /etc/init.d/cups stop 2>/dev/null

    DEMONI="fileye.pyc cdsdaemon.pyc schedule_controller timer_source cupsd app_wd dropbox_hook DropboxMain nsuagent lld2d telnetd fadd pure-ftpd"
    for d in $DEMONI; do
        termina_processo "$d"
    done

    # B. Disconnette pipe interrotte e server syslog remoti dismessi (evita loop CPU 100%)
    if [ -f "/etc/syslog-ng/syslog-ng.conf" ]; then
        sed -i 's|destination(d_dropbox)|destination(d_console)|g' /etc/syslog-ng/syslog-ng.conf
        sed -i '/s_syslog_1/d' /etc/syslog-ng/syslog-ng.conf
        sed -i '/d_dropbox/d' /etc/syslog-ng/syslog-ng.conf
        sed -i '/d_syslog_server_1/d' /etc/syslog-ng/syslog-ng.conf
        killall syslog-ng 2>/dev/null
        sleep 1
        syslog-ng 2>/dev/null
    fi

    # C. Pulizia Crontab (rimuove download check, firmwares obsoleti e dsrv-mon)
    CRON_FILE="/var/spool/cron/crontabs/root"
    if [ -f "$CRON_FILE" ]; then
        sed -i '/zyfw_downloader/d' "$CRON_FILE"
        sed -i '/query_pkglst/d' "$CRON_FILE"
        sed -i '/dsrv-mon/d' "$CRON_FILE"

        # Ripristino o pulizia schedulazione Google Drive (se abilitata dall'utente)
        SCHED_CONF="$NAS_VOLUME_PATH/Google-Drive/.schedule.conf"
        sed -i '/sincronizza_gdrive.sh/d' "$CRON_FILE"
        if [ -f "$SCHED_CONF" ] && grep -q '^ENABLED=1' "$SCHED_CONF"; then
            MODE=$(grep '^MODE=' "$SCHED_CONF" | cut -d'=' -f2 | tr -d '\r\n ')
            INTERVAL=$(grep '^INTERVAL=' "$SCHED_CONF" | cut -d'=' -f2 | tr -d '\r\n ')
            SCHED_TIME=$(grep '^TIME=' "$SCHED_CONF" | cut -d'=' -f2 | tr -d '\r\n ')
            if [ "$MODE" = "interval" ]; then
                if [ "$INTERVAL" = "30m" ]; then
                    CRON_EXP="*/30 * * * *"
                elif [ "$INTERVAL" = "2h" ]; then
                    CRON_EXP="0 */2 * * *"
                elif [ "$INTERVAL" = "4h" ]; then
                    CRON_EXP="0 */4 * * *"
                elif [ "$INTERVAL" = "6h" ]; then
                    CRON_EXP="0 */6 * * *"
                else
                    CRON_EXP="0 * * * *"
                fi
                echo "$CRON_EXP /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1" >> "$CRON_FILE"
            else
                HH=$(echo "$SCHED_TIME" | cut -d':' -f1)
                MM=$(echo "$SCHED_TIME" | cut -d':' -f2)
                if [ -n "$HH" ] && [ -n "$MM" ]; then
                    echo "$MM $HH * * * /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1" >> "$CRON_FILE"
                fi
            fi
        fi

        killall -HUP crond 2>/dev/null
    fi

    # D. Ottimizzazioni Avanzate Kernel Linux, Storage I/O & Rete Gigabit (v2.0)
    # 1. Virtual Memory & Dirty Write Cache Tuning
    echo 10 > /proc/sys/vm/swappiness 2>/dev/null
    echo 50 > /proc/sys/vm/vfs_cache_pressure 2>/dev/null
    echo 20 > /proc/sys/vm/dirty_ratio 2>/dev/null
    echo 10 > /proc/sys/vm/dirty_background_ratio 2>/dev/null

    # 2. Storage SATA I/O (Scheduler NOOP & Depth Queues)
    for disk in sda sdb md0; do
        if [ -d "/sys/block/$disk/queue" ]; then
            [ -f "/sys/block/$disk/queue/scheduler" ] && echo noop > "/sys/block/$disk/queue/scheduler" 2>/dev/null
            [ -f "/sys/block/$disk/queue/nr_requests" ] && echo 512 > "/sys/block/$disk/queue/nr_requests" 2>/dev/null
            [ -f "/sys/block/$disk/queue/read_ahead_kb" ] && echo 4096 > "/sys/block/$disk/queue/read_ahead_kb" 2>/dev/null
        fi
    done

    # 3. Stack di Rete Gigabit (egiga0 & TCP Buffers)
    ifconfig egiga0 txqueuelen 2048 2>/dev/null
    echo 4194304 > /proc/sys/net/core/rmem_max 2>/dev/null
    echo 4194304 > /proc/sys/net/core/wmem_max 2>/dev/null
    echo 2500 > /proc/sys/net/core/netdev_max_backlog 2>/dev/null
    echo "4096 87380 4194304" > /proc/sys/net/ipv4/tcp_rmem 2>/dev/null
    echo "4096 65536 4194304" > /proc/sys/net/ipv4/tcp_wmem 2>/dev/null

    # E. Ripristino configurazione Apache per Doppio Gateway (TrueNAS / Zyxel)
    HTTPD_CONF="/etc/service_conf/httpd.conf"
    HTTPD_ZLD="/etc/service_conf/httpd_zld.conf"

    # Ripristino certificati SSL moderni (RSA 2048 / SHA-256) per Android 14 / One UI
    if [ -f "/usr/local/zy-pkgs/etc/ssl/CA.cer" ]; then
        cp -f /usr/local/zy-pkgs/etc/ssl/CA.cer /etc/service_conf/CA.cer
        cp -f /usr/local/zy-pkgs/etc/ssl/CA_key.cer /etc/service_conf/CA_key.cer
    fi

    if [ -f "$HTTPD_CONF" ]; then
        if ! grep -q '/pkg /pkg/' "$HTTPD_CONF"; then
            sed -i 's|AuthZyxelSkipPattern |AuthZyxelSkipPattern /pkg /pkg/ /pkg/portal /pkg/portal/ /pkg/truenas /pkg/truenas/ /pkg/gdrive /pkg/gdrive/ /pkg/piwigo /pkg/piwigo/ |g' "$HTTPD_CONF"
        fi
    fi

    if [ -f "$HTTPD_ZLD" ]; then
        # Normalizzazione slash e redirect portale v=4.2 (Quad Gateway)
        sed -i 's|\[R=301\]|\[R=302\]|g' "$HTTPD_ZLD"
        sed -i 's|pkg/portal/?v=3.[0-4]|pkg/portal/?v=4.2|g' "$HTTPD_ZLD"
        sed -i 's|pkg/portal/?v=3.4|pkg/portal/?v=4.2|g' "$HTTPD_ZLD"
        sed -i 's|r51009,/playzone,/|pkg/portal/?v=4.2|g' "$HTTPD_ZLD"
        if ! grep -q 'RewriteRule \^/pkg/portal\$' "$HTTPD_ZLD"; then
            sed -i '/RewriteEngine on/a RewriteRule ^/pkg/piwigo$ /pkg/piwigo/ [R=302,L]' "$HTTPD_ZLD"
            sed -i '/RewriteEngine on/a RewriteRule ^/pkg/gdrive$ /pkg/gdrive/ [R=302,L]' "$HTTPD_ZLD"
            sed -i '/RewriteEngine on/a RewriteRule ^/pkg/truenas$ /pkg/truenas/ [R=302,L]' "$HTTPD_ZLD"
            sed -i '/RewriteEngine on/a RewriteRule ^/pkg/portal$ /pkg/portal/ [R=302,L]' "$HTTPD_ZLD"
        fi
        if ! grep -q "pkg/portal" "$HTTPD_ZLD"; then
            sed -i '/RewriteEngine on/a RewriteRule ^/$ /pkg/portal/?v=4.2 [R=302]' "$HTTPD_ZLD"
        fi
    fi
    killall -HUP httpd 2>/dev/null

    # F. Liberazione della memoria RAM occupata dal page cache
    echo 3 > /proc/sys/vm/drop_caches

    # G. Secondo passaggio di sicurezza
    sleep 15
    for d in $DEMONI; do
        termina_processo "$d"
    done
    echo 3 > /proc/sys/vm/drop_caches

    # G2. Garanzia persistenza configurazione rclone su disco SATA
    mkdir -p /root/.config/rclone $NAS_VOLUME_PATH/Google-Drive
    if [ -f "$NAS_VOLUME_PATH/Google-Drive/.rclone.conf" ]; then
        ln -sf $NAS_VOLUME_PATH/Google-Drive/.rclone.conf /root/.config/rclone/rclone.conf
        chmod 600 $NAS_VOLUME_PATH/Google-Drive/.rclone.conf 2>/dev/null
    fi

    # G3. Garanzia certificati SSL/TLS CA moderni per Rclone e Google APIs
    mkdir -p /etc/ssl/certs
    if [ -f "/usr/local/zy-pkgs/etc/ssl/certs/ca-certificates.crt" ]; then
        ln -sf /usr/local/zy-pkgs/etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
        ln -sf /usr/local/zy-pkgs/etc/ssl/certs/ca-certificates.crt /etc/ssl/cert.pem
    fi

    # H. Avvio loop persistente telemetria live e backend operativo per Calos Vault TrueNAS Edition
    if [ -f "/usr/local/zy-pkgs/etc/init.d/nas_backend.py" ]; then
        python /usr/local/zy-pkgs/etc/init.d/nas_backend.py >/dev/null 2>&1 &
    fi

    # H2. Avvio automatico sincronizzazione Google Drive in background ad ogni accensione
    if [ -f "/usr/local/zy-pkgs/bin/sincronizza_gdrive.sh" ]; then
        /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1 &
    fi

    # I0. Ottimizzazione Globale Samba (Windows Gigabit & AIO)
    if [ -f "/etc/samba/smb.conf" ]; then
        sed -i 's|socket options =.*|socket options = IPTOS_LOWDELAY TCP_NODELAY|g' /etc/samba/smb.conf
        sed -i 's|load printers = yes|load printers = no|g' /etc/samba/smb.conf
        sed -i 's|printing = cups|printing = bsd|g' /etc/samba/smb.conf
        if ! grep -q 'aio read size' /etc/samba/smb.conf; then
            cat << 'SMB_OPT' > /tmp/samba_opt.py
with open('/etc/samba/smb.conf', 'r') as f:
    s = f.read()
if '[global]' in s and 'aio read size' not in s:
    opts = "[global]\n\taio read size = 16384\n\taio write size = 16384\n\tread raw = yes\n\twrite raw = yes\n\tlarge readwrite = yes"
    s = s.replace('[global]', opts, 1)
    with open('/etc/samba/smb.conf', 'w') as f:
        f.write(s)
SMB_OPT
            python /tmp/samba_opt.py 2>/dev/null
            rm -f /tmp/samba_opt.py 2>/dev/null
        fi
        killall -HUP smbd 2>/dev/null
    fi

    # I. Garanzia condivisioni Progetti e Google-Drive su Samba ad ogni avvio
    if ! grep -q '\[Progetti\]' /etc/samba/smb.conf 2>/dev/null; then
        cat << 'SMB_PROGETTI' >> /etc/samba/smb.conf

[Progetti]
	path = $NAS_VOLUME_PATH/Progetti
	guest ok = yes
	read only = no
	writable = yes
	browseable = yes
	force user = admin
	force group = root
	create mask = 0777
	directory mask = 0777
	force create mode = 0777
	force directory mode = 0777
	follow symlinks = yes
	strict allocate = yes
SMB_PROGETTI
        killall -HUP smbd 2>/dev/null
    fi

    if ! grep -q '\[Google-Drive\]' /etc/samba/smb.conf 2>/dev/null; then
        cat << 'SMB_GDRIVE' >> /etc/samba/smb.conf

[Google-Drive]
	path = $NAS_VOLUME_PATH/Google-Drive
	guest ok = yes
	read only = no
	writable = yes
	browseable = yes
	force user = admin
	force group = root
	create mask = 0777
	directory mask = 0777
	force create mode = 0777
	force directory mode = 0777
	follow symlinks = yes
	strict allocate = yes
SMB_GDRIVE
        killall -HUP smbd 2>/dev/null
    fi

    if ! grep -q '\[Google-Foto\]' /etc/samba/smb.conf 2>/dev/null; then
        cat << 'SMB_GFOTO' >> /etc/samba/smb.conf

[Google-Foto]
	path = $NAS_VOLUME_PATH/Google-Foto
	guest ok = yes
	read only = no
	writable = yes
	browseable = yes
	force user = admin
	force group = root
	create mask = 0777
	directory mask = 0777
	force create mode = 0777
	force directory mode = 0777
	follow symlinks = yes
	strict allocate = yes
SMB_GFOTO
        killall -HUP smbd 2>/dev/null
    fi

    # J. Collegamento per interfaccia classica Zyxel (1.HDD 4 TB e admin)
    /usr/sbin/sata_autoshare_linker.sh 2>/dev/null
    mkdir -p $NAS_VOLUME_PATH/admin/Progetti $NAS_VOLUME_PATH/admin/Google-Drive $NAS_VOLUME_PATH/admin/Google-Foto 2>/dev/null
    if ! grep -q '$NAS_VOLUME_PATH/admin/Progetti' /proc/mounts; then
        mount --bind $NAS_VOLUME_PATH/Progetti $NAS_VOLUME_PATH/admin/Progetti 2>/dev/null
    fi
    if ! grep -q '$NAS_VOLUME_PATH/admin/Google-Drive' /proc/mounts; then
        mount --bind $NAS_VOLUME_PATH/Google-Drive $NAS_VOLUME_PATH/admin/Google-Drive 2>/dev/null
    fi
    if ! grep -q '$NAS_VOLUME_PATH/admin/Google-Foto' /proc/mounts; then
        mount --bind $NAS_VOLUME_PATH/Google-Foto $NAS_VOLUME_PATH/admin/Google-Foto 2>/dev/null
    fi

    if [ -f "/usr/local/zy-pkgs/etc/init.d/aggiorna_telemetria_nas.sh" ]; then
        (
            while true; do
                /usr/local/zy-pkgs/etc/init.d/aggiorna_telemetria_nas.sh >/dev/null 2>&1
                sleep 15
            done
        ) &
    fi
) &

exit 0
