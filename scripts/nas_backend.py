#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import sys
import cgi
import time
import shutil
import urlparse
import urllib
import re
import subprocess
from BaseHTTPServer import BaseHTTPRequestHandler, HTTPServer

PORT = 8088
BASE_STORAGE = os.getenv("NAS_VOLUME_PATH", "/i-data/volume1")

def get_rclone_states():
    mapping = {}
    if not os.path.exists("/proc"):
        return mapping
    for pid_dir in os.listdir("/proc"):
        if not pid_dir.isdigit():
            continue
        cmd_file = os.path.join("/proc", pid_dir, "cmdline")
        try:
            with open(cmd_file, "rb") as f:
                cmd = f.read().replace("\0", " ")
            if "rclone" in cmd and "sync" in cmd:
                state = "running"
                status_file = os.path.join("/proc", pid_dir, "status")
                with open(status_file, "r") as sf:
                    for l in sf:
                        if l.startswith("State:"):
                            if "T" in l:
                                state = "paused"
                            break
                for token in cmd.split():
                    if token.startswith("gdrive_") and token.endswith(":"):
                        mapping[token[:-1]] = {"pid": pid_dir, "state": state}
        except:
            pass
    return mapping

def get_usb_ports_info():
    ports = {
        "front_usb3": {"name": "Porta Frontale USB 3.0 (Blu)", "type": "USB 3.0 SuperSpeed", "connected": False, "device": "Nessun dispositivo connesso"},
        "rear_usb1": {"name": "Porta Posteriore 1", "type": "USB 2.0 Hi-Speed", "connected": False, "device": "Nessun dispositivo connesso"},
        "rear_usb2": {"name": "Porta Posteriore 2", "type": "USB 2.0 Hi-Speed", "connected": False, "device": "Nessun dispositivo connesso"}
    }
    path = "/proc/bus/usb/devices"
    if os.path.exists(path):
        try:
            with open(path, "r") as f:
                cur_bus = None
                cur_dev = None
                cur_port = None
                cur_prod = ""
                cur_mfr = ""
                for line in f:
                    line = line.strip()
                    if line.startswith("T:"):
                        if cur_bus == "02" and cur_dev and int(cur_dev) > 1:
                            ports["front_usb3"]["connected"] = True
                            d_name = ("%s %s" % (cur_mfr, cur_prod)).strip()
                            ports["front_usb3"]["device"] = d_name if d_name else "Dispositivo USB 3.0 Connesso"
                        elif cur_bus == "01" and cur_dev and int(cur_dev) > 2:
                            p_key = "rear_usb1" if (cur_port == "00" or cur_port == "01") else "rear_usb2"
                            ports[p_key]["connected"] = True
                            d_name = ("%s %s" % (cur_mfr, cur_prod)).strip()
                            ports[p_key]["device"] = d_name if d_name else "Dispositivo USB 2.0 Connesso"
                        cur_prod = ""
                        cur_mfr = ""
                        tokens = line.split()
                        for t in tokens:
                            if t.startswith("Bus="): cur_bus = t.split("=")[1]
                            elif t.startswith("Dev#="): cur_dev = t.split("=")[1]
                            elif t.startswith("Port="): cur_port = t.split("=")[1]
                    elif line.startswith("S:  Manufacturer="):
                        cur_mfr = line.split("=", 1)[1].strip()
                    elif line.startswith("S:  Product="):
                        cur_prod = line.split("=", 1)[1].strip()
                if cur_bus == "02" and cur_dev and int(cur_dev) > 1:
                    ports["front_usb3"]["connected"] = True
                    d_name = ("%s %s" % (cur_mfr, cur_prod)).strip()
                    ports["front_usb3"]["device"] = d_name if d_name else "Dispositivo USB 3.0 Connesso"
                elif cur_bus == "01" and cur_dev and int(cur_dev) > 2:
                    p_key = "rear_usb1" if (cur_port == "00" or cur_port == "01") else "rear_usb2"
                    ports[p_key]["connected"] = True
                    d_name = ("%s %s" % (cur_mfr, cur_prod)).strip()
                    ports[p_key]["device"] = d_name if d_name else "Dispositivo USB 2.0 Connesso"
        except:
            pass
    return ports

