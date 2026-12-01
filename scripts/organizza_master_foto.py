#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CALOS VAULT - MASTER PHOTO ORGANIZER (v3.0)
Organizza in modo pulito e sicuro l'archivio fotografico:
  01_Album_ed_Eventi/        --> Eventi nominali intatti
  02_Cronologia_Anno_Mese/   --> Tutti gli anni (2004..2025) suddivisi per mese
"""

import os
import re
import sys
import shutil
import datetime
from PIL import Image
from PIL.ExifTags import TAGS

MONTH_NAMES_IT = {
    1: "01 - Gennaio",
    2: "02 - Febbraio",
    3: "03 - Marzo",
    4: "04 - Aprile",
    5: "05 - Maggio",
    6: "06 - Giugno",
    7: "07 - Luglio",
    8: "08 - Agosto",
    9: "09 - Settembre",
    10: "10 - Ottobre",
    11: "11 - Novembre",
    12: "12 - Dicembre"
}

EVENT_FOLDERS = [
    "Domenica a Agrigento",
    "Giovedì sera a Villaggio Mosè",
    "Sabato a Enna",
    "Venerdì a Cefalù e Enna",
    "Venerdì pomeriggio a Catania e Enna"
]

VALID_EXTENSIONS = (
    '.jpg', '.jpeg', '.png', '.heic', '.webp', '.gif', '.dng', '.raw',
    '.mp4', '.mov', '.avi', '.mkv', '.m4v', '.3gp', '.mpeg', '.mpg', '.wmv'
)

def extract_exif_date(filepath):
    """Estrae la data reale dallo scatto tramite metadati EXIF."""
    try:
        ext = os.path.splitext(filepath)[1].lower()
        if ext in ('.jpg', '.jpeg', '.heic'):
            with Image.open(filepath) as img:
                exif = img._getexif()
                if exif:
                    for tag_id, val in exif.items():
                        tag_name = TAGS.get(tag_id, str(tag_id))
                        if tag_name in ("DateTimeOriginal", "DateTimeDigitized", "DateTime"):
                            if isinstance(val, str) and len(val) >= 10:
                                parts = val.strip().split(" ")[0].split(":")
                                if len(parts) == 3:
                                    y, m, d = int(parts[0]), int(parts[1]), int(parts[2])
                                    if 1990 <= y <= 2035 and 1 <= m <= 12 and 1 <= d <= 31:
                                        return datetime.date(y, m, d), "EXIF Fotocamera"
    except Exception:
        pass
    return None, None

def extract_filename_date(filename):
    """Estrae la data dal nome del file."""
    # Pattern: 20200510_121438 o IMG_20200510_...
    m = re.search(r'(20\d{2})(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])', filename)
    if m:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return datetime.date(y, mo, d), "Pattern Nome File"
    
    # Pattern: 2020-05-10
    m2 = re.search(r'(20\d{2})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])', filename)
    if m2:
        y, mo, d = int(m2.group(1)), int(m2.group(2)), int(m2.group(3))
        return datetime.date(y, mo, d), "Pattern Nome File"

    return None, None

def get_best_date(filepath, parent_year=None):
    """Algoritmo a cascata per garantire l'anno e il mese esatto."""
    # 1. Prova EXIF
    dt, method = extract_exif_date(filepath)
    if dt:
        return dt, method
        
    # 2. Prova Nome File
    dt, method = extract_filename_date(os.path.basename(filepath))
    if dt:
        return dt, method
        
    # 3. Fallback Data File System (mtime)
    try:
        mtime = os.path.getmtime(filepath)
        dt = datetime.date.fromtimestamp(mtime)
        if parent_year and dt.year != parent_year:
            # Se l'mtime è dell'estrazione di ieri ma sappiamo che la cartella era 2020
            dt = datetime.date(parent_year, dt.month, 1)
            return dt, f"Cartella Anno ({parent_year}) + Mese mtime"
        return dt, "Data File System"
    except Exception:
        y = parent_year or 2020
        return datetime.date(y, 1, 1), "Fallback Predefinito"

def get_unique_target(target_dir, filename):
    """Evita sovrascritture se esistono file con lo stesso nome."""
    base, ext = os.path.splitext(filename)
    candidate = os.path.join(target_dir, filename)
    counter = 1
    while os.path.exists(candidate):
        candidate = os.path.join(target_dir, f"{base}_{counter}{ext}")
        counter += 1
    return candidate

