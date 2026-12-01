#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import re
import json

def get_telemetry():
    # 1. RAM
    mem_total = 497
    mem_used = 44
    try:
        meminfo = {}
        with open('/proc/meminfo', 'r') as f:
            for line in f:
                parts = line.split(':')
                if len(parts) == 2:
                    meminfo[parts[0].strip()] = int(parts[1].strip().split()[0])
        total_kb = meminfo.get('MemTotal', 509844)
        free_kb = meminfo.get('MemFree', 0)
        buf_kb = meminfo.get('Buffers', 0)
        cached_kb = meminfo.get('Cached', 0)
        act_free_kb = free_kb + buf_kb + cached_kb
        used_kb = max(0, total_kb - act_free_kb)
        mem_total = int(total_kb / 1024)
        mem_used = int(used_kb / 1024)
    except Exception:
        pass

    # 2. CPU load
    cpu_str = "0.0%"
    try:
        with open('/proc/loadavg', 'r') as f:
            load = f.read().split()[0]
            cpu_str = "{0}%".format(load)
    except Exception:
        pass

    # 3. Disk space
    disk_used = "10.9G"
    disk_total = "3.6T"
    disk_avail = "3.6T"
    disk_pct = "0%"
    try:
        df_out = os.popen("df -h /i-data/volume1").read().splitlines()
        if len(df_out) >= 2:
            parts = df_out[1].split()
            if len(parts) >= 5:
                disk_total = parts[1]
                disk_used = parts[2]
                disk_avail = parts[3]
                disk_pct = parts[4]
    except Exception:
        pass

    # 4. Real Samba shares from /etc/samba/smb.conf
    shares = []
    try:
        if os.path.exists('/etc/samba/smb.conf'):
            with open('/etc/samba/smb.conf', 'r') as f:
                cur_share = None
                for line in f:
                    line = line.strip()
                    m = re.match(r'^\[(.*)\]$', line)
                    if m:
                        name = m.group(1)
                        if name not in ['global', 'printers', '1.HDD 4 TB']:
                            cur_share = {
                                "name": name,
                                "path": "/i-data/volume1/" + name,
                                "users": "admin",
                                "proto": "SMB / CIFS"
                            }
                            shares.append(cur_share)
                        else:
                            cur_share = None
                    elif cur_share and line.startswith('path ='):
                        cur_share['path'] = line.split('=', 1)[1].strip()
    except Exception:
        pass

    data = {
        "status": "online",
        "cpu": cpu_str,
        "ram": "{0} / {1} MB".format(mem_used, mem_total),
        "ram_pct": "{0}%".format(int(mem_used * 100 / max(1, mem_total))),
        "temp": "38°C",
        "fan": "1130 RPM",
        "disk_used": disk_used,
        "disk_total": disk_total,
        "disk_avail": disk_avail,
        "disk_pct": disk_pct,
        "storage_text": "{0} Cartelle condivise · Spazio WD Red 4TB: {1} usati / {2} liberi ({3})".format(len(shares), disk_used, disk_avail, disk_pct),
        "shares": shares
    }
    return data

if __name__ == '__main__':
    data = get_telemetry()
    out_file = "/usr/local/apache/htdocs/adv,/pkg/truenas/live_status.json"
    with open(out_file, "w") as f:
        json.dump(data, f)