def get_account_last_sync(email):
    log_dir = os.path.join(BASE_STORAGE, "Google-Drive", ".logs")
    if not os.path.exists(log_dir):
        return ""
    log_name = email.replace("@", "_").replace(".", "_")
    marker_file = os.path.join(log_dir, ".last_sync_" + log_name)
    if os.path.exists(marker_file):
        try:
            with open(marker_file, "r") as f:
                val = f.read().strip()
                if val:
                    return val
        except:
            pass
    clean_target = re.sub(r'[^a-zA-Z0-9]', '', email).lower()
    for fn in os.listdir(log_dir):
        if fn.endswith(".log"):
            fn_clean = re.sub(r'[^a-zA-Z0-9]', '', fn).lower()
            if clean_target in fn_clean:
                fp = os.path.join(log_dir, fn)
                try:
                    tail = os.popen("tail -n 25 '%s'" % fp).read()
                    lines = tail.splitlines()
                    for l in reversed(lines):
                        if "Sincronizzazione terminata" in l:
                            m = re.search(r'\[([^\]]+)\]', l)
                            if m:
                                return m.group(1)
                            return "Recente"
                except:
                    pass
    return ""

def read_schedule_conf():
    path = os.path.join(BASE_STORAGE, "Google-Drive", ".schedule.conf")
    enabled = False
    mode = "daily"
    interval = "1h"
    sched_time = "02:00"
    if os.path.exists(path):
        with open(path, "r") as f:
            for l in f:
                l = l.strip()
                if l.startswith("ENABLED="):
                    enabled = (l.split("=", 1)[1].strip() == "1")
                elif l.startswith("MODE="):
                    mode = l.split("=", 1)[1].strip()
                elif l.startswith("INTERVAL="):
                    interval = l.split("=", 1)[1].strip()
                elif l.startswith("TIME="):
                    sched_time = l.split("=", 1)[1].strip()
    return enabled, mode, interval, sched_time

def update_cron_schedule(enabled, mode, interval, sched_time):
    conf_path = os.path.join(BASE_STORAGE, "Google-Drive", ".schedule.conf")
    with open(conf_path, "w") as f:
        f.write("ENABLED=%s\nMODE=%s\nINTERVAL=%s\nTIME=%s\n" % (
            "1" if enabled else "0",
            mode,
            interval,
            sched_time
        ))
    
    cron_file = "/var/spool/cron/crontabs/root"
    lines = []
    if os.path.exists(cron_file):
        with open(cron_file, "r") as f:
            for l in f:
                if "sincronizza_gdrive.sh" not in l:
                    lines.append(l.rstrip("\r\n"))
    
    if enabled:
        if mode == "interval":
            if interval == "30m":
                cron_line = "*/30 * * * * /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1"
            elif interval == "2h":
                cron_line = "0 */2 * * * /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1"
            elif interval == "4h":
                cron_line = "0 */4 * * * /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1"
            elif interval == "6h":
                cron_line = "0 */6 * * * /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1"
            else: # 1h default
                cron_line = "0 * * * * /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1"
            lines.append(cron_line)
        else: # daily orario fisso
            if ":" in sched_time:
                parts = sched_time.split(":")
                hh = parts[0].strip()
                mm = parts[1].strip()
                if hh.isdigit() and mm.isdigit():
                    cron_line = "%s %s * * * /usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1" % (str(int(mm)), str(int(hh)))
                    lines.append(cron_line)
    
    with open(cron_file, "w") as f:
        f.write("\n".join(lines) + "\n")
    os.system("killall -HUP crond 2>/dev/null")

def safe_path(rel_path):
    rel_path = rel_path.replace("\\", "/").strip("/")
    parts = [p for p in rel_path.split("/") if p and p != "." and p != ".."]
    cleaned = "/".join(parts)
    return os.path.join(BASE_STORAGE, cleaned)