def main():
    root_dir = os.path.abspath(os.path.dirname(__file__))
    if len(sys.argv) > 1:
        root_dir = os.path.abspath(sys.argv[1])
        
    log_file = os.path.join(root_dir, "ottimizzazione_foto.log")
    
    with open(log_file, "w", encoding="utf-8") as log:
        def log_msg(msg):
            print(msg)
            log.write(msg + "\n")
            log.flush()

        log_msg("==============================================================================")
        log_msg("   CALOS VAULT - MASTER PHOTO ORGANIZER v3.0")
        log_msg(f"   Posizione Lavoro: {root_dir}")
        log_msg(f"   Inizio Operazione: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        log_msg("==============================================================================\n")
        
        events_dest_root = os.path.join(root_dir, "01_Album_ed_Eventi")
        crono_dest_root = os.path.join(root_dir, "02_Cronologia_Anno_Mese")
        
        os.makedirs(events_dest_root, exist_ok=True)
        os.makedirs(crono_dest_root, exist_ok=True)
        
        # ---------------------------------------------------------
        # FASE 1: Spostamento Album ed Eventi
        # ---------------------------------------------------------
        log_msg("--- FASE 1: Preservazione e Spostamento Album ed Eventi ---")
        moved_events = 0
        for evt in EVENT_FOLDERS:
            evt_src = os.path.join(root_dir, evt)
            evt_dst = os.path.join(events_dest_root, evt)
            if os.path.exists(evt_src):
                # Se la destinazione esiste già, unisci i file
                if not os.path.exists(evt_dst):
                    shutil.move(evt_src, evt_dst)
                else:
                    for f in os.listdir(evt_src):
                        s_file = os.path.join(evt_src, f)
                        d_file = get_unique_target(evt_dst, f)
                        shutil.move(s_file, d_file)
                    try: os.rmdir(evt_src)
                    except Exception: pass
                log_msg(f"  [OK] Spostato Album Evento: '{evt}' -> 01_Album_ed_Eventi/{evt}")
                moved_events += 1
                
        log_msg(f"Completata Fase 1: {moved_events} album eventi posizionati.\n")
        
        # ---------------------------------------------------------
        # FASE 2: Riorganizzazione Cronologica per Anno e Mese
        # ---------------------------------------------------------
        log_msg("--- FASE 2: Riorganizzazione Cronologica Anno / Mese ---")
        
        year_folders = []
        for d in os.listdir(root_dir):
            full_p = os.path.join(root_dir, d)
            if os.path.isdir(full_p):
                m = re.match(r'^Foto da (20\d{2})$', d)
                if m:
                    year_folders.append((int(m.group(1)), full_p))
                    
        year_folders.sort(key=lambda x: x[0])
        log_msg(f"Trovate {len(year_folders)} cartelle di anni da organizzare.")
        
        total_files = 0
        stats_by_year_month = {}
        
        for yr, ypath in year_folders:
            log_msg(f"\n>> Inizio elaborazione Anno {yr} ({os.path.basename(ypath)})...")
            files = [f for f in os.listdir(ypath) if os.path.isfile(os.path.join(ypath, f))]
            files_count_in_year = len(files)
            log_msg(f"   File presenti da smistare: {files_count_in_year}")
            
            year_str = str(yr)
            if year_str not in stats_by_year_month:
                stats_by_year_month[year_str] = {}
                
            processed_in_year = 0
            for f in files:
                s_file = os.path.join(ypath, f)
                ext = os.path.splitext(f)[1].lower()
                if ext not in VALID_EXTENSIONS:
                    continue
                    
                dt, method = get_best_date(s_file, parent_year=yr)
                
                # Se la data rilevata ha un anno sensato (tra 2000 e 2030), usa l'anno reale
                actual_year = str(dt.year) if 2000 <= dt.year <= 2030 else year_str
                month_folder_name = MONTH_NAMES_IT.get(dt.month, f"{dt.month:02d} - Mese_{dt.month}")
                
                target_month_dir = os.path.join(crono_dest_root, actual_year, month_folder_name)
                os.makedirs(target_month_dir, exist_ok=True)
                
                d_file = get_unique_target(target_month_dir, f)
                shutil.move(s_file, d_file)
                
                if actual_year not in stats_by_year_month:
                    stats_by_year_month[actual_year] = {}
                stats_by_year_month[actual_year][month_folder_name] = stats_by_year_month[actual_year].get(month_folder_name, 0) + 1
                total_files += 1
                processed_in_year += 1
                
                if processed_in_year % 1000 == 0 or processed_in_year == files_count_in_year:
                    print(f"   [Avanzamento {yr}]: {processed_in_year}/{files_count_in_year} file smistati...")
                    
            # Se la cartella originale è vuota, eliminala
            try:
                remaining = os.listdir(ypath)
                if not remaining:
                    os.rmdir(ypath)
                    log_msg(f"   [OK] Cartella originale '{os.path.basename(ypath)}' rimossa (tutti i file smistati con successo).")
                else:
                    log_msg(f"   [INFO] Rimasti {len(remaining)} elementi non multimediali in {os.path.basename(ypath)}.")
            except Exception as e:
                log_msg(f"   [ATTENZIONE] Impossibile rimuovere {ypath}: {e}")
                
        # ---------------------------------------------------------
        # RIEPILOGO FINALE
        # ---------------------------------------------------------
        log_msg("\n==============================================================================")
        log_msg("   RIEPILOGO FINALE RIORGANIZZAZIONE FOTO")
        log_msg("==============================================================================")
        log_msg(f"Totale File Multimediali Riorganizzati: {total_files}")
        log_msg(f"Album Eventi Posizionati: {moved_events}\n")
        log_msg("Ripartizione Dettagliata per Anno e Mese:")
        for y in sorted(stats_by_year_month.keys()):
            months = stats_by_year_month[y]
            tot_y = sum(months.values())
            log_msg(f"  📁 Anno {y} ({tot_y} foto/video):")
            for m in sorted(months.keys()):
                log_msg(f"     └── {m}: {months[m]} file")
                
        log_msg(f"\nFine Operazione: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        log_msg("==============================================================================")

if __name__ == "__main__":
    main()
