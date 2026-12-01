# -*- coding: utf-8 -*-
import os

gdrive_html = """<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
    <meta http-equiv="Pragma" content="no-cache">
    <meta http-equiv="Expires" content="0">
    <title>Google Drive Cloud Vault · Calos Vault (Zyxel NSA325 v2)</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-body: #080c14;
            --bg-card: #101622;
            --bg-card-hover: #151d2d;
            --border-ui: #1c2738;
            --border-light: #2c3a50;
            
            --accent-green: #10b981;
            --accent-green-glow: rgba(16, 185, 129, 0.35);
            --accent-cyan: #00bcd4;
            --accent-blue: #3b82f6;
            --accent-orange: #f59e0b;
            --accent-red: #ef4444;
            
            --text-main: #f8fafc;
            --text-secondary: #94a3b8;
            --text-muted: #64748b;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            user-select: none;
        }

        body, html {
            height: 100%;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background-color: var(--bg-body);
            color: var(--text-main);
            overflow-x: hidden;
            overflow-y: auto;
            -webkit-font-smoothing: antialiased;
        }

        /* TOPBAR HEADER */
        header#gdrive-topbar {
            height: 64px;
            background: rgba(16, 22, 34, 0.9);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-bottom: 1px solid var(--border-ui);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 32px;
            position: sticky;
            top: 0;
            z-index: 1000;
        }

        .brand-group {
            display: flex;
            align-items: center;
            gap: 14px;
        }

        .brand-logo {
            width: 38px;
            height: 38px;
            border-radius: 10px;
            background: linear-gradient(135deg, #10b981, #047857);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            box-shadow: 0 0 16px var(--accent-green-glow);
        }

        .brand-title {
            font-size: 16px;
            font-weight: 800;
            letter-spacing: -0.3px;
            color: #fff;
        }

        .brand-subtitle {
            font-size: 11px;
            color: var(--text-secondary);
        }

        .topbar-actions {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .btn-nav {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            padding: 7px 14px;
            border-radius: 8px;
            font-size: 12px;
            font-weight: 700;
            cursor: pointer;
            text-decoration: none;
            transition: all 0.2s ease;
        }

        .btn-nav.truenas {
            background: rgba(0, 188, 212, 0.12);
            color: var(--accent-cyan);
            border: 1px solid rgba(0, 188, 212, 0.3);
        }
        .btn-nav.truenas:hover {
            background: rgba(0, 188, 212, 0.22);
            box-shadow: 0 0 12px rgba(0, 188, 212, 0.3);
        }

        .btn-nav.zyxel {
            background: rgba(59, 130, 246, 0.12);
            color: #60a5fa;
            border: 1px solid rgba(59, 130, 246, 0.3);
        }
        .btn-nav.zyxel:hover {
            background: rgba(59, 130, 246, 0.22);
            box-shadow: 0 0 12px rgba(59, 130, 246, 0.3);
        }

        .btn-nav.portal {
            background: rgba(148, 163, 184, 0.1);
            color: var(--text-secondary);
            border: 1px solid var(--border-ui);
        }
        .btn-nav.portal:hover {
            background: rgba(148, 163, 184, 0.2);
            color: #fff;
        }

        /* MAIN CONTAINER */
        main.gdrive-container {
            max-width: 1240px;
            margin: 32px auto;
            padding: 0 24px;
            display: flex;
            flex-direction: column;
            gap: 28px;
        }

        /* STATS BANNER */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 18px;
        }

        @media (max-width: 900px) {
            .stats-grid { grid-template-columns: 1fr 1fr; }
        }

        .stat-card {
            background: var(--bg-card);
            border: 1px solid var(--border-ui);
            border-radius: 12px;
            padding: 20px 22px;
            display: flex;
            flex-direction: column;
            gap: 6px;
            transition: all 0.2s ease;
        }
        .stat-card:hover {
            border-color: var(--border-light);
            background: var(--bg-card-hover);
        }

        .stat-label {
            font-size: 11px;
            font-weight: 700;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 0.6px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .stat-val {
            font-size: 24px;
            font-weight: 800;
            color: #fff;
            letter-spacing: -0.5px;
            font-family: 'JetBrains Mono', monospace;
        }

        .stat-sub {
            font-size: 11px;
            color: var(--text-muted);
        }

        /* ACCOUNTS SECTION */
        .section-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 16px;
        }

        .section-title {
            font-size: 18px;
            font-weight: 700;
            color: #fff;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .btn-action-primary {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 9px 18px;
            background: linear-gradient(135deg, #10b981, #059669);
            color: #fff;
            border: none;
            border-radius: 8px;
            font-weight: 700;
            font-size: 13px;
            cursor: pointer;
            box-shadow: 0 4px 14px rgba(16, 185, 129, 0.35);
            transition: all 0.2s ease;
        }
        .btn-action-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(16, 185, 129, 0.5);
        }

        /* ACCOUNT ROWS (CARD A SINISTRA + CONSOLE LIVE A DESTRA) */
        .accounts-stack {
            display: flex;
            flex-direction: column;
            gap: 24px;
        }

        .account-row {
            display: grid;
            grid-template-columns: 440px 1fr;
            gap: 20px;
            align-items: stretch;
        }

        @media (max-width: 1100px) {
            .account-row {
                grid-template-columns: 1fr;
            }
        }

        .account-console {
            background: var(--bg-card);
            border: 1px solid var(--border-ui);
            border-radius: 14px;
            overflow: hidden;
            display: flex;
            flex-direction: column;
            transition: all 0.25s ease;
        }
        .account-console:hover {
            border-color: rgba(0, 188, 212, 0.4);
        }
        .acc-console-header {
            padding: 14px 18px;
            background: rgba(17, 24, 39, 0.7);
            border-bottom: 1px solid var(--border-ui);
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        .acc-console-body {
            flex: 1;
            min-height: 200px;
            max-height: 240px;
            overflow-y: auto;
            background: #05080e;
            font-family: 'JetBrains Mono', monospace;
            font-size: 11px;
            line-height: 1.45;
            color: #34d399;
            padding: 14px 18px;
            white-space: pre-wrap;
            word-break: break-all;
        }

        .account-card {
            background: var(--bg-card);
            border: 1px solid var(--border-ui);
            border-radius: 14px;
            padding: 24px;
            display: flex;
            flex-direction: column;
            gap: 18px;
            position: relative;
            overflow: hidden;
            transition: all 0.25s ease;
        }
        .account-card:hover {
            border-color: var(--accent-green);
            transform: translateY(-3px);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
        }

        .acc-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .acc-identity {
            display: flex;
            align-items: center;
            gap: 12px;
        }

        .acc-avatar {
            width: 44px;
            height: 44px;
            border-radius: 10px;
            background: rgba(16, 185, 129, 0.15);
            border: 1px solid rgba(16, 185, 129, 0.3);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            color: var(--accent-green);
        }

        .acc-email {
            font-weight: 700;
            font-size: 14px;
            color: #fff;
            word-break: break-all;
        }

        .acc-path {
            font-size: 11px;
            color: var(--text-secondary);
            font-family: 'JetBrains Mono', monospace;
            margin-top: 2px;
        }

        .badge-status {
            font-size: 11px;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 20px;
            letter-spacing: 0.3px;
            white-space: nowrap;
            display: inline-flex;
            align-items: center;
            gap: 6px;
            flex-shrink: 0;
            line-height: 1;
        }
        .pulse-dot-green {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #10b981;
            box-shadow: 0 0 8px #10b981;
            animation: pulseGlow 1.6s infinite ease-in-out;
            display: inline-block;
            flex-shrink: 0;
        }
        @keyframes pulseGlow {
            0% { transform: scale(0.85); opacity: 0.6; }
            50% { transform: scale(1.3); opacity: 1; }
            100% { transform: scale(0.85); opacity: 0.6; }
        }

        .acc-meta {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            background: rgba(8, 12, 20, 0.6);
            padding: 12px 14px;
            border-radius: 8px;
            border: 1px solid rgba(255, 255, 255, 0.04);
        }

        .meta-field-label {
            font-size: 10px;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .meta-field-val {
            font-size: 12px;
            font-weight: 700;
            color: var(--text-main);
            margin-top: 2px;
        }

        .acc-btn-sync {
            width: 100%;
            padding: 10px;
            background: rgba(16, 185, 129, 0.15);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.3);
            border-radius: 8px;
            font-size: 12px;
            font-weight: 700;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            transition: all 0.2s ease;
        }
        .acc-btn-sync:hover {
            background: var(--accent-green);
            color: #022c22;
            box-shadow: 0 0 14px rgba(16, 185, 129, 0.4);
        }

        /* CONSOLE LOG */
        .console-card {
            background: #090e17;
            border: 1px solid var(--border-ui);
            border-radius: 12px;
            overflow: hidden;
        }

        .console-header {
            padding: 12px 20px;
            background: #101622;
            border-bottom: 1px solid var(--border-ui);
            display: flex;
            align-items: center;
            justify-content: space-between;
            font-size: 12px;
            font-weight: 700;
            color: var(--text-secondary);
        }

        .console-body {
            padding: 16px 20px;
            height: 220px;
            overflow-y: auto;
            font-family: 'JetBrains Mono', monospace;
            font-size: 11px;
            color: #34d399;
            line-height: 1.6;
            background: #06090f;
            white-space: pre-wrap;
            word-break: break-all;
        }

        /* MODAL AGGIUNGI ACCOUNT */
        #add-modal {
            display: none;
            position: fixed;
            inset: 0;
            z-index: 9999;
            background: rgba(6, 9, 14, 0.85);
            backdrop-filter: blur(14px);
            align-items: center;
            justify-content: center;
        }

        .modal-box {
            width: 600px;
            max-width: 92vw;
            background: #111722;
            border: 1px solid var(--border-ui);
            border-radius: 14px;
            box-shadow: 0 25px 60px rgba(0,0,0,0.85);
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }

        .modal-header {
            padding: 18px 24px;
            background: #161e2b;
            border-bottom: 1px solid var(--border-ui);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .modal-body {
            padding: 24px;
            display: flex;
            flex-direction: column;
            gap: 18px;
        }
    </style>
</head>
<body>

    <!-- TOPBAR -->
    <header id="gdrive-topbar">
        <div class="brand-group">
            <div class="brand-logo">☁️</div>
            <div>
                <div class="brand-title">Google Drive Cloud Vault</div>
                <div class="brand-subtitle">Calos Vault · Storage & Backup Multi-Account (Zyxel NSA325 v2)</div>
            </div>
        </div>

        <div class="topbar-actions">
            <a href="/pkg/truenas/" class="btn-nav truenas" title="Passa a TrueNAS SCALE">
                <span>🌐</span>
                <span>TrueNAS Core</span>
            </a>
            <a href="/r51009,/adv,/loginwrap.html" target="_blank" class="btn-nav zyxel" title="Apri Zyxel Classico">
                <span>🏛️</span>
                <span>Zyxel Classico</span>
            </a>
            <a href="/pkg/portal/" class="btn-nav portal" title="Torna al Selettore">
                <span>🚪</span>
                <span>Selettore Ambienti</span>
            </a>
            <button class="btn-nav truenas" onclick="location.reload()" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border-color: rgba(16, 185, 129, 0.3);">
                <span>🔄</span>
                <span>Aggiorna</span>
            </button>
        </div>
    </header>

    <!-- CONTENUTO PRINCIPALE -->
    <main class="gdrive-container">

        <!-- 4 CARDS METRICHE RAPIDE -->
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">
                    <span>Stato Motore Rclone</span>
                    <span style="color: var(--accent-green);">● ATTIVO</span>
                </div>
                <div class="stat-val" style="color: var(--accent-green);">PRONTO</div>
                <div class="stat-sub">Sincronizzazione incrementale ARM</div>
            </div>

            <div class="stat-card">
                <div class="stat-label">
                    <span>Spazio Libero HDD</span>
                    <span style="color: var(--accent-cyan);">WD Red 4TB</span>
                </div>
                <div class="stat-val" style="color: var(--accent-cyan);">3.6 TB</div>
                <div class="stat-sub">15.7 GB usati su 3.6 TB (0.4%)</div>
            </div>

            <div class="stat-card">
                <div class="stat-label">
                    <span>Percorso Windows</span>
                    <span style="color: #60a5fa;">Samba SMB</span>
                </div>
                <div class="stat-val" style="font-size: 15px; color: #93c5fd; padding-top: 8px;">\\\\192.168.1.100\\Google-Drive</div>
                <div class="stat-sub">Accesso diretto da Esplora File</div>
            </div>

            <div class="stat-card" id="sched-card">
                <div class="stat-label">
                    <span style="font-size: 11px; font-weight: 700; color: #94a3b8; letter-spacing: 0.5px;">PIANIFICAZIONE BACKUP</span>
                    <span id="sched-status-badge" style="font-weight: 700; font-size: 11px;">○ DISABILITATO</span>
                </div>
                <div style="display: flex; flex-direction: column; gap: 8px; margin-top: 4px;">
                    <select id="sched-mode-select" onchange="onSchedModeChange()" style="width: 100%; background: #080c14; border: 1px solid var(--border-ui); color: #38bdf8; font-family: 'Inter', sans-serif; font-size: 13px; font-weight: 600; padding: 6px 10px; border-radius: 6px; outline: none; cursor: pointer;">
                        <option value="daily">🕒 Orario Fisso (Notturno)</option>
                        <option value="30m">⏱️ Periodico: Ogni 30 Minuti</option>
                        <option value="1h">⏱️ Periodico: Ogni 1 Ora</option>
                        <option value="2h">⏱️ Periodico: Ogni 2 Ore</option>
                        <option value="4h">⏱️ Periodico: Ogni 4 Ore</option>
                        <option value="6h">⏱️ Periodico: Ogni 6 Ore</option>
                    </select>
                    <div style="display: flex; align-items: center; justify-content: space-between; gap: 8px;">
                        <input type="time" id="sched-time-input" value="02:00" style="background: #080c14; border: 1px solid var(--border-ui); color: #fff; font-family: 'JetBrains Mono', monospace; font-size: 14px; font-weight: 700; padding: 5px 8px; border-radius: 6px; outline: none; width: 95px; min-width: 95px; text-align: center;">
                        <div style="display: flex; gap: 6px; margin-left: auto;">
                            <button id="sched-toggle-btn" onclick="toggleSchedule()" style="padding: 6px 12px; border-radius: 6px; font-size: 11px; font-weight: 700; cursor: pointer; border: none; background: rgba(16, 185, 129, 0.2); color: #34d399;">ABILITA</button>
                            <button onclick="saveScheduleSettings()" style="padding: 6px 12px; border-radius: 6px; font-size: 11px; font-weight: 700; cursor: pointer; border: 1px solid rgba(0, 188, 212, 0.35); background: rgba(0, 188, 212, 0.15); color: var(--accent-cyan);">SALVA</button>
                        </div>
                    </div>
                </div>
                <div class="stat-sub" id="sched-subtext">Download disattivato all'avvio del NAS</div>
            </div>
        </div>

        <!-- SEZIONE ACCOUNT GOOGLE -->
        <div>
            <div class="section-header">
                <div class="section-title">
                    <span>☁️ Account Google Drive Collegati</span>
                </div>
                <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
                    <a href="/pkg/gdrive/tools/COLLEGA_GOOGLE_DRIVE.bat" download="COLLEGA_GOOGLE_DRIVE.bat" class="btn-nav" style="background: rgba(37, 99, 235, 0.15); color: #60a5fa; border: 1px solid rgba(37, 99, 235, 0.35);">
                        <span>📥</span>
                        <span>Scarica .BAT</span>
                    </a>
                    <a href="/pkg/gdrive/tools/Strumento_Collega_Google_Drive.zip" download="Strumento_Collega_Google_Drive.zip" class="btn-nav" style="background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.35);">
                        <span>📦</span>
                        <span>Scarica Kit PC (.ZIP)</span>
                    </a>
                    <button class="btn-action-primary" onclick="openAddModal()">
                        <span>➕ Istruzioni & Collega Account</span>
                    </button>
                </div>
            </div>

            <div class="accounts-stack" id="accounts-container">
                <!-- SCHEDA ACCOUNT SEGNAPOSTO DIMOSTRATIVO -->
                <div class="account-card">
                    <div class="acc-top">
                        <div class="acc-identity">
                            <div class="acc-avatar">📁</div>
                            <div>
                                <div class="acc-email">In attesa del tuo primo Account Google</div>
                                <div class="acc-path">/i-data/volume1/Google-Drive/[tua-email]</div>
                            </div>
                        </div>
                        <span class="badge-status pending">Configurazione</span>
                    </div>

                    <div class="acc-meta">
                        <div>
                            <div class="meta-field-label">Ultima Sincronizzazione</div>
                            <div class="meta-field-val">-- : --</div>
                        </div>
                        <div>
                            <div class="meta-field-label">Spazio Scaricato Locale</div>
                            <div class="meta-field-val">0 MB</div>
                        </div>
                    </div>

                    <button class="acc-btn-sync" onclick="openAddModal()">
                        <span>🔑 Autorizza Account con Google OAuth</span>
                    </button>
                </div>
            </div>
        </div>

    </main>

    <!-- MODALE AGGIUNGI ACCOUNT -->
    <div id="add-modal" onclick="if(event.target===this) closeAddModal()">
        <div class="modal-box">
            <div class="modal-header">
                <div style="font-weight: 700; font-size: 16px; color: #fff;">🔑 Come Collegare un Account Google Drive</div>
                <button onclick="closeAddModal()" style="background:none; border:none; color:var(--text-muted); font-size:20px; cursor:pointer;">✕</button>
            </div>
            <div class="modal-body">
                <p style="font-size: 13px; color: var(--text-secondary); line-height: 1.5;">
                    Per motivi di sicurezza, Google non consente l'accesso diretto da dispositivi privi di monitor (come il NAS Kirkwood ARM) ma richiede l'autorizzazione ufficiale <strong>Google OAuth 2.0</strong> dal tuo browser PC.
                </p>

                <div style="background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.3); border-radius: 8px; padding: 16px; font-size: 13px; color: var(--text-main); line-height: 1.6;">
                    <div style="font-weight: 800; color: #34d399; margin-bottom: 8px;">⚡ Procedura Guidata in 1 Clic dal tuo PC:</div>
                    1. Sul Desktop del tuo PC trovi il file pronto: <strong style="color: #60a5fa; font-family: monospace;">COLLEGA_GOOGLE_DRIVE.bat</strong><br>
                    2. Fai <strong>doppio clic</strong> su di esso.<br>
                    3. Digita la tua email Google (es. <em>your-email@example.com</em>).<br>
                    4. Si aprirà in automatico la schermata Google nel tuo browser: clicca su <strong>"Consenti"</strong>.<br>
                    5. Il token verrà salvato all'istante nel NAS e l'account comparirà qui sotto in tempo reale!
                </div>

                <!-- DOWNLOAD STRUMENTI -->
                <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid var(--border-ui); border-radius: 8px; padding: 14px;">
                    <div style="font-size: 12px; font-weight: 700; color: #94a3b8; margin-bottom: 10px; display: flex; align-items: center; gap: 6px;">
                        <span>📥</span>
                        <span>SCARICA I FILE SUL TUO PC (PER UTILIZZO FUTURO O NUOVI PC):</span>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                        <a href="/pkg/gdrive/tools/COLLEGA_GOOGLE_DRIVE.bat" download="COLLEGA_GOOGLE_DRIVE.bat" class="btn-nav" style="justify-content: center; padding: 10px; background: rgba(37, 99, 235, 0.18); color: #93c5fd; border: 1px solid rgba(37, 99, 235, 0.4); text-align: center; border-radius: 6px;">
                            <span>📥 Scarica File .BAT</span>
                        </a>
                        <a href="/pkg/gdrive/tools/Strumento_Collega_Google_Drive.zip" download="Strumento_Collega_Google_Drive.zip" class="btn-nav" style="justify-content: center; padding: 10px; background: rgba(16, 185, 129, 0.18); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.4); text-align: center; border-radius: 6px;">
                            <span>📦 Scarica Kit Completo .ZIP</span>
                        </a>
                    </div>
                </div>

                <div style="display: flex; gap: 10px;">
                    <button class="btn-action-primary" onclick="closeAddModal()" style="flex: 1; justify-content: center; padding: 12px;">
                        <span>Chiudi Finestra</span>
                    </button>
                </div>
            </div>
        </div>
    </div>

    <script>
        const API_BASE = `http://${window.location.hostname || "localhost"}:8088`;

        function openAddModal() {
            document.getElementById('add-modal').style.display = 'flex';
        }
        function closeAddModal() {
            document.getElementById('add-modal').style.display = 'none';
        }

        let currentSchedule = { enabled: false, mode: "daily", interval: "1h", time: "02:00" };

        function onSchedModeChange() {
            const modeSelect = document.getElementById('sched-mode-select');
            const timeInput = document.getElementById('sched-time-input');
            if (modeSelect && timeInput) {
                if (modeSelect.value === 'daily') {
                    timeInput.style.display = 'block';
                } else {
                    timeInput.style.display = 'none';
                }
            }
        }

        async function fetchSchedule() {
            try {
                const res = await fetch(`${API_BASE}/api/gdrive/schedule`);
                currentSchedule = await res.json();
                updateScheduleUI();
            } catch (e) {}
        }

        function updateScheduleUI() {
            const badge = document.getElementById('sched-status-badge');
            const modeSelect = document.getElementById('sched-mode-select');
            const timeInput = document.getElementById('sched-time-input');
            const btn = document.getElementById('sched-toggle-btn');
            const sub = document.getElementById('sched-subtext');
            if (!badge || !modeSelect || !timeInput || !btn || !sub) return;

            if (currentSchedule.mode === 'interval') {
                modeSelect.value = currentSchedule.interval || '1h';
                timeInput.style.display = 'none';
            } else {
                modeSelect.value = 'daily';
                timeInput.style.display = 'block';
            }
            timeInput.value = currentSchedule.time || "02:00";

            if (currentSchedule.enabled) {
                badge.textContent = "● ABILITATO";
                badge.style.color = "var(--accent-green)";
                btn.textContent = "DISABILITA";
                btn.style.background = "rgba(239, 68, 68, 0.2)";
                btn.style.color = "#f87171";
                if (modeSelect.value === 'daily') {
                    sub.textContent = "Auto-sync attiva ogni giorno alle " + currentSchedule.time;
                } else {
                    const label = modeSelect.options[modeSelect.selectedIndex] ? modeSelect.options[modeSelect.selectedIndex].text : currentSchedule.interval;
                    sub.textContent = "Auto-sync attiva: " + label;
                }
            } else {
                badge.textContent = "○ DISABILITATO";
                badge.style.color = "var(--text-muted)";
                btn.textContent = "ABILITA";
                btn.style.background = "rgba(16, 185, 129, 0.2)";
                btn.style.color = "#34d399";
                sub.textContent = "Download disattivato all'avvio del NAS (Avvio manuale)";
            }
        }

        async function toggleSchedule() {
            const newEnabled = !currentSchedule.enabled;
            const modeVal = document.getElementById('sched-mode-select').value;
            const timeVal = document.getElementById('sched-time-input').value || "02:00";
            const isDaily = (modeVal === 'daily');
            const mode = isDaily ? 'daily' : 'interval';
            const interval = isDaily ? '1h' : modeVal;

            try {
                await fetch(`${API_BASE}/api/gdrive/schedule`, {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: `enabled=${newEnabled ? 1 : 0}&mode=${mode}&interval=${interval}&time=${encodeURIComponent(timeVal)}`
                });
                currentSchedule.enabled = newEnabled;
                currentSchedule.mode = mode;
                currentSchedule.interval = interval;
                currentSchedule.time = timeVal;
                updateScheduleUI();
            } catch (e) {
                alert("Errore salvataggio schedulazione: " + e.message);
            }
        }

        async function saveScheduleSettings() {
            const modeVal = document.getElementById('sched-mode-select').value;
            const timeVal = document.getElementById('sched-time-input').value || "02:00";
            const isDaily = (modeVal === 'daily');
            const mode = isDaily ? 'daily' : 'interval';
            const interval = isDaily ? '1h' : modeVal;

            try {
                await fetch(`${API_BASE}/api/gdrive/schedule`, {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: `enabled=${currentSchedule.enabled ? 1 : 0}&mode=${mode}&interval=${interval}&time=${encodeURIComponent(timeVal)}`
                });
                currentSchedule.mode = mode;
                currentSchedule.interval = interval;
                currentSchedule.time = timeVal;
                updateScheduleUI();
                alert("Impostazioni pianificazione salvate con successo!");
            } catch (e) {
                alert("Errore salvataggio pianificazione: " + e.message);
            }
        }

        async function handleStart(email, state) {
            try {
                await fetch(`${API_BASE}/api/gdrive/start`, {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: "email=" + encodeURIComponent(email)
                });
                fetchAccounts();
                fetchLogs();
            } catch (e) {
                alert("Errore avvio: " + e.message);
            }
        }

        async function handlePause(email) {
            try {
                await fetch(`${API_BASE}/api/gdrive/pause`, {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: "email=" + encodeURIComponent(email)
                });
                fetchAccounts();
                fetchLogs();
            } catch (e) {
                alert("Errore pausa: " + e.message);
            }
        }

        async function handleStop(email) {
            if (!confirm("Sei sicuro di voler arrestare il download di questo account?")) return;
            try {
                await fetch(`${API_BASE}/api/gdrive/stop`, {
                    method: "POST",
                    headers: { "Content-Type": "application/x-www-form-urlencoded" },
                    body: "email=" + encodeURIComponent(email)
                });
                fetchAccounts();
                fetchLogs();
            } catch (e) {
                alert("Errore arresto: " + e.message);
            }
        }

        let renderedAccountsKey = "";

        async function fetchAccounts() {
            try {
                const res = await fetch(`${API_BASE}/api/gdrive/accounts`);
                const accounts = await res.json();
                const container = document.getElementById('accounts-container');
                if (!accounts || accounts.length === 0) {
                    if (renderedAccountsKey !== "empty") {
                        renderedAccountsKey = "empty";
                        container.innerHTML = `
                            <div class="account-card">
                                <div class="acc-top">
                                    <div class="acc-identity">
                                        <div class="acc-avatar">📁</div>
                                        <div>
                                            <div class="acc-email">In attesa del tuo primo Account Google</div>
                                            <div class="acc-path">Avvia COLLEGA_GOOGLE_DRIVE.bat sul PC per collegare il tuo Drive</div>
                                        </div>
                                    </div>
                                    <span class="badge-status pending">In Attesa</span>
                                </div>
                                <div class="acc-meta">
                                    <div>
                                        <div class="meta-field-label">File di configurazione</div>
                                        <div class="meta-field-val">/root/.config/rclone/rclone.conf</div>
                                    </div>
                                    <div>
                                        <div class="meta-field-label">Destinazione Locale</div>
                                        <div class="meta-field-val">\\\\192.168.1.100\\Google-Drive</div>
                                    </div>
                                </div>
                                <div style="display: flex; gap: 10px; margin-top: 12px;">
                                    <a href="/pkg/gdrive/tools/COLLEGA_GOOGLE_DRIVE.bat" download="COLLEGA_GOOGLE_DRIVE.bat" class="acc-btn-sync" style="flex: 1; text-decoration: none;">
                                        <span>📥 Scarica .BAT per PC</span>
                                    </a>
                                    <button class="acc-btn-sync" onclick="openAddModal()" style="flex: 1; background: rgba(37, 99, 235, 0.2); color: #93c5fd; border-color: rgba(37, 99, 235, 0.4);">
                                        <span>🔑 Istruzioni (1 Clic)</span>
                                    </button>
                                </div>
                            </div>
                        `;
                    }
                    window.currentAccounts = [];
                    return;
                }

                window.currentAccounts = accounts;
                const accountsKey = accounts.map(a => a.email || a.remote).sort().join('|');

                // Se la struttura degli account è nuova, generiamo il DOM iniziale
                if (renderedAccountsKey !== accountsKey) {
                    renderedAccountsKey = accountsKey;
                    container.innerHTML = accounts.map(acc => {
                        const email = acc.email || acc.remote;
                        const cleanId = email.replace(/[^a-zA-Z0-9]/g, '_');
                        const smbDisplay = "\\\\\\\\192.168.1.100\\\\Google-Drive\\\\" + email;

                        return `
                            <div class="account-row" id="row-${cleanId}">
                                <!-- SCHEDA ACCOUNT (SINISTRA) -->
                                <div class="account-card" id="card-${cleanId}">
                                    <div class="acc-top">
                                        <div class="acc-identity">
                                            <div class="acc-avatar" style="background: rgba(16, 185, 129, 0.15); color: #34d399;">☁️</div>
                                            <div>
                                                <div class="acc-email">${email}</div>
                                                <div class="acc-path">${smbDisplay}</div>
                                            </div>
                                        </div>
                                        <div id="badge-card-${cleanId}"></div>
                                    </div>
                                    <div class="acc-meta">
                                        <div>
                                            <div class="meta-field-label">Stato Backup</div>
                                            <div id="statustext-${cleanId}"></div>
                                        </div>
                                        <div>
                                            <div class="meta-field-label">Cartella SATA</div>
                                            <div class="meta-field-val">${acc.folder || '--'}</div>
                                        </div>
                                    </div>
                                    <!-- 3 TASTI: AVVIA / PAUSA / ARRESTA -->
                                    <div style="display: grid; grid-template-columns: 1.2fr 1fr 1fr; gap: 8px; margin-top: auto;">
                                        <button class="acc-btn-sync" id="btn-start-${cleanId}" onclick="handleStart('${email}')">
                                            <span>▶️ Avvia</span>
                                        </button>
                                        <button class="acc-btn-sync" id="btn-pause-${cleanId}" onclick="handlePause('${email}')">
                                            <span>⏸️ Pausa</span>
                                        </button>
                                        <button class="acc-btn-sync" id="btn-stop-${cleanId}" onclick="handleStop('${email}')">
                                            <span>⏹️ Arresta</span>
                                        </button>
                                    </div>
                                </div>

                                <!-- CONSOLE EVENTI LIVE DEDICATA (DESTRA) -->
                                <div class="account-console" id="console-box-${cleanId}">
                                    <div class="acc-console-header">
                                        <div style="display: flex; align-items: center; gap: 10px;">
                                            <span style="font-weight: 700; color: #fff; font-size: 13px;">⚡ Console Live:</span>
                                            <span style="color: var(--accent-cyan); font-family: 'JetBrains Mono', monospace; font-size: 12px; font-weight: 600;">${email}</span>
                                            <div id="badge-console-${cleanId}"></div>
                                        </div>
                                        <span style="color: var(--text-muted); font-size: 11px; font-family: monospace;">Rclone Stream</span>
                                    </div>
                                    <div class="acc-console-body" id="console-${cleanId}">In attesa di eventi di sincronizzazione per ${email}...</div>
                                </div>
                            </div>
                        `;
                    }).join('');
                }

                // Aggiornamento dinamico degli stati SENZA distruggere la console né il testo
                accounts.forEach(acc => {
                    const email = acc.email || acc.remote;
                    const state = acc.state || "idle";
                    const lastSync = acc.last_sync || "";
                    const cleanId = email.replace(/[^a-zA-Z0-9]/g, '_');

                    let statusBadge = '<span class="badge-status" style="background: rgba(100, 116, 139, 0.2); color: #94a3b8; border: 1px solid rgba(100, 116, 139, 0.4);">● FERMO</span>';
                    let statusText = '<div class="meta-field-val" style="color: #94a3b8;">Fermo (Avvio manuale)</div>';
                    let cardBorder = 'rgba(30, 41, 59, 0.8)';
                    
                    let startLabel = "▶️ Avvia";
                    let startDisabled = false;
                    let startStyle = "background: rgba(16, 185, 129, 0.18); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.4); cursor: pointer;";
                    let pauseDisabled = true;
                    let pauseStyle = "background: rgba(245, 158, 11, 0.08); color: #645028; border: 1px solid rgba(245, 158, 11, 0.15); cursor: not-allowed;";
                    let stopDisabled = true;
                    let stopStyle = "background: rgba(239, 68, 68, 0.08); color: #642828; border: 1px solid rgba(239, 68, 68, 0.15); cursor: not-allowed;";

                    if (state === "running") {
                        statusBadge = '<span class="badge-status" style="background: rgba(16, 185, 129, 0.12); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.35);"><span class="pulse-dot-green"></span><span>In Download...</span></span>';
                        statusText = '<div class="meta-field-val" style="color: #34d399; font-weight: 600;">Sincronizzazione in corso...</div>';
                        cardBorder = 'rgba(16, 185, 129, 0.4)';
                        startLabel = "⏳ In Download...";
                        startDisabled = true;
                        startStyle = "background: rgba(16, 185, 129, 0.08); color: #286446; border: 1px solid rgba(16, 185, 129, 0.15); cursor: not-allowed;";
                        pauseDisabled = false;
                        pauseStyle = "background: rgba(245, 158, 11, 0.2); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.4); cursor: pointer;";
                        stopDisabled = false;
                        stopStyle = "background: rgba(239, 68, 68, 0.2); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.4); cursor: pointer;";
                    } else if (state === "paused") {
                        statusBadge = '<span class="badge-status" style="background: rgba(245, 158, 11, 0.12); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.35);"><span style="font-size: 10px;">⏸</span><span>In Pausa</span></span>';
                        statusText = '<div class="meta-field-val" style="color: #fbbf24; font-weight: 600;">Download sospeso in pausa</div>';
                        cardBorder = 'rgba(245, 158, 11, 0.4)';
                        startLabel = "▶️ Riprendi";
                        startDisabled = false;
                        startStyle = "background: rgba(16, 185, 129, 0.25); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.5); cursor: pointer;";
                        pauseDisabled = true;
                        pauseStyle = "background: rgba(245, 158, 11, 0.1); color: #645028; border: 1px solid rgba(245, 158, 11, 0.2); cursor: not-allowed;";
                        stopDisabled = false;
                        stopStyle = "background: rgba(239, 68, 68, 0.2); color: #f87171; border: 1px solid rgba(239, 68, 68, 0.4); cursor: pointer;";
                    } else {
                        if (lastSync) {
                            statusBadge = '<span class="badge-status" style="background: rgba(16, 185, 129, 0.12); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.35);"><span style="font-size: 11px; font-weight: 800;">✓</span><span>Allineato</span></span>';
                            statusText = `<div class="meta-field-val" style="color: #34d399; font-weight: 600;">Allineato (${lastSync})</div>`;
                        } else {
                            statusBadge = '<span class="badge-status" style="background: rgba(100, 116, 139, 0.15); color: #94a3b8; border: 1px solid rgba(100, 116, 139, 0.35);"><span style="font-size: 8px;">●</span><span>Pronto</span></span>';
                            statusText = '<div class="meta-field-val" style="color: #94a3b8; font-weight: 600;">Fermo (Avvio manuale)</div>';
                        }
                    }

                    const cardEl = document.getElementById('card-' + cleanId);
                    if (cardEl) cardEl.style.borderColor = cardBorder;
                    const consoleBoxEl = document.getElementById('console-box-' + cleanId);
                    if (consoleBoxEl) consoleBoxEl.style.borderColor = cardBorder;

                    const bCard = document.getElementById('badge-card-' + cleanId);
                    if (bCard) bCard.innerHTML = statusBadge;
                    const bCons = document.getElementById('badge-console-' + cleanId);
                    if (bCons) bCons.innerHTML = statusBadge;

                    const sText = document.getElementById('statustext-' + cleanId);
                    if (sText) sText.innerHTML = statusText;

                    const btnStart = document.getElementById('btn-start-' + cleanId);
                    if (btnStart) {
                        btnStart.querySelector('span').textContent = startLabel;
                        btnStart.style.cssText = startStyle;
                        btnStart.disabled = startDisabled;
                    }

                    const btnPause = document.getElementById('btn-pause-' + cleanId);
                    if (btnPause) {
                        btnPause.style.cssText = pauseStyle;
                        btnPause.disabled = pauseDisabled;
                    }

                    const btnStop = document.getElementById('btn-stop-' + cleanId);
                    if (btnStop) {
                        btnStop.style.cssText = stopStyle;
                        btnStop.disabled = stopDisabled;
                    }
                });
            } catch (e) {
                console.warn("Backend non raggiungibile:", e);
            }
        }

        async function fetchLogs() {
            if (!window.currentAccounts || window.currentAccounts.length === 0) return;
            for (const acc of window.currentAccounts) {
                const email = acc.email || acc.remote;
                const cleanId = email.replace(/[^a-zA-Z0-9]/g, '_');
                const el = document.getElementById('console-' + cleanId);
                if (!el) continue;
                try {
                    const res = await fetch(`${API_BASE}/api/gdrive/log?email=` + encodeURIComponent(email));
                    const text = await res.text();
                    if (text && text.trim()) {
                        if (el.textContent !== text) {
                            const shouldScroll = (el.scrollTop + el.clientHeight >= el.scrollHeight - 60) || el.scrollTop === 0;
                            el.textContent = text;
                            if (shouldScroll) {
                                el.scrollTop = el.scrollHeight;
                            }
                        }
                    }
                } catch (e) {}
            }
        }

        fetchSchedule();
        fetchAccounts();
        fetchLogs();
        setInterval(fetchAccounts, 3000);
        setInterval(fetchLogs, 3000);
        setInterval(fetchSchedule, 10000);
    </script>
</body>
</html>
"""

os.makedirs("Deploy_NAS/gdrive", exist_ok=True)
with open("Deploy_NAS/gdrive/index.html", "w", encoding="utf-8") as f:
    f.write(gdrive_html)

print("GDrive UI generated successfully!")