class NasApiHandler(BaseHTTPRequestHandler):
    def _send_cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Content-Disposition")

    def do_OPTIONS(self):
        self.send_response(200)
        self._send_cors_headers()
        self.end_headers()

    def do_GET(self):
        parsed = urlparse.urlparse(self.path)
        path = parsed.path
        params = urlparse.parse_qs(parsed.query)

        if path == "/api/ping":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            self.wfile.write('{"status":"pong","os":"linux-arm","port":%d}' % PORT)
            return

        if path == "/api/status":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            status_file = "/usr/local/apache/htdocs/adv,/pkg/truenas/live_status.json"
            if os.path.exists(status_file):
                with open(status_file, "r") as f:
                    self.wfile.write(f.read())
            else:
                self.wfile.write('{"status":"online"}')
            return

        if path == "/api/system/usb":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            usb_info = get_usb_ports_info()
            f_u = usb_info["front_usb3"]
            r1_u = usb_info["rear_usb1"]
            r2_u = usb_info["rear_usb2"]
            payload = '{"front_usb3":{"connected":%s,"device":"%s"},"rear_usb1":{"connected":%s,"device":"%s"},"rear_usb2":{"connected":%s,"device":"%s"}}' % (
                "true" if f_u["connected"] else "false", f_u["device"].replace('"', '\\"'),
                "true" if r1_u["connected"] else "false", r1_u["device"].replace('"', '\\"'),
                "true" if r2_u["connected"] else "false", r2_u["device"].replace('"', '\\"')
            )
            self.wfile.write(payload)
            return

        if path == "/api/gdrive/accounts":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            
            proc_states = get_rclone_states()

            accounts = []
            conf_path = "/root/.config/rclone/rclone.conf"
            if not os.path.exists(conf_path) and os.path.exists(os.path.join(BASE_STORAGE, "Google-Drive", ".rclone.conf")):
                conf_path = os.path.join(BASE_STORAGE, "Google-Drive", ".rclone.conf")
            if os.path.exists(conf_path):
                current_acc = {}
                with open(conf_path, "r") as f:
                    for line in f:
                        line = line.strip()
                        if line.startswith("[") and line.endswith("]"):
                            if current_acc:
                                accounts.append(current_acc)
                            remote = line[1:-1]
                            current_acc = {"remote": remote, "email": remote.replace("gdrive_", "")}
                        elif "=" in line and current_acc:
                            k, v = line.split("=", 1)
                            k = k.strip()
                            v = v.strip()
                            if k == "email":
                                current_acc["email"] = v
                    if current_acc:
                        accounts.append(current_acc)
            items = []
            for acc in accounts:
                folder_name = acc.get("email") or acc.get("remote")
                folder_path = os.path.join(os.path.join(BASE_STORAGE, "Google-Drive"), folder_name)
                remote = acc.get("remote", "")
                proc_info = proc_states.get(remote, {})
                acc_state = proc_info.get("state", "idle")
                acc_pid = proc_info.get("pid", "")
                last_sync = get_account_last_sync(acc.get("email", ""))
                items.append('{"remote":"%s","email":"%s","folder":"%s","state":"%s","pid":"%s","last_sync":"%s"}' % (
                    remote.replace('"', '\\"'),
                    acc.get("email","").replace('"', '\\"'),
                    folder_path.replace('"', '\\"'),
                    acc_state,
                    acc_pid,
                    last_sync.replace('"', '\\"')
                ))
            self.wfile.write("[" + ",".join(items) + "]")
            return

        if path == "/api/gdrive/schedule":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            enabled, mode, interval, sched_time = read_schedule_conf()
            self.wfile.write('{"enabled":%s,"mode":"%s","interval":"%s","time":"%s"}' % (
                "true" if enabled else "false",
                mode,
                interval,
                sched_time
            ))
            return

        if path == "/api/gdrive/log":
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self._send_cors_headers()
            self.end_headers()
            target_acc = params.get("email", [""])[0].strip()
            log_dir = os.path.join(BASE_STORAGE, "Google-Drive", ".logs")
            if target_acc and os.path.exists(log_dir):
                target_clean = re.sub(r'[^a-zA-Z0-9]', '', target_acc).lower()
                matched_fp = None
                for fn in os.listdir(log_dir):
                    if fn.endswith(".log"):
                        fn_clean = re.sub(r'[^a-zA-Z0-9]', '', fn).lower()
                        if target_clean in fn_clean:
                            matched_fp = os.path.join(log_dir, fn)
                            break
                if matched_fp and os.path.exists(matched_fp):
                    tail = os.popen("tail -n 30 '%s'" % matched_fp).read()
                    self.wfile.write(tail if tail.strip() else "[In attesa di eventi di sincronizzazione...]")
                else:
                    self.wfile.write("[In attesa del primo avvio di sincronizzazione...]")
                return

            logs = []
            if os.path.exists(log_dir):
                for fn in os.listdir(log_dir):
                    if fn.endswith(".log"):
                        fp = os.path.join(log_dir, fn)
                        tail = os.popen("tail -n 25 '%s'" % fp).read()
                        logs.append("--- LOG: %s ---\n%s" % (fn, tail))
            if not logs:
                self.wfile.write("Nessun log di sincronizzazione ancora presente.")
            else:
                self.wfile.write("\n\n".join(logs))
            return

        if path == "/api/processes":
            procs = []
            load_str = "0.00, 0.00, 0.00"
            try:
                with open('/proc/loadavg', 'r') as f:
                    parts_l = f.read().split()[:3]
                    load_str = ", ".join(parts_l)
            except:
                pass

            try:
                ps_out = os.popen("ps").read().splitlines()
                for line in ps_out:
                    line = line.strip()
                    if not line or "PID USER" in line:
                        continue
                    parts = line.split()
                    if len(parts) >= 4 and parts[0].isdigit():
                        pid = parts[0]
                        user = parts[1]
                        vsz = parts[2]
                        vsz_str = vsz
                        if vsz.isdigit():
                            kb = int(vsz)
                            if kb >= 1024:
                                vsz_str = "%.1f MB" % (kb / 1024.0)
                            else:
                                vsz_str = "%d KB" % kb
                        elif vsz.endswith("m"):
                            vsz_str = "%s MB" % vsz[:-1]

                        stat = parts[3]
                        cmd_idx = 4
                        if len(parts) > 4 and parts[4] in ["<", "N", "s", "l", "+"]:
                            stat = stat + " " + parts[4]
                            cmd_idx = 5
                        
                        cmd = " ".join(parts[cmd_idx:]) if len(parts) > cmd_idx else "--"
                        safe_cmd = cmd.replace('\\', '\\\\').replace('"', '\\"')
                        safe_user = user.replace('"', '\\"')
                        procs.append('{"pid":"%s","user":"%s","stat":"%s","vsz":"%s","cmd":"%s"}' % (
                            pid, safe_user, stat, vsz_str, safe_cmd
                        ))
            except Exception as e:
                pass

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            self.wfile.write('{"load":"%s","total":%d,"processes":[%s]}' % (load_str, len(procs), ",".join(procs)))
            return

        if path == "/api/files":
            rel_dir = params.get("dir", [""])[0]
            target_dir = safe_path(rel_dir)
            
            items = []
            if os.path.exists(target_dir) and os.path.isdir(target_dir):
                try:
                    for entry in sorted(os.listdir(target_dir)):
                        if entry.startswith(".") or entry == "aquota.user":
                            continue
                        full_p = os.path.join(target_dir, entry)
                        is_dir = os.path.isdir(full_p)
                        size_str = "--"
                        if not is_dir:
                            try:
                                sz = os.path.getsize(full_p)
                                if sz < 1024:
                                    size_str = "%d B" % sz
                                elif sz < 1024*1024:
                                    size_str = "%.1f KB" % (sz / 1024.0)
                                elif sz < 1024*1024*1024:
                                    size_str = "%.1f MB" % (sz / (1024.0*1024.0))
                                else:
                                    size_str = "%.2f GB" % (sz / (1024.0*1024.0*1024.0))
                            except:
                                size_str = "--"
                        
                        mtime_str = "Recente"
                        try:
                            mt = os.path.getmtime(full_p)
                            mtime_str = time.strftime("%d %b %H:%M", time.localtime(mt))
                        except:
                            pass

                        safe_name = entry.replace('"', '\\"')
                        item_type = "dir" if is_dir else "file"
                        items.append('{"name":"%s","type":"%s","size":"%s","mtime":"%s"}' % (safe_name, item_type, size_str, mtime_str))
                except Exception as e:
                    pass

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            clean_rel = rel_dir.replace("\\", "/").strip("/")
            self.wfile.write('{"dir":"%s","items":[%s]}' % (clean_rel.replace('"', '\\"'), ",".join(items)))
            return

        if path == "/api/download":
            rel_file = params.get("file", [""])[0]
            target_file = safe_path(rel_file)
            if os.path.exists(target_file) and os.path.isfile(target_file):
                filename = os.path.basename(target_file)
                filesize = os.path.getsize(target_file)
                self.send_response(200)
                self.send_header("Content-Type", "application/octet-stream")
                self.send_header("Content-Disposition", 'attachment; filename="%s"' % filename)
                self.send_header("Content-Length", str(filesize))
                self._send_cors_headers()
                self.end_headers()
                with open(target_file, "rb") as f:
                    shutil.copyfileobj(f, self.wfile)
                return
            else:
                self.send_response(404)
                self.end_headers()
                return

        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        parsed = urlparse.urlparse(self.path)
        path = parsed.path
        
        # Gestione upload file multipart/form-data
        content_type = self.headers.getheader('content-type', '')
        if path == "/api/upload":
            try:
                form = cgi.FieldStorage(
                    fp=self.rfile,
                    headers=self.headers,
                    environ={'REQUEST_METHOD': 'POST', 'CONTENT_TYPE': content_type}
                )
                target_dir_name = form.getvalue("dir", "")
                target_dir = safe_path(target_dir_name)
                if not os.path.exists(target_dir):
                    os.makedirs(target_dir, 0777)
                
                file_item = form['file']
                if file_item.filename:
                    fn = os.path.basename(file_item.filename)
                    out_path = os.path.join(target_dir, fn)
                    with open(out_path, 'wb') as fout:
                        while True:
                            chunk = file_item.file.read(65536)
                            if not chunk:
                                break
                            fout.write(chunk)
                    os.system("chmod 666 '%s' 2>/dev/null" % out_path)
                    os.system("chown admin:root '%s' 2>/dev/null" % out_path)
                    
                    self.send_response(200)
                    self.send_header("Content-Type", "application/json")
                    self._send_cors_headers()
                    self.end_headers()
                    self.wfile.write('{"success":true,"filename":"%s"}' % fn.replace('"', '\\"'))
                    return
            except Exception as e:
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write('{"success":false,"error":"%s"}' % str(e))
                return

        # Body parsing normale per form-urlencoded
        length = int(self.headers.getheader('content-length', 0))
        body = self.rfile.read(length) if length > 0 else ""
        params = urlparse.parse_qs(body)

        if path == "/api/gdrive/start" or path == "/api/gdrive/sync":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            target_acc = params.get("email", [""])[0].strip()
            clean_target = re.sub(r'[^a-zA-Z0-9]', '', target_acc).lower()
            proc_states = get_rclone_states()
            resumed = False
            already_running = False
            for rem, info in proc_states.items():
                clean_rem = re.sub(r'[^a-zA-Z0-9]', '', rem).lower()
                if not clean_target or (clean_target in clean_rem or clean_rem in clean_target):
                    if info.get("state") == "paused":
                        os.system("kill -CONT %s 2>/dev/null" % info["pid"])
                        resumed = True
                    elif info.get("state") == "running":
                        already_running = True
            if resumed:
                self.wfile.write('{"success":true,"message":"Sincronizzazione ripresa!"}')
                return
            if already_running:
                self.wfile.write('{"success":true,"message":"Sincronizzazione già in corso."}')
                return
            cmd = "/usr/local/zy-pkgs/bin/sincronizza_gdrive.sh '%s' >/dev/null 2>&1 &" % target_acc.replace("'", "")
            subprocess.Popen(cmd, shell=True, close_fds=True)
            self.wfile.write('{"success":true,"message":"Sincronizzazione Google Drive avviata in background!"}')
            return

        if path == "/api/gdrive/pause":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            target_acc = params.get("email", [""])[0].strip()
            clean_target = re.sub(r'[^a-zA-Z0-9]', '', target_acc).lower()
            proc_states = get_rclone_states()
            paused_any = False
            for rem, info in proc_states.items():
                clean_rem = re.sub(r'[^a-zA-Z0-9]', '', rem).lower()
                if not clean_target or (clean_target in clean_rem or clean_rem in clean_target):
                    os.system("kill -STOP %s 2>/dev/null" % info["pid"])
                    paused_any = True
            if paused_any:
                self.wfile.write('{"success":true,"message":"Sincronizzazione messa in pausa."}')
            else:
                self.wfile.write('{"success":false,"message":"Nessun download attivo da mettere in pausa."}')
            return

        if path == "/api/gdrive/stop":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            target_acc = params.get("email", [""])[0].strip()
            clean_target = re.sub(r'[^a-zA-Z0-9]', '', target_acc).lower()
            proc_states = get_rclone_states()
            stopped_any = False
            for rem, info in proc_states.items():
                clean_rem = re.sub(r'[^a-zA-Z0-9]', '', rem).lower()
                if not clean_target or (clean_target in clean_rem or clean_rem in clean_target):
                    os.system("kill -9 %s 2>/dev/null" % info["pid"])
                    stopped_any = True
            if not target_acc:
                os.system("killall rclone 2>/dev/null")
            self.wfile.write('{"success":true,"message":"Sincronizzazione arrestata."}')
            return

        if path == "/api/gdrive/schedule":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            enabled_val = False
            mode = "daily"
            interval = "1h"
            sched_time = "02:00"
            if body:
                try:
                    import json
                    jd = json.loads(body)
                    enabled_val = bool(jd.get("enabled", False))
                    mode = str(jd.get("mode", "daily"))
                    interval = str(jd.get("interval", "1h"))
                    sched_time = str(jd.get("time", "02:00"))
                except:
                    enabled_raw = params.get("enabled", ["0"])[0].strip()
                    enabled_val = (enabled_raw in ["1", "true", "True"])
                    mode = params.get("mode", ["daily"])[0].strip()
                    interval = params.get("interval", ["1h"])[0].strip()
                    sched_time = params.get("time", ["02:00"])[0].strip()
            update_cron_schedule(enabled_val, mode, interval, sched_time)
            self.wfile.write('{"success":true,"message":"Schedulazione salvata con successo!"}')
            return

        if path == "/api/power/reboot":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            self.wfile.write('{"success":true,"message":"Riavvio NAS in corso (attendi circa 1m 45s)..."}')
            os.system("(sleep 2 && reboot) &")
            return

        if path == "/api/power/shutdown":
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self._send_cors_headers()
            self.end_headers()
            self.wfile.write('{"success":true,"message":"Spegnimento sicuro NAS in corso..."}')
            os.system("(sleep 2 && poweroff) &")
            return

        if path == "/api/mkdir":
            folder = params.get("folder", [""])[0].strip()
            parent = params.get("parent", [""])[0].strip()
            if not folder:
                self.send_response(400)
                self.end_headers()
                return

            target = os.path.join(safe_path(parent), folder) if parent else safe_path(folder)
            try:
                if not os.path.exists(target):
                    os.makedirs(target, 0777)
                    os.system("chmod 777 '%s' 2>/dev/null" % target)
                    os.system("chown admin:root '%s' 2>/dev/null" % target)
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write('{"success":true,"created":"%s"}' % folder.replace('"', '\\"'))
            except Exception as e:
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write('{"success":false,"error":"%s"}' % str(e))
            return

        if path == "/api/delete":
            item = params.get("item", [""])[0].strip()
            parent = params.get("parent", [""])[0].strip()
            if not item:
                self.send_response(400)
                self.end_headers()
                return

            target = os.path.join(safe_path(parent), item) if parent else safe_path(item)
            try:
                if os.path.exists(target):
                    if os.path.isdir(target):
                        shutil.rmtree(target)
                    else:
                        os.remove(target)
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write('{"success":true,"deleted":"%s"}' % item.replace('"', '\\"'))
            except Exception as e:
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write('{"success":false,"error":"%s"}' % str(e))
            return

        if path == "/api/rename":
            old_name = params.get("old", [""])[0].strip()
            new_name = params.get("new", [""])[0].strip()
            parent = params.get("parent", [""])[0].strip()
            if not old_name or not new_name:
                self.send_response(400)
                self.end_headers()
                return

            src = os.path.join(safe_path(parent), old_name) if parent else safe_path(old_name)
            dst = os.path.join(safe_path(parent), new_name) if parent else safe_path(new_name)
            try:
                if os.path.exists(src):
                    os.rename(src, dst)
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write('{"success":true,"renamed":"%s"}' % new_name.replace('"', '\\"'))
            except Exception as e:
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self._send_cors_headers()
                self.end_headers()
                self.wfile.write('{"success":false,"error":"%s"}' % str(e))
            return

        self.send_response(404)
        self.end_headers()

def run():
    HTTPServer.allow_reuse_address = True
    server_address = ('', PORT)
    httpd = HTTPServer(server_address, NasApiHandler)
    print("Nas Backend API v2.0.0 avviato con successo su porta %d" % PORT)
    httpd.serve_forever()

if __name__ == '__main__':
    run()
