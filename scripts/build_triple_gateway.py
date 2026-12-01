# -*- coding: utf-8 -*-
import os

portal_html = """<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0">
    <meta name="theme-color" content="#070a0f">
    <meta name="apple-mobile-web-app-capable" content="yes">
    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
    <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
    <meta http-equiv="Pragma" content="no-cache">
    <meta http-equiv="Expires" content="0">
    <title>Calos Vault · Portale Gateway (Zyxel NSA325 v2)</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-body: #070a0f;
            --bg-card: #111722;
            --bg-card-hover: #161f2e;
            --border-ui: #1e293b;
            --border-hover: #334155;
            
            --accent-cyan: #00bcd4;
            --accent-cyan-glow: rgba(0, 188, 212, 0.4);
            --accent-green: #10b981;
            --accent-green-glow: rgba(16, 185, 129, 0.4);
            --accent-blue: #2563eb;
            --accent-blue-glow: rgba(37, 99, 235, 0.4);
            
            --text-main: #f8fafc;
            --text-secondary: #94a3b8;
            --text-muted: #64748b;
        }

        * {
            box-sizing: border-box;
            margin: 0;
            padding: 0;
            -webkit-tap-highlight-color: transparent;
        }

        html {
            min-height: 100%;
            background: #06090e;
        }

        body {
            min-height: 100vh;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: radial-gradient(circle at 50% 15%, #151e2e 0%, #06090e 100%);
            color: var(--text-main);
            overflow-x: hidden;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 30px 20px;
            -webkit-font-smoothing: antialiased;
        }

        /* HEADER CENTRALE */
        .gateway-header {
            text-align: center;
            margin-bottom: 30px;
            width: 100%;
            max-width: 800px;
            animation: fadeInDown 0.5s ease;
        }

        .system-badge {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            background: rgba(0, 188, 212, 0.1);
            border: 1px solid rgba(0, 188, 212, 0.25);
            padding: 5px 14px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.6px;
            color: var(--accent-cyan);
            text-transform: uppercase;
            margin-bottom: 12px;
            max-width: 100%;
        }

        .gateway-title {
            font-size: clamp(24px, 4vw, 32px);
            font-weight: 800;
            letter-spacing: -0.6px;
            color: #fff;
            margin-bottom: 8px;
            line-height: 1.2;
        }

        .gateway-subtitle {
            font-size: clamp(13px, 2.5vw, 14.5px);
            color: var(--text-secondary);
            line-height: 1.5;
        }

        .gateway-ip-badge {
            font-family: 'JetBrains Mono', monospace;
            background: #0d131c;
            border: 1px solid var(--border-ui);
            padding: 2px 8px;
            border-radius: 6px;
            color: var(--accent-cyan);
            font-weight: 600;
            white-space: nowrap;
        }

        /* GRIGLIA A 3 CARD */
        .gateway-cards {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 22px;
            width: 1240px;
            max-width: 96vw;
            animation: fadeInUp 0.6s ease;
        }

        .portal-card {
            background: rgba(17, 23, 34, 0.88);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border: 1px solid var(--border-ui);
            border-radius: 16px;
            padding: 26px 22px;
            display: flex;
            flex-direction: column;
            cursor: pointer;
            position: relative;
            overflow: hidden;
            transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
            text-decoration: none;
            color: inherit;
        }

        .portal-card::before {
            content: "";
            position: absolute;
            inset: 0;
            border-radius: 16px;
            padding: 1.5px;
            background: linear-gradient(135deg, transparent, transparent);
            -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
            -webkit-mask-composite: xor;
            mask-composite: exclude;
            pointer-events: none;
            transition: background 0.3s ease;
        }

        /* CARD 1 - TRUENAS SCALE */
        .portal-card.truenas:hover {
            transform: translateY(-5px);
            background: rgba(22, 31, 46, 0.95);
            border-color: var(--accent-cyan);
            box-shadow: 0 16px 36px rgba(0, 0, 0, 0.5), 0 0 25px var(--accent-cyan-glow);
        }
        .portal-card.truenas:hover::before {
            background: linear-gradient(135deg, #00bcd4, #0288d1);
        }

        /* CARD 2 - GOOGLE DRIVE VAULT */
        .portal-card.gdrive:hover {
            transform: translateY(-5px);
            background: rgba(22, 31, 46, 0.95);
            border-color: var(--accent-green);
            box-shadow: 0 16px 36px rgba(0, 0, 0, 0.5), 0 0 25px var(--accent-green-glow);
        }
        .portal-card.gdrive:hover::before {
            background: linear-gradient(135deg, #10b981, #059669);
        }

        /* CARD 3 - ZYXEL CLASSIC */
        .portal-card.zyxel:hover {
            transform: translateY(-5px);
            background: rgba(22, 31, 46, 0.95);
            border-color: var(--accent-blue);
            box-shadow: 0 16px 36px rgba(0, 0, 0, 0.5), 0 0 25px var(--accent-blue-glow);
        }
        .portal-card.zyxel:hover::before {
            background: linear-gradient(135deg, #3b82f6, #1d4ed8);
        }

        .portal-card:active {
            transform: scale(0.985);
        }

        .card-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 16px;
        }

        .card-icon {
            width: 50px;
            height: 50px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            flex-shrink: 0;
        }

        .card-icon.truenas {
            background: linear-gradient(135deg, #00bcd4, #0288d1);
            color: #fff;
            box-shadow: 0 6px 18px rgba(0, 188, 212, 0.35);
        }

        .card-icon.gdrive {
            background: linear-gradient(135deg, #10b981, #047857);
            color: #fff;
            box-shadow: 0 6px 18px rgba(16, 185, 129, 0.35);
        }

        .card-icon.zyxel {
            background: linear-gradient(135deg, #2563eb, #1e40af);
            color: #fff;
            box-shadow: 0 6px 18px rgba(37, 99, 235, 0.35);
        }

        .card-tag {
            font-size: 11px;
            font-weight: 700;
            padding: 4px 10px;
            border-radius: 6px;
            text-transform: uppercase;
            letter-spacing: 0.6px;
            white-space: nowrap;
        }

        .card-tag.cyan {
            background: rgba(0, 188, 212, 0.15);
            color: var(--accent-cyan);
            border: 1px solid rgba(0, 188, 212, 0.3);
        }

        .card-tag.green {
            background: rgba(16, 185, 129, 0.15);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.3);
        }

        .card-tag.blue {
            background: rgba(37, 99, 235, 0.15);
            color: #60a5fa;
            border: 1px solid rgba(37, 99, 235, 0.3);
        }

        .card-title {
            font-size: 20px;
            font-weight: 700;
            color: #fff;
            margin-bottom: 6px;
            letter-spacing: -0.3px;
        }

        .card-desc {
            font-size: 13px;
            color: var(--text-secondary);
            line-height: 1.5;
            margin-bottom: 16px;
            min-height: 42px;
        }

        /* LISTA PUNTI FORZA (DESKTOP) */
        .feature-list {
            list-style: none;
            display: flex;
            flex-direction: column;
            gap: 10px;
            margin-bottom: 22px;
            flex-grow: 1;
        }

        .feature-item {
            display: flex;
            align-items: flex-start;
            gap: 9px;
            font-size: 12.5px;
            color: var(--text-main);
            line-height: 1.4;
        }

        .feature-item svg {
            width: 15px;
            height: 15px;
            flex-shrink: 0;
            margin-top: 2px;
        }

        .feature-item.cyan svg { color: var(--accent-cyan); }
        .feature-item.green svg { color: #34d399; }
        .feature-item.blue svg { color: #60a5fa; }

        .feature-item strong {
            color: #fff;
        }

        /* PULSANTE ACCEDI */
        .card-btn {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            width: 100%;
            padding: 12px 18px;
            border-radius: 8px;
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 0.3px;
            transition: all 0.2s ease;
        }

        .card-btn.truenas {
            background: rgba(0, 188, 212, 0.12);
            color: var(--accent-cyan);
            border: 1px solid rgba(0, 188, 212, 0.3);
        }
        .portal-card.truenas:hover .card-btn.truenas {
            background: var(--accent-cyan);
            color: #041f27;
            box-shadow: 0 0 20px rgba(0, 188, 212, 0.5);
        }

        .card-btn.gdrive {
            background: rgba(16, 185, 129, 0.12);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.3);
        }
        .portal-card.gdrive:hover .card-btn.gdrive {
            background: var(--accent-green);
            color: #022c22;
            box-shadow: 0 0 20px rgba(16, 185, 129, 0.5);
        }

        .card-btn.zyxel {
            background: #2563eb;
            color: #fff;
            border: 1px solid #3b82f6;
        }
        .portal-card.zyxel:hover .card-btn.zyxel {
            background: #1d4ed8;
            box-shadow: 0 0 20px rgba(37, 99, 235, 0.5);
        }

        /* FOOTER */
        .gateway-footer {
            margin-top: 28px;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 10px;
            animation: fadeIn 0.8s ease;
            text-align: center;
        }

        .hardware-specs {
            display: flex;
            gap: 12px;
            font-size: 12px;
            color: var(--text-muted);
            font-family: 'JetBrains Mono', monospace;
            flex-wrap: wrap;
            justify-content: center;
            line-height: 1.4;
        }

        /* ============================================================ */
        /* RESPONSIVE DESIGN PER TABLET E SMARTPHONE                    */
        /* ============================================================ */
        @media (max-width: 1100px) {
            body {
                justify-content: flex-start;
                padding: 24px 16px;
            }
            .gateway-cards {
                grid-template-columns: 1fr;
                max-width: 580px;
                gap: 18px;
            }
        }

        @media (max-width: 640px) {
            body {
                padding: 16px 12px 28px 12px;
            }

            .gateway-header {
                margin-bottom: 18px;
            }

            .system-badge {
                font-size: 10px;
                padding: 4px 10px;
                gap: 6px;
                margin-bottom: 8px;
            }
            .system-badge-extra {
                display: none;
            }

            .gateway-title {
                font-size: 22px;
                letter-spacing: -0.4px;
                margin-bottom: 5px;
            }

            .gateway-subtitle {
                font-size: 12.5px;
                line-height: 1.4;
            }

            .gateway-cards {
                gap: 14px;
                width: 100%;
                max-width: 100%;
            }

            .portal-card {
                padding: 16px 14px;
                border-radius: 14px;
                background: rgba(17, 23, 34, 0.95);
            }

            .card-top {
                margin-bottom: 10px;
            }

            .card-icon {
                width: 42px;
                height: 42px;
                border-radius: 10px;
            }
            .card-icon svg {
                width: 22px;
                height: 22px;
            }

            .card-tag {
                font-size: 10px;
                padding: 3px 8px;
            }

            .card-title {
                font-size: 18px;
                margin-bottom: 4px;
            }

            .card-desc {
                font-size: 12px;
                line-height: 1.4;
                margin-bottom: 12px;
                min-height: auto;
            }

            /* CHIP RAPIDI SU SMARTPHONE */
            .feature-list {
                flex-direction: row;
                flex-wrap: wrap;
                gap: 6px;
                margin-bottom: 14px;
            }

            .feature-item {
                font-size: 11px;
                background: rgba(255, 255, 255, 0.04);
                border: 1px solid rgba(255, 255, 255, 0.08);
                padding: 4px 8px;
                border-radius: 6px;
                line-height: 1.2;
                gap: 4px;
            }

            .feature-item svg {
                display: none;
            }

            .feature-item .feat-desc {
                display: none;
            }

            .feature-item strong {
                font-weight: 600;
                color: #e2e8f0;
            }

            .card-btn {
                padding: 12px 14px;
                font-size: 13px;
                border-radius: 7px;
            }

            .gateway-footer {
                margin-top: 20px;
            }

            .hardware-specs {
                font-size: 10.5px;
                gap: 8px;
            }
        }

        @keyframes fadeInDown {
            from { opacity: 0; transform: translateY(-16px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes fadeInUp {
            from { opacity: 0; transform: translateY(16px); }
            to { opacity: 1; transform: translateY(0); }
        }
        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }
    </style>
</head>
<body>

    <!-- INTESTAZIONE -->
    <header class="gateway-header">
        <div class="system-badge">
            <span>● Calos Vault OS</span>
            <span>·</span>
            <span>Triplo Gateway</span>
            <span class="system-badge-extra">· Zyxel NSA325 v2</span>
        </div>
        <h1 class="gateway-title">Seleziona l'Ambiente di Lavoro</h1>
        <p class="gateway-subtitle">
            Scegli quale interfaccia avviare sul tuo NAS <span class="gateway-ip-badge">192.168.1.100</span>
        </p>
    </header>

    <!-- TRE AMBIENTI (CARD RESPONSIVE) -->
    <div class="gateway-cards">

        <!-- CARD 1: TRUENAS SCALE CORE -->
        <a href="/pkg/truenas/?v=3.2" class="portal-card truenas" title="Avvia TrueNAS SCALE Edition">
            <div class="card-top">
                <div class="card-icon truenas">
                    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <rect x="2" y="2" width="20" height="8" rx="2"></rect>
                        <rect x="2" y="14" width="20" height="8" rx="2"></rect>
                        <line x1="6" y1="6" x2="6.01" y2="6"></line>
                        <line x1="6" y1="18" x2="6.01" y2="18"></line>
                    </svg>
                </div>
                <span class="card-tag cyan">⚡ Storage OS</span>
            </div>

            <div class="card-title">TrueNAS SCALE Core</div>
            <div class="card-desc">
                Interfaccia Dark Mode ad alta reattività per l'uso quotidiano: gestione dischi, file manager e monitoraggio hardware.
            </div>

            <ul class="feature-list">
                <li class="feature-item cyan">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>📁 File Explorer:</strong> <span class="feat-desc">navigazione rapida, upload e download</span></span>
                </li>
                <li class="feature-item cyan">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>⚡ Monitor Live:</strong> <span class="feat-desc">CPU Kirkwood, RAM, Ventola, Task Manager</span></span>
                </li>
                <li class="feature-item cyan">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>🔌 Alimentazione:</strong> <span class="feat-desc">riavvio e spegnimento controllato</span></span>
                </li>
                <li class="feature-item cyan">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>🌙 Dark Theme:</strong> <span class="feat-desc">grafica fluida a zero impatto RAM</span></span>
                </li>
            </ul>

            <div class="card-btn truenas">
                <span>Accedi a TrueNAS SCALE</span>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"></polyline></svg>
            </div>
        </a>

        <!-- CARD 2: GOOGLE DRIVE VAULT -->
        <a href="/pkg/gdrive/" class="portal-card gdrive" title="Avvia Google Drive Cloud Vault">
            <div class="card-top">
                <div class="card-icon gdrive">
                    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM14 13v4h-4v-4H7l5-5 5 5h-3z"></path>
                    </svg>
                </div>
                <span class="card-tag green">☁️ Cloud Vault</span>
            </div>

            <div class="card-title">Google Drive Vault</div>
            <div class="card-desc">
                Pannello per il download e la sincronizzazione automatica dei tuoi account Google Drive direttamente su disco SATA 4TB.
            </div>

            <ul class="feature-list">
                <li class="feature-item green">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>☁️ Multi-Account:</strong> <span class="feat-desc">cartelle separate per ogni email Google</span></span>
                </li>
                <li class="feature-item green">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>🔄 Sync Incrementale:</strong> <span class="feat-desc">scarica solo le novità con motore Rclone</span></span>
                </li>
                <li class="feature-item green">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>⏱️ Schedulatore:</strong> <span class="feat-desc">notturno fisso o periodico 30m / 1h / 2h</span></span>
                </li>
                <li class="feature-item green">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>📂 Rete Windows:</strong> <span class="feat-desc">\\\\192.168.1.100\\Google-Drive</span></span>
                </li>
            </ul>

            <div class="card-btn gdrive">
                <span>Accedi a Google Drive Vault</span>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"></polyline></svg>
            </div>
        </a>

        <!-- CARD 3: ZYXEL CLASSIC MANAGEMENT -->
        <a href="/r51009,/adv,/loginwrap.html" class="portal-card zyxel" title="Avvia Interfaccia Classica Zyxel">
            <div class="card-top">
                <div class="card-icon zyxel">
                    <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>
                        <polyline points="9 22 9 12 15 12 15 22"></polyline>
                    </svg>
                </div>
                <span class="card-tag blue">🏛️ Fabbrica Stock</span>
            </div>

            <div class="card-title">Zyxel Management Suite</div>
            <div class="card-desc">
                L'interfaccia classica di fabbrica originale del firmware Zyxel V4.81 con tutti i moduli tradizionali intatti.
            </div>

            <ul class="feature-list">
                <li class="feature-item blue">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>🏛️ Gestione Stock:</strong> <span class="feat-desc">configurazione originale firmware Zyxel</span></span>
                </li>
                <li class="feature-item blue">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>📁 File Playzone:</strong> <span class="feat-desc">browser file originale del produttore</span></span>
                </li>
                <li class="feature-item blue">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>💾 Dischi Legacy:</strong> <span class="feat-desc">utility volume, SMART e formattazione</span></span>
                </li>
                <li class="feature-item blue">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
                    <span><strong>⚙️ 100% Intatto:</strong> <span class="feat-desc">nessuna alterazione ai menu nativi</span></span>
                </li>
            </ul>

            <div class="card-btn zyxel">
                <span>Accedi a Zyxel Classico</span>
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="9 18 15 12 9 6"></polyline></svg>
            </div>
        </a>

    </div>

    <!-- FOOTER -->
    <footer class="gateway-footer">
        <div class="hardware-specs">
            <span>Marvell Kirkwood 1.6 GHz</span>
            <span>·</span>
            <span>512 MB RAM</span>
            <span>·</span>
            <span>WD Red 4TB SATA</span>
            <span>·</span>
            <span>Firmware V4.81</span>
        </div>
    </footer>

</body>
</html>
"""

with open("SELETTORE_INTERFACCIA.html", "w", encoding="utf-8") as f:
    f.write(portal_html)

os.makedirs("Deploy_NAS/portal", exist_ok=True)
with open("Deploy_NAS/portal/index.html", "w", encoding="utf-8") as f:
    f.write(portal_html)

print("Responsive Portal 3-card generated successfully!")
