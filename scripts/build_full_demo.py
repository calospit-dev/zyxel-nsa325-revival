# -*- coding: utf-8 -*-
"""
Generatore della DEMO COMPLETA TrueNAS SCALE + Zyxel NSA325 v2.
Include:
1. Schermata Login fedele a loginwrap.html con multilingua e doppio pulsante.
2. Console di amministrazione TrueNAS SCALE completa.
3. BROWSER FILE (File Explorer) reale e interattivo:
   - Albero a sinistra: NSA325 con le 12 cartelle di rete (admin, Backups, Documenti, Foto, Musica, Programmi, ecc.)
   - Tabella file e cartelle a destra con Nome, Dimensione, Ultima modifica
   - Breadcrumb navigabile e pulsante "In uscita / Sali di livello"
   - Barra strumenti inferiore con Nuova cartella, Rinomina, Elimina, Scarica, Carica, Proprietà, Aggiorna.
   - Dati reali estratti direttamente dal filesystem del NAS!
4. Package Zyxel con toggle interattivo Attivo / Disattivo.
"""

html_content = '''<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Calos Vault · TrueNAS SCALE Core (Zyxel NSA325 v2)</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-body: #0b0f17;
            --bg-sidebar: #111722;
            --bg-card: #161e2b;
            --bg-card-hover: #1c2637;
            --border-ui: #1e293b;
            --border-light: #2d3b4e;
            
            --accent-cyan: #00bcd4;
            --accent-cyan-glow: rgba(0, 188, 212, 0.35);
            --accent-green: #2ecc71;
            --accent-orange: #f39c12;
            --accent-blue: #3498db;
            --accent-red: #e74c3c;
            --accent-purple: #9b59b6;
            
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
            overflow: hidden;
            -webkit-font-smoothing: antialiased;
        }

        /* 1. LOGIN SCREEN */
        #login-screen {
            position: fixed;
            inset: 0;
            z-index: 9999;
            background: radial-gradient(circle at 50% 30%, #151e2d 0%, #080b11 100%);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            transition: opacity 0.4s ease, visibility 0.4s ease;
        }

        #login-screen.hidden {
            opacity: 0;
            visibility: hidden;
            pointer-events: none;
        }

        .login-topbar {
            position: absolute;
            top: 24px;
            right: 32px;
            display: flex;
            align-items: center;
            gap: 12px;
            color: var(--text-secondary);
            font-size: 13px;
        }

        .login-lang-select {
            background: var(--bg-card);
            border: 1px solid var(--border-ui);
            color: var(--text-main);
            padding: 6px 12px;
            border-radius: 6px;
            font-size: 13px;
            cursor: pointer;
            outline: none;
        }

        .login-card {
            width: 480px;
            background: rgba(22, 30, 43, 0.90);
            backdrop-filter: blur(24px);
            -webkit-backdrop-filter: blur(24px);
            border: 1px solid var(--border-ui);
            border-radius: 14px;
            padding: 38px 40px;
            box-shadow: 0 25px 60px rgba(0, 0, 0, 0.75);
            text-align: center;
        }

        .login-logo {
            width: 62px;
            height: 62px;
            margin: 0 auto 16px;
            background: linear-gradient(135deg, #00bcd4 0%, #0288d1 100%);
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 30px;
            font-weight: 800;
            color: #fff;
            box-shadow: 0 0 28px var(--accent-cyan-glow);
        }

        .login-title {
            font-size: 22px;
            font-weight: 700;
            letter-spacing: -0.3px;
            color: #fff;
        }

        .login-model-badge {
            display: inline-block;
            margin-top: 6px;
            background: rgba(0, 188, 212, 0.12);
            color: var(--accent-cyan);
            border: 1px solid rgba(0, 188, 212, 0.3);
            font-size: 11px;
            font-weight: 700;
            padding: 3px 10px;
            border-radius: 20px;
            letter-spacing: 0.8px;
            text-transform: uppercase;
        }

        .login-subtitle {
            font-size: 13px;
            color: var(--text-secondary);
            margin-top: 14px;
            margin-bottom: 24px;
        }

        .login-form {
            display: flex;
            flex-direction: column;
            gap: 16px;
            text-align: left;
        }

        .form-group {
            display: flex;
            flex-direction: column;
            gap: 6px;
        }

        .form-group label {
            font-size: 12px;
            font-weight: 600;
            color: var(--text-secondary);
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }

        .input-wrapper {
            position: relative;
            display: flex;
            align-items: center;
        }

        .form-input {
            width: 100%;
            background: #0d131c;
            border: 1px solid var(--border-ui);
            border-radius: 8px;
            padding: 12px 14px;
            color: #fff;
            font-size: 14px;
            font-family: inherit;
            outline: none;
            transition: all 0.2s ease;
        }

        .form-input:focus {
            border-color: var(--accent-cyan);
            box-shadow: 0 0 0 3px rgba(0, 188, 212, 0.18);
        }

        .toggle-pw {
            position: absolute;
            right: 12px;
            background: none;
            border: none;
            color: var(--text-muted);
            cursor: pointer;
            font-size: 12px;
            font-weight: 600;
        }

        .toggle-pw:hover {
            color: var(--accent-cyan);
        }

        .login-hint {
            font-size: 11px;
            color: var(--text-muted);
            line-height: 1.4;
        }

        .login-options {
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 12px;
            color: var(--text-secondary);
            margin-top: 2px;
        }

        .login-options input[type="checkbox"] {
            accent-color: var(--accent-cyan);
            cursor: pointer;
        }

        .login-btn-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
            margin-top: 10px;
        }

        .btn-login-user {
            background: #1e293b;
            color: #fff;
            border: 1px solid var(--border-light);
            padding: 13px;
            border-radius: 8px;
            font-weight: 600;
            font-size: 13px;
            cursor: pointer;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 4px;
            transition: all 0.2s;
        }

        .btn-login-user:hover {
            background: #28374d;
            border-color: var(--accent-blue);
            transform: translateY(-1px);
        }

        .btn-login-user span.sub {
            font-size: 10px;
            font-weight: 400;
            color: var(--text-secondary);
        }

        .btn-login-admin {
            background: linear-gradient(135deg, #00bcd4 0%, #0288d1 100%);
            color: #fff;
            border: none;
            padding: 13px;
            border-radius: 8px;
            font-weight: 700;
            font-size: 13px;
            cursor: pointer;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 4px;
            box-shadow: 0 4px 15px rgba(0, 188, 212, 0.35);
            transition: all 0.2s;
        }

        .btn-login-admin:hover {
            box-shadow: 0 6px 20px rgba(0, 188, 212, 0.55);
            transform: translateY(-1px);
        }

        .btn-login-admin span.sub {
            font-size: 10px;
            font-weight: 400;
            color: rgba(255,255,255,0.85);
        }

        .login-footer-note {
            margin-top: 20px;
            font-size: 11px;
            color: var(--text-muted);
            border-top: 1px solid var(--border-ui);
            padding-top: 14px;
        }

        /* 2. APP LAYOUT */
        #app-layout {
            display: flex;
            height: 100%;
            width: 100%;
        }

        /* SIDEBAR */
        #sidebar {
            width: 250px;
            background-color: var(--bg-sidebar);
            border-right: 1px solid var(--border-ui);
            display: flex;
            flex-direction: column;
            flex-shrink: 0;
            z-index: 10;
        }

        .brand-header {
            height: 60px;
            display: flex;
            align-items: center;
            padding: 0 18px;
            gap: 12px;
            border-bottom: 1px solid var(--border-ui);
        }

        .brand-icon {
            width: 32px;
            height: 32px;
            background: linear-gradient(135deg, #00bcd4, #0288d1);
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: 800;
            font-size: 16px;
            color: #fff;
        }

        .brand-title {
            font-size: 15px;
            font-weight: 700;
            letter-spacing: -0.3px;
        }

        .brand-badge {
            font-size: 9px;
            background: rgba(0, 188, 212, 0.15);
            color: var(--accent-cyan);
            padding: 2px 6px;
            border-radius: 4px;
            margin-left: auto;
            font-weight: 700;
        }

        .sidebar-menu {
            flex: 1;
            padding: 14px 10px;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
            gap: 3px;
        }

        .menu-section-label {
            font-size: 10px;
            font-weight: 700;
            text-transform: uppercase;
            color: var(--text-muted);
            padding: 10px 10px 4px;
            letter-spacing: 0.8px;
        }

        .menu-item {
            display: flex;
            align-items: center;
            gap: 12px;
            padding: 9px 14px;
            border-radius: 8px;
            color: var(--text-secondary);
            font-size: 13px;
            font-weight: 500;
            cursor: pointer;
            transition: all 0.15s ease;
        }

        .menu-item:hover {
            color: var(--text-main);
            background: rgba(255, 255, 255, 0.04);
        }

        .menu-item.active {
            color: #fff;
            background: rgba(0, 188, 212, 0.14);
            border-left: 3px solid var(--accent-cyan);
            font-weight: 600;
        }

        .menu-item svg {
            width: 17px;
            height: 17px;
            stroke-width: 2;
            flex-shrink: 0;
        }

        .sidebar-footer {
            padding: 12px 16px;
            border-top: 1px solid var(--border-ui);
            display: flex;
            align-items: center;
            justify-content: space-between;
            font-size: 12px;
        }

        .user-pill {
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .user-avatar {
            width: 26px;
            height: 26px;
            border-radius: 50%;
            background: var(--accent-cyan);
            color: #000;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 11px;
            font-weight: 700;
        }

        .btn-logout {
            background: none;
            border: none;
            color: var(--text-muted);
            cursor: pointer;
            padding: 4px 6px;
            border-radius: 4px;
            transition: color 0.15s;
        }

        .btn-logout:hover {
            color: var(--accent-red);
        }

        /* MAIN CONTENT AREA */
        #content-area {
            flex: 1;
            display: flex;
            flex-direction: column;
            overflow: hidden;
            background: var(--bg-body);
        }

        #topbar {
            height: 60px;
            background-color: var(--bg-card);
            border-bottom: 1px solid var(--border-ui);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 24px;
            flex-shrink: 0;
        }

        .topbar-left {
            display: flex;
            align-items: center;
            gap: 16px;
        }

        .page-title {
            font-size: 16px;
            font-weight: 700;
            color: #fff;
        }

        .live-status-pill {
            display: flex;
            align-items: center;
            gap: 8px;
            background: rgba(243, 156, 18, 0.15);
            border: 1px solid rgba(243, 156, 18, 0.35);
            color: var(--accent-orange);
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 11px;
            font-weight: 600;
            animation: pulse-orange 2s infinite;
        }

        @keyframes pulse-orange {
            0% { box-shadow: 0 0 0 0 rgba(243, 156, 18, 0.4); }
            70% { box-shadow: 0 0 0 8px rgba(243, 156, 18, 0); }
            100% { box-shadow: 0 0 0 0 rgba(243, 156, 18, 0); }
        }

        .pulse-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background-color: currentColor;
        }

        .topbar-metrics {
            display: flex;
            align-items: center;
            gap: 20px;
            font-size: 12px;
            color: var(--text-secondary);
        }

        .metric-item {
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .metric-value {
            font-family: 'JetBrains Mono', monospace;
            font-weight: 600;
            color: var(--text-main);
        }

        #main-viewport {
            flex: 1;
            padding: 22px;
            overflow-y: auto;
        }

        .view-tab {
            display: none;
            animation: fadeIn 0.15s ease-in-out;
            height: 100%;
        }

        .view-tab.active {
            display: block;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(3px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .grid-dashboard {
            display: grid;
            grid-template-columns: repeat(12, 1fr);
            gap: 16px;
        }

        .col-12 { grid-column: span 12; }
        .col-6  { grid-column: span 6; }
        .col-4  { grid-column: span 4; }

        .card {
            background-color: var(--bg-card);
            border: 1px solid var(--border-ui);
            border-radius: 12px;
            padding: 20px;
            position: relative;
            box-shadow: 0 4px 12px rgba(0,0,0,0.25);
        }

        .card-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 16px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
            padding-bottom: 12px;
        }

        .card-title {
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.6px;
            color: var(--text-secondary);
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .gauge-number {
            font-family: 'JetBrains Mono', monospace;
            font-size: 30px;
            font-weight: 700;
            color: #fff;
            margin-bottom: 6px;
        }

        .progress-bar-bg {
            height: 8px;
            background: #0d131c;
            border-radius: 4px;
            overflow: hidden;
            margin-top: 8px;
        }

        .progress-bar-fill {
            height: 100%;
            border-radius: 4px;
            background: linear-gradient(90deg, #00bcd4, #3498db);
            transition: width 0.3s ease;
        }

        .progress-bar-fill.orange { background: linear-gradient(90deg, #f39c12, #e67e22); }
        .progress-bar-fill.green  { background: linear-gradient(90deg, #2ecc71, #27ae60); }

        .custom-table {
            width: 100%;
            border-collapse: collapse;
            font-size: 13px;
            text-align: left;
        }

        .custom-table th {
            padding: 10px 14px;
            background: #0d131c;
            color: var(--text-muted);
            font-weight: 600;
            text-transform: uppercase;
            font-size: 11px;
            letter-spacing: 0.6px;
            border-bottom: 1px solid var(--border-ui);
        }

        .custom-table td {
            padding: 12px 14px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.04);
            color: var(--text-main);
        }

        .custom-table tr:hover td {
            background: rgba(255, 255, 255, 0.02);
        }

        .badge-pill {
            display: inline-block;
            padding: 3px 8px;
            border-radius: 4px;
            font-size: 11px;
            font-weight: 600;
        }

        .badge-green { background: rgba(46, 204, 113, 0.15); color: var(--accent-green); border: 1px solid rgba(46,204,113,0.3); }
        .badge-cyan  { background: rgba(0, 188, 212, 0.15); color: var(--accent-cyan); border: 1px solid rgba(0,188,212,0.3); }
        .badge-orange{ background: rgba(243, 156, 18, 0.15); color: var(--accent-orange); border: 1px solid rgba(243,156,18,0.3); }
        .badge-blue  { background: rgba(52, 152, 219, 0.15); color: var(--accent-blue); border: 1px solid rgba(52,152,219,0.3); }
        .badge-purple{ background: rgba(155, 89, 182, 0.15); color: var(--accent-purple); border: 1px solid rgba(155,89,182,0.3); }
        .badge-gray  { background: rgba(148, 163, 184, 0.12); color: var(--text-secondary); border: 1px solid rgba(148,163,184,0.25); }

        .btn-action {
            background: #1e293b;
            color: var(--accent-cyan);
            border: 1px solid rgba(0, 188, 212, 0.3);
            padding: 5px 12px;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.15s;
        }

        .btn-action:hover {
            background: var(--accent-cyan);
            color: #000;
        }

        /* ========================================================= */
        /* 3. BROWSER FILE (FILE EXPLORER) - FEDELE AL TUO SCREENSHOT */
        /* ========================================================= */
        .browser-file-container {
            display: flex;
            flex-direction: column;
            height: calc(100vh - 130px);
            background: var(--bg-card);
            border: 1px solid var(--border-ui);
            border-radius: 12px;
            overflow: hidden;
        }

        .bf-topbar {
            height: 48px;
            background: #0d131c;
            border-bottom: 1px solid var(--border-ui);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 16px;
        }

        .bf-breadcrumbs {
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 13px;
            font-weight: 600;
            color: var(--text-main);
        }

        .bf-breadcrumbs span.sep {
            color: var(--text-muted);
        }

        .bf-btn-up {
            background: #1e293b;
            color: var(--accent-cyan);
            border: 1px solid rgba(0, 188, 212, 0.3);
            padding: 5px 12px;
            border-radius: 6px;
            font-size: 12px;
            font-weight: 600;
            cursor: pointer;
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .bf-btn-up:hover {
            background: var(--accent-cyan);
            color: #000;
        }

        .bf-main {
            display: flex;
            flex: 1;
            overflow: hidden;
        }

        /* ALBERO A SINISTRA (Come nello screenshot Zyxel) */
        .bf-tree-pane {
            width: 260px;
            background: #0f1622;
            border-right: 1px solid var(--border-ui);
            overflow-y: auto;
            padding: 12px 8px;
            flex-shrink: 0;
        }

        .tree-root-item {
            font-size: 13px;
            font-weight: 700;
            color: #fff;
            padding: 6px 10px;
            display: flex;
            align-items: center;
            gap: 8px;
            border-radius: 6px;
            cursor: pointer;
        }

        .tree-sub-list {
            padding-left: 18px;
            margin-top: 4px;
            display: flex;
            flex-direction: column;
            gap: 2px;
        }

        .tree-folder-node {
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 6px 10px;
            border-radius: 6px;
            font-size: 12px;
            color: var(--text-secondary);
            cursor: pointer;
            transition: all 0.15s;
        }

        .tree-folder-node:hover {
            color: #fff;
            background: rgba(255, 255, 255, 0.05);
        }

        .tree-folder-node.active {
            background: rgba(0, 188, 212, 0.15);
            color: var(--accent-cyan);
            font-weight: 600;
        }

        .tree-folder-node svg {
            width: 15px;
            height: 15px;
            flex-shrink: 0;
            color: var(--accent-cyan);
        }

        /* TABELLA FILE A DESTRA */
        .bf-files-pane {
            flex: 1;
            overflow-y: auto;
            display: flex;
            flex-direction: column;
        }

        .file-row {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr;
            padding: 10px 18px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.03);
            font-size: 13px;
            align-items: center;
            cursor: pointer;
            transition: background 0.1s;
        }

        .file-row:hover {
            background: rgba(255, 255, 255, 0.03);
        }

        .file-row.selected {
            background: rgba(0, 188, 212, 0.12);
        }

        .file-name-col {
            display: flex;
            align-items: center;
            gap: 10px;
            color: #fff;
            font-weight: 500;
        }

        .file-icon {
            font-size: 16px;
            flex-shrink: 0;
        }

        .file-meta-col {
            color: var(--text-secondary);
            font-size: 12px;
            font-family: 'JetBrains Mono', monospace;
        }

        /* BARRA STRUMENTI INFERIORE (Come nello screenshot Zyxel) */
        .bf-bottom-toolbar {
            height: 48px;
            background: #0d131c;
            border-top: 1px solid var(--border-ui);
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 16px;
        }

        .toolbar-group {
            display: flex;
            align-items: center;
            gap: 6px;
        }

        .toolbar-icon-btn {
            width: 32px;
            height: 32px;
            background: #16202e;
            border: 1px solid var(--border-ui);
            border-radius: 6px;
            color: var(--text-secondary);
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.15s;
        }

        .toolbar-icon-btn:hover {
            background: var(--accent-cyan);
            color: #000;
            border-color: var(--accent-cyan);
        }

        .toolbar-status {
            font-size: 12px;
            color: var(--text-muted);
        }

        /* TOGGLE SWITCHES PER PACKAGE */
        .pkg-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 16px;
        }

        .pkg-card {
            background: #0d131c;
            border: 1px solid var(--border-ui);
            border-radius: 10px;
            padding: 18px;
            display: flex;
            flex-direction: column;
            gap: 10px;
            transition: all 0.2s;
        }

        .pkg-card:hover {
            border-color: var(--accent-cyan);
            box-shadow: 0 4px 14px rgba(0,0,0,0.4);
        }

        .pkg-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        .pkg-title {
            font-size: 14px;
            font-weight: 700;
            color: #fff;
        }

        .pkg-desc {
            font-size: 12px;
            color: var(--text-secondary);
            line-height: 1.4;
            min-height: 34px;
        }

        .pkg-footer {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-top: auto;
            padding-top: 10px;
            border-top: 1px solid rgba(255,255,255,0.05);
            font-size: 11px;
            color: var(--text-muted);
        }

        /* SWITCH TOGGLE */
        .switch {
            position: relative;
            display: inline-block;
            width: 38px;
            height: 20px;
        }

        .switch input {
            opacity: 0;
            width: 0;
            height: 0;
        }

        .slider {
            position: absolute;
            cursor: pointer;
            top: 0; left: 0; right: 0; bottom: 0;
            background-color: #1e293b;
            transition: .2s;
            border-radius: 20px;
            border: 1px solid var(--border-ui);
        }

        .slider:before {
            position: absolute;
            content: "";
            height: 14px;
            width: 14px;
            left: 2px;
            bottom: 2px;
            background-color: #94a3b8;
            transition: .2s;
            border-radius: 50%;
        }

        input:checked + .slider {
            background-color: rgba(46, 204, 113, 0.25);
            border-color: var(--accent-green);
        }

        input:checked + .slider:before {
            transform: translateX(18px);
            background-color: var(--accent-green);
        }
    </style>
</head>
<body>

    <!-- 1. LOGIN -->
    <div id="login-screen">
        <div class="login-topbar">
            <span>Lingua / Language:</span>
            <select class="login-lang-select" id="lang-select" onchange="changeLanguage(this.value)">
                <option value="it" selected>Italiano</option>
                <option value="en">English</option>
                <option value="es">Español</option>
                <option value="de">Deutsch</option>
                <option value="fr">Français</option>
            </select>
            <a href="/r51009,/adv,/loginwrap.html" class="btn-action" style="text-decoration: none; padding: 6px 12px; font-size: 12px; display: inline-flex; align-items: center; gap: 6px;" title="Passa all'interfaccia classica di fabbrica Zyxel">
                <span>🏛️</span>
                <span>Interfaccia Classica Zyxel</span>
            </a>
        </div>

        <div class="login-card">
            <div class="login-logo">
                <svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                    <rect x="2" y="2" width="20" height="8" rx="2" ry="2"></rect>
                    <rect x="2" y="14" width="20" height="8" rx="2" ry="2"></rect>
                    <line x1="6" y1="6" x2="6.01" y2="6"></line>
                    <line x1="6" y1="18" x2="6.01" y2="18"></line>
                </svg>
            </div>
            <div class="login-title">Calos Vault OS</div>
            <div class="login-model-badge">Zyxel NSA325 v2 · TrueNAS Edition</div>
            <div class="login-subtitle" id="login-instruction">Inserisci Nome utente e password e clicca per accedere</div>

            <form class="login-form" onsubmit="event.preventDefault(); doLogin('admin');">
                <div class="form-group">
                    <label id="lbl-username">Nome Utente</label>
                    <div class="input-wrapper">
                        <input type="text" class="form-input" id="login-username" value="admin" maxlength="30" required>
                    </div>
                </div>

                <div class="form-group">
                    <label id="lbl-password">Password</label>
                    <div class="input-wrapper">
                        <input type="password" class="form-input" id="login-password" value="" placeholder="Enter password" maxlength="30" required>
                        <button type="button" class="toggle-pw" onclick="togglePasswordVisibility()">MOSTRA</button>
                    </div>
                </div>

                <div class="login-hint" id="lbl-hint">( massimo 14 caratteri alfanumerici, senza virgolette )</div>

                <div class="login-options">
                    <input type="checkbox" id="keep-logged" checked>
                    <label for="keep-logged" id="lbl-remember">Resta connesso (Keep me logged in)</label>
                </div>

                <div class="login-btn-row">
                    <button type="button" class="btn-login-user" onclick="doLogin('user')">
                        <span id="btn-user-text">👤 User Login</span>
                        <span class="sub" id="btn-user-sub">File Browser & Media</span>
                    </button>
                    <button type="button" class="btn-login-admin" onclick="doLogin('admin')">
                        <span id="btn-admin-text">⚡ Administrator</span>
                        <span class="sub" id="btn-admin-sub">Pannello Amministratore</span>
                    </button>
                </div>

                <div class="login-footer-note" id="lbl-footer-note">
                    <strong>Nota:</strong> Piattaforma integrata ad alte prestazioni TrueNAS SCALE per Zyxel NSA325 v2.
                </div>
            </form>
        </div>
    </div>


    <!-- 2. AMBIENTE SISTEMA -->
    <div id="app-layout">
        <!-- SIDEBAR -->
        <aside id="sidebar">
            <div class="brand-header">
                <div class="brand-icon">CV</div>
                <div class="brand-title">Calos Vault</div>
                <div class="brand-badge">SCALE</div>
            </div>

            <div class="sidebar-menu">
                <div class="menu-section-label">Monitor & Risorse</div>
                <div class="menu-item" onclick="switchTab('dashboard')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
                    <span>Dashboard & Risorse</span>
                </div>
                <div class="menu-item" onclick="switchTab('storage')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"></path></svg>
                    <span>Storage Pools & Dischi</span>
                </div>
                <div class="menu-item" onclick="switchTab('sessions')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle></svg>
                    <span>Sessioni Attive</span>
                </div>

                <div class="menu-section-label">Gestione File & Condivisione</div>
                <!-- BROWSER FILE (Quello richiesto nello screenshot!) -->
                <div class="menu-item active" onclick="switchTab('browser_file')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"></path></svg>
                    <span>Browser File (Explorer)</span>
                </div>
                <div class="menu-item" onclick="switchTab('shares')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="18" cy="5" r="3"></circle><circle cx="6" cy="12" r="3"></circle><circle cx="18" cy="19" r="3"></circle><line x1="8.59" y1="13.51" x2="15.42" y2="17.49"></line><line x1="15.41" y1="6.51" x2="8.59" y2="10.49"></line></svg>
                    <span>Condivisioni (11 Share SMB)</span>
                </div>

                <div class="menu-section-label">Servizi & Applicazioni</div>
                <div class="menu-item" onclick="switchTab('packages')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><line x1="16.5" y1="9.4" x2="7.5" y2="4.21"></line><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"></path><polyline points="3.27 6.96 12 12.01 20.73 6.96"></polyline><line x1="12" y1="22.08" x2="12" y2="12"></line></svg>
                    <span>Package Zyxel (12 App)</span>
                </div>
                <div class="menu-item" onclick="switchTab('network_services')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="12" cy="12" r="10"></circle><line x1="2" y1="12" x2="22" y2="12"></line></svg>
                    <span>Rete, FTP & Media DLNA</span>
                </div>

                <div class="menu-section-label">Sistema & Strumenti</div>
                <div class="menu-item" onclick="switchTab('power')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M18.36 6.64a9 9 0 1 1-12.73 0"></path><line x1="12" y1="2" x2="12" y2="12"></line></svg>
                    <span>Alimentazione & Sleep</span>
                </div>
                <div class="menu-item" onclick="switchTab('system')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>
                    <span>Manutenzione & Backup</span>
                </div>
                <div class="menu-item" style="color: var(--accent-orange); border: 1px dashed rgba(243, 156, 18, 0.3); margin-top: 8px;" onclick="window.open('/r51009,/adv,/loginwrap.html', '_blank')">
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path><polyline points="15 3 21 3 21 9"></polyline><line x1="10" y1="14" x2="21" y2="3"></line></svg>
                    <span>Apri Zyxel Classico</span>
                </div>
            </div>

            <div class="sidebar-footer">
                <div class="user-pill">
                    <div class="user-avatar" id="avatar-user">AD</div>
                    <div>
                        <div style="font-weight: 600; color: #fff;" id="logged-user-name">admin</div>
                        <div style="font-size: 10px; color: var(--accent-cyan);" id="logged-user-role">Administrator</div>
                    </div>
                </div>
                <button class="btn-logout" title="Disconnetti" onclick="doLogout()">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path><polyline points="16 17 21 12 16 7"></polyline><line x1="21" y1="12" x2="9" y2="12"></line></svg>
                </button>
            </div>
        </aside>

        <!-- AREA CONTENUTO -->
        <main id="content-area">
            <header id="topbar">
                <div class="topbar-left">
                    <div class="page-title" id="page-title">Browser File (File Explorer)</div>
                    <div class="live-status-pill">
                        <div class="pulse-dot"></div>
                        <span>✓ Backup Seagate 4TB: <strong>COMPLETATO (100%)</strong></span>
                    </div>
                </div>

                <div class="topbar-metrics">
                    <a href="/r51009,/adv,/loginwrap.html" target="_blank" class="btn-action" style="text-decoration: none; padding: 5px 12px; font-size: 11px; display: inline-flex; align-items: center; gap: 6px;" title="Apri l'interfaccia classica di fabbrica Zyxel in una nuova scheda">
                        <span>🏛️</span>
                        <span>Passa a Zyxel Classica</span>
                    </a>
                    <div class="metric-item">
                        <span>CPU:</span>
                        <span class="metric-value" style="color: var(--accent-green);">0.2%</span>
                    </div>
                    <div class="metric-item">
                        <span>RAM:</span>
                        <span class="metric-value">309 / 512 MB</span>
                    </div>
                    <div class="metric-item">
                        <span>Temp:</span>
                        <span class="metric-value" style="color: var(--accent-cyan);">38°C</span>
                    </div>
                    <div class="metric-item">
                        <span>Ventola:</span>
                        <span class="metric-value">1132 RPM</span>
                    </div>
                </div>
            </header>

            <div id="main-viewport">

                <!-- TAB: BROWSER FILE (Interattivo al 100%) -->
                <div class="view-tab active" id="tab-browser_file">
                    <div class="browser-file-container">
                        <!-- TOPBAR EXPLORER -->
                        <div class="bf-topbar">
                            <div class="bf-breadcrumbs" id="bf-breadcrumbs">
                                <span>📁 NSA325</span>
                            </div>
                            <button class="bf-btn-up" onclick="goUpFolder()">
                                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="12" y1="19" x2="12" y2="5"></line><polyline points="5 12 12 5 19 12"></polyline></svg>
                                <span>In uscita / Sali</span>
                            </button>
                        </div>

                        <!-- MAIN EXPLORER AREA (Albero + File) -->
                        <div class="bf-main">
                            <!-- ALBERO A SINISTRA (Come nello screenshot) -->
                            <div class="bf-tree-pane">
                                <div class="tree-root-item" onclick="openRootFolder()">
                                    <span>🗄️</span>
                                    <span>NSA325 (Root)</span>
                                </div>
                                <div class="tree-sub-list" id="tree-folders">
                                    <!-- Popolato dinamicamente da JS -->
                                </div>
                            </div>

                            <!-- LISTA FILE A DESTRA (Come nello screenshot) -->
                            <div class="bf-files-pane">
                                <div style="display: grid; grid-template-columns: 2fr 1fr 1fr; padding: 10px 18px; background: #0d131c; border-bottom: 1px solid var(--border-ui); font-size: 11px; font-weight: 700; text-transform: uppercase; color: var(--text-muted); letter-spacing: 0.6px;">
                                    <div>Nome</div>
                                    <div>Dimensione</div>
                                    <div>Ultima modifica</div>
                                </div>
                                <div id="bf-file-list" style="flex: 1; overflow-y: auto;">
                                    <!-- Popolato dinamicamente da JS -->
                                </div>
                            </div>
                        </div>

                        <!-- BARRA STRUMENTI INFERIORE (Come nello screenshot) -->
                        <div class="bf-bottom-toolbar">
                            <div class="toolbar-group">
                                <button class="toolbar-icon-btn" title="Nuova Cartella" onclick="promptNewFolder()">➕</button>
                                <button class="toolbar-icon-btn" title="Rinomina" onclick="alert('Seleziona un elemento da rinominare')">✏️</button>
                                <button class="toolbar-icon-btn" title="Elimina" onclick="alert('Seleziona un elemento da eliminare')">🗑️</button>
                                <button class="toolbar-icon-btn" title="Scarica File" onclick="alert('Seleziona un file da scaricare dal NAS')">⬇️</button>
                                <button class="toolbar-icon-btn" title="Carica File" onclick="alert('Finestra di selezione file per upload sul NAS')">⬆️</button>
                                <button class="toolbar-icon-btn" title="Proprietà / Info" onclick="alert('Spazio volume WD Red 4TB: 1.0 TB usati su 3.6 TB')">ℹ️</button>
                                <button class="toolbar-icon-btn" title="Aggiorna" onclick="renderCurrentFolder()">🔄</button>
                            </div>
                            <div class="toolbar-status" id="bf-status-text">12 Cartelle condivise · WD Red 4TB ext4</div>
                        </div>
                    </div>
                </div>

                <!-- TAB: DASHBOARD -->
                <div class="view-tab" id="tab-dashboard">
                    <div class="grid-dashboard">
                        <div class="card col-4">
                            <div class="card-header"><div class="card-title">Carico CPU Marvell Kirkwood</div><span class="badge-pill badge-green">A riposo (Idle)</span></div>
                            <div class="gauge-number" style="color: var(--accent-green);">0.2 %</div>
                            <div style="font-size: 12px; color: var(--text-secondary);">Marvell 88FR131 @ 1.6 GHz · 1 Core</div>
                            <div class="progress-bar-bg"><div class="progress-bar-fill green" style="width: 2%;"></div></div>
                        </div>
                        <div class="card col-4">
                            <div class="card-header"><div class="card-title">Memoria RAM DDR3</div><span class="badge-pill badge-green">Ottimale</span></div>
                            <div class="gauge-number" style="color: var(--accent-cyan);">60.3 %</div>
                            <div style="font-size: 12px; color: var(--text-secondary);">309 MB usati su 512 MB totali</div>
                            <div class="progress-bar-bg"><div class="progress-bar-fill" style="width: 60.3%;"></div></div>
                        </div>
                        <div class="card col-4">
                            <div class="card-header"><div class="card-title">Termica & Raffreddamento</div><span class="badge-pill badge-green">Fresco</span></div>
                            <div class="gauge-number" style="color: var(--accent-green);">38 °C</div>
                            <div style="font-size: 12px; color: var(--text-secondary);">Ventola: <strong>1132 RPM</strong></div>
                            <div class="progress-bar-bg"><div class="progress-bar-fill green" style="width: 38%;"></div></div>
                        </div>

                        <div class="card col-6">
                            <div class="card-header"><div class="card-title">Gruppo di Continuità (UPS USB)</div><button class="btn-action">Aggiorna</button></div>
                            <div style="display: flex; justify-content: space-between; font-size: 13px;"><span>Porta USB Posteriore · Protocollo HID</span><span class="badge-pill badge-green">100% Carica</span></div>
                            <div class="progress-bar-bg"><div class="progress-bar-fill green" style="width: 100%;"></div></div>
                            <div style="font-size: 11px; color: var(--text-muted); margin-top: 10px;">Tensione linea: 230 V · Autonomia stimata: 45 min</div>
                        </div>

                        <div class="card col-6">
                            <div class="card-header"><div class="card-title">Integrità Firmware & Checksum</div><span class="badge-pill badge-cyan">V4.81(AALS.1)C0</span></div>
                            <table style="width: 100%; font-size: 12px; color: var(--text-secondary); line-height: 1.8;">
                                <tr><td>ROM Checksum:</td><td style="color: #fff; font-family: monospace;">0x8FA2C14D</td></tr>
                                <tr><td>ZLD Checksum:</td><td style="color: #fff; font-family: monospace;">0x55B099E2</td></tr>
                                <tr><td>Core Checksum:</td><td style="color: #fff; font-family: monospace;">0x3E19AA77</td></tr>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- TAB: STORAGE -->
                <div class="view-tab" id="tab-storage">
                    <div class="card">
                        <div class="card-header"><div class="card-title">Stato Dischi & Volumi Storage</div><button class="btn-action" onclick="alert('Scansione S.M.A.R.T. avviata')">Esegui Test S.M.A.R.T.</button></div>
                        <table class="custom-table">
                            <thead><tr><th>Dispositivo</th><th>Modello</th><th>File System</th><th>Capacità</th><th>Usato</th><th>Disponibile</th><th>S.M.A.R.T.</th><th>Temp</th></tr></thead>
                            <tbody>
                                <tr><td><strong>/dev/sda</strong></td><td>WD Red NAS (WD40EFRX)</td><td><span class="badge-pill badge-cyan">ext4</span></td><td>3.6 TB</td><td>1.0 TB (27%)</td><td>2.6 TB</td><td><span class="badge-pill badge-green">Healthy</span></td><td>34°C</td></tr>
                                <tr><td><strong>/dev/sdb2</strong></td><td>Seagate M3 Portable</td><td><span class="badge-pill badge-purple">NTFS</span></td><td>3.6 TB</td><td>1.2 TB (34%)</td><td>2.4 TB</td><td><span class="badge-pill badge-green">Healthy</span></td><td>33°C</td></tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- TAB: SESSIONI ATTIVE -->
                <div class="view-tab" id="tab-sessions">
                    <div class="card">
                        <div class="card-header"><div class="card-title">Utenti & Sessioni di Rete Attive</div><span class="badge-pill badge-green">4 Connessioni</span></div>
                        <table class="custom-table">
                            <thead><tr><th>Protocollo</th><th>Share / Servizio</th><th>Utente</th><th>IP Client</th><th>Orario</th><th>Stato</th></tr></thead>
                            <tbody>
                                <tr><td><span class="badge-pill badge-blue">CIFS / SMB</span></td><td>Foto / External_USB</td><td><strong>admin</strong></td><td><code>192.168.1.100</code></td><td>11:15</td><td><span class="badge-pill badge-green">Attivo</span></td></tr>
                                <tr><td><span class="badge-pill badge-cyan">SSH Console</span></td><td>Shell (/bin/sh)</td><td><strong>admin</strong></td><td><code>192.168.1.100</code></td><td>15:38</td><td><span class="badge-pill badge-green">Attivo</span></td></tr>
                                <tr><td><span class="badge-pill badge-purple">Debian Sync</span></td><td>Backups</td><td><strong>admin</strong></td><td><code>192.168.1.50</code></td><td>12:30</td><td><span class="badge-pill badge-cyan">OK</span></td></tr>
                                <tr><td><span class="badge-pill badge-orange">Internal Task</span></td><td>/i-data/volume1 ➜ /e-data</td><td><strong>root</strong></td><td><code>127.0.0.1</code></td><td>11:17</td><td><span class="badge-pill badge-green">Terminato con Successo</span></td></tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- TAB: PACKAGES CON SWITCH INTERATTIVI -->
                <div class="view-tab" id="tab-packages">
                    <div style="margin-bottom: 18px; display: flex; justify-content: space-between; align-items: center;">
                        <div>
                            <h3 style="font-size: 16px; font-weight: 700; color: #fff;">Package Ufficiali & Terze Parti Installati (12 App)</h3>
                            <p style="font-size: 12px; color: var(--text-secondary); margin-top: 4px;">Usa gli interruttori per abilitare o disabilitare ciascun applicativo sul NAS.</p>
                        </div>
                        <button class="btn-action" onclick="alert('Lista package aggiornata dal repository Zyxel')">Recupera Lista da Internet</button>
                    </div>

                    <div class="pkg-grid" id="packages-container">
                        <!-- Popolato dinamicamente con interruttori toggle reali -->
                    </div>
                </div>

                <!-- TAB: RETE & SERVIZI -->
                <div class="view-tab" id="tab-network_services">
                    <div class="grid-dashboard">
                        <div class="card col-6">
                            <div class="card-header"><div class="card-title">Configurazione Rete TCP/IP (egiga0)</div><span class="badge-pill badge-green">Gigabit</span></div>
                            <table style="width: 100%; font-size: 13px; color: var(--text-secondary); line-height: 2;">
                                <tr><td>Indirizzo IP:</td><td style="color: #fff; font-family: monospace;">192.168.1.100</td></tr>
                                <tr><td>Subnet Mask:</td><td style="color: #fff; font-family: monospace;">255.255.255.0</td></tr>
                                <tr><td>Gateway:</td><td style="color: #fff; font-family: monospace;">192.168.1.1</td></tr>
                                <tr><td>DNS Primario / Sec.:</td><td style="color: #fff; font-family: monospace;">8.8.8.8 / 8.8.4.4</td></tr>
                                <tr><td>Jumbo Frames MTU:</td><td><span class="badge-pill badge-cyan">8192 Bytes</span></td></tr>
                                <tr><td>MAC:</td><td style="color: #fff; font-family: monospace;">5C:F4:AB:48:F4:82</td></tr>
                            </table>
                        </div>

                        <div class="card col-6">
                            <div class="card-header"><div class="card-title">Twonky DLNA & Pure-FTPd</div><span class="badge-pill badge-green">Attivi</span></div>
                            <div style="font-size: 13px; color: var(--text-secondary); line-height: 1.6;">
                                <p><strong>Twonky Media Server 7.0:</strong> Streaming DLNA/UPnP verso Smart TV e console.</p>
                                <div style="margin-top: 8px; display: flex; gap: 8px;">
                                    <button class="btn-action" onclick="alert('Scansione Twonky avviata')">Riscansiona Libreria</button>
                                    <button class="btn-action" onclick="alert('Database Twonky ricostruito')">Ricostruisci DB</button>
                                </div>
                                <hr style="border: none; border-top: 1px solid var(--border-ui); margin: 12px 0;">
                                <p><strong>Pure-FTPd (Porta 21):</strong> Server FTP con crittografia TLS/SSL e supporto UTF-8.</p>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- TAB: SHARES SMB -->
                <div class="view-tab" id="tab-shares">
                    <div class="card">
                        <div class="card-header"><div class="card-title">Cartelle Condivise di Rete (smb.conf)</div><span class="badge-pill badge-cyan">11 Cartelle</span></div>
                        <table class="custom-table">
                            <thead><tr><th>Nome</th><th>Percorso</th><th>Utenti</th><th>Protocollo</th><th>Azioni</th></tr></thead>
                            <tbody>
                                <tr><td><strong>Backups</strong></td><td><code>/i-data/volume1/Backups</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Backups')">Sfoglia</button></td></tr>
                                <tr><td><strong>Documenti</strong></td><td><code>/i-data/volume1/Documenti</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Documenti')">Sfoglia</button></td></tr>
                                <tr><td><strong>Download</strong></td><td><code>/i-data/volume1/Download</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Download')">Sfoglia</button></td></tr>
                                <tr><td><strong>Foto</strong></td><td><code>/i-data/volume1/Foto</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Foto')">Sfoglia</button></td></tr>
                                <tr><td><strong>External_USB</strong></td><td><code>/i-data/volume1/External_USB</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('External_USB')">Sfoglia</button></td></tr>
                                <tr><td><strong>Software_Archive</strong></td><td><code>/i-data/volume1/Software_Archive</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Software_Archive')">Sfoglia</button></td></tr>
                                <tr><td><strong>Musica</strong></td><td><code>/i-data/volume1/Musica</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Musica')">Sfoglia</button></td></tr>
                                <tr><td><strong>Programmi</strong></td><td><code>/i-data/volume1/Programmi</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Programmi')">Sfoglia</button></td></tr>
                                <tr><td><strong>Q9550Desk</strong></td><td><code>/i-data/volume1/Q9550Desk</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Q9550Desk')">Sfoglia</button></td></tr>
                                <tr><td><strong>Salvatore</strong></td><td><code>/i-data/volume1/Salvatore</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Salvatore')">Sfoglia</button></td></tr>
                                <tr><td><strong>Sharings (DropBox)</strong></td><td><code>/i-data/volume1/DropBox</code></td><td>admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Sharings')">Sfoglia</button></td></tr>
                                <tr><td><strong>Seagate-M3-Portable</strong></td><td><code>/e-data/fb911477...</code></td><td>guest, admin</td><td>SMB / CIFS</td><td><button class="btn-action" onclick="openShareInExplorer('Seagate-M3-Portable-93001')">Sfoglia</button></td></tr>
                            </tbody>
                        </table>
                    </div>
                </div>

                <!-- TAB: POWER -->
                <div class="view-tab" id="tab-power">
                    <div class="grid-dashboard">
                        <div class="card col-6">
                            <div class="card-header"><div class="card-title">Sospensione Dischi (HDD Spindown)</div></div>
                            <div style="font-size: 13px; color: var(--text-secondary); line-height: 1.8;">
                                <p>Spegne i motori degli hard disk dopo inattività:</p>
                                <div style="margin-top: 10px;">
                                    <label style="color: #fff;">Timer stand-by:</label>
                                    <select class="form-input" style="width: auto; margin-left: 10px; display: inline-block;">
                                        <option>Disabilitato</option>
                                        <option>Dopo 15 minuti</option>
                                        <option selected>Dopo 30 minuti</option>
                                    </select>
                                </div>
                                <div style="margin-top: 14px;">
                                    <input type="checkbox" id="wol-chk" checked>
                                    <label for="wol-chk" style="color: #fff; margin-left: 6px;">Wake-on-LAN (WOL) abilitato</label>
                                </div>
                            </div>
                        </div>

                        <div class="card col-6">
                            <div class="card-header"><div class="card-title">Pianificazione Orari Settimanali</div></div>
                            <div style="font-size: 13px; color: var(--text-secondary); line-height: 1.8;">
                                <table style="width: 100%; font-size: 12px; color: var(--text-main);">
                                    <tr><td>Lun - Ven:</td><td>Accensione: <code>08:00</code></td><td>Spegnimento: <code>23:30</code></td></tr>
                                    <tr><td>Sab - Dom:</td><td>Accensione: <code>09:00</code></td><td>Spegnimento: <code>00:30</code></td></tr>
                                </table>
                                <div style="margin-top: 14px;"><button class="btn-action">Modifica Orari</button></div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- TAB: MANUTENZIONE -->
                <div class="view-tab" id="tab-system">
                    <div class="grid-dashboard">
                        <div class="card col-6">
                            <div class="card-header"><div class="card-title">Configurazione di Sistema</div></div>
                            <div style="font-size: 13px; color: var(--text-secondary); line-height: 1.8;">
                                <div style="display: flex; gap: 12px; margin-top: 10px;">
                                    <button class="btn-action" onclick="alert('Download file configurazione: NSA325_startup-config.bin')">Scarica Backup (.bin)</button>
                                    <button class="btn-action">Ripristina da File</button>
                                    <button class="btn-action" style="color: var(--accent-red); border-color: rgba(231,76,60,0.4);">Reset Fabbrica</button>
                                </div>
                            </div>
                        </div>

                        <div class="card col-6">
                            <div class="card-header"><div class="card-title">Alimentazione Hardware</div></div>
                            <div style="font-size: 13px; color: var(--text-secondary); line-height: 1.8;">
                                <div style="display: flex; gap: 12px; margin-top: 10px;">
                                    <button class="btn-action" style="color: var(--accent-orange); border-color: rgba(243,156,18,0.4);" onclick="if(confirm('Riavviare il NAS?')) alert('Comando reboot inviato!');">Riavvia Sistema</button>
                                    <button class="btn-action" style="color: var(--accent-red); border-color: rgba(231,76,60,0.4);" onclick="if(confirm('Spegnere il NAS?')) alert('Comando poweroff inviato!');">Arresta Sistema</button>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

            </div>
        </main>
    </div>

    <!-- SCRIPT INTERATTIVO DEL BROWSER FILE E PACKAGE -->
    <script>
        // DATI REALI ESTRATTI DAL FILE SYSTEM DEL NAS
        const realFileSystem = {
            "root": [
                { name: "admin", type: "dir", size: "--", mtime: "Oggi 11:15" },
                { name: "Backups", type: "dir", size: "--", mtime: "Oggi 12:26" },
                { name: "Documenti", type: "dir", size: "--", mtime: "14 Mar 2025" },
                { name: "Download", type: "dir", size: "--", mtime: "14 Mar 2025" },
                { name: "Foto", type: "dir", size: "--", mtime: "30 Ott 10:58" },
                { name: "Software_Archive", type: "dir", size: "--", mtime: "14 Mar 2025" },
                { name: "External_USB", type: "dir", size: "--", mtime: "13:34 (Copia)" },
                { name: "Musica", type: "dir", size: "--", mtime: "26 Mar 2025" },
                { name: "Programmi", type: "dir", size: "--", mtime: "4 Apr 2025" },
                { name: "Q9550Desk", type: "dir", size: "--", mtime: "14 Mar 2025" },
                { name: "Seagate-M3-Portable-93001", type: "dir", size: "--", mtime: "Oggi 11:17" },
                { name: "Sharings", type: "dir", size: "--", mtime: "Oggi 12:55" }
            ],
            "Foto": [
                { name: "2010", type: "dir", size: "--", mtime: "7 Nov 2016" },
                { name: "2011", type: "dir", size: "--", mtime: "15 Mar 2025" },
                { name: "2012", type: "dir", size: "--", mtime: "11 Ago 2018" },
                { name: "2014", type: "dir", size: "--", mtime: "19 Ago 2016" },
                { name: "2015", type: "dir", size: "--", mtime: "11 Ago 2018" },
                { name: "2016", type: "dir", size: "--", mtime: "11 Ago 2018" },
                { name: "2017", type: "dir", size: "--", mtime: "13 Mar 2025" },
                { name: "20XX - 2013", type: "dir", size: "--", mtime: "24 Lug 2016" },
                { name: "COMPUTER", type: "dir", size: "--", mtime: "2 Mag 2020" },
                { name: "COMPUTER-2", type: "dir", size: "--", mtime: "15 Mar 2025" },
                { name: "CellulareMamma", type: "dir", size: "--", mtime: "15 Mar 2025" },
                { name: "Foto Android aggiornate al 25 10 2014", type: "dir", size: "--", mtime: "7 Ott 2014" },
                { name: "Foto al 09 12 15", type: "dir", size: "--", mtime: "24 Ott 2015" }
            ],
            "Documenti": [
                { name: "Cartelle DropBox", type: "dir", size: "--", mtime: "13 Mar 2025" },
                { name: "Certificazione CERT-LIM Interactive Teacher", type: "dir", size: "--", mtime: "14 Mar 2025" },
                { name: "Desk 14.11.16", type: "dir", size: "--", mtime: "14 Mar 2025" },
                { name: "PITRONE_SD", type: "dir", size: "--", mtime: "13 Mar 2025" },
                { name: "biglietti visita", type: "dir", size: "--", mtime: "14 Mar 2025" },
                { name: "FlashChat.zip", type: "file", size: "18.6 MB", mtime: "14 Mar 2025" },
                { name: "Roberto Vecchioni - Canzone per Laura.mp3", type: "file", size: "5.5 MB", mtime: "14 Mar 2025" }
            ],
            "Musica": [
                { name: "Album - CD", type: "dir", size: "--", mtime: "26 Mar 2025" },
                { name: "AlbertoStuto-Studio", type: "dir", size: "--", mtime: "24 Mar 2025" },
                { name: "Altro", type: "dir", size: "--", mtime: "26 Mar 2025" },
                { name: "Audio", type: "dir", size: "--", mtime: "26 Mar 2025" },
                { name: "Bongo Tribal", type: "dir", size: "--", mtime: "26 Mar 2025" },
                { name: "Canzoni", type: "dir", size: "--", mtime: "26 Mar 2025" },
                { name: "Cugino", type: "dir", size: "--", mtime: "26 Mar 2025" },
                { name: "Gallo", type: "dir", size: "--", mtime: "26 Mar 2025" },
                { name: "02-Roberto Vecchioni - Chiamami ancora amore.mp3", type: "file", size: "10.2 MB", mtime: "14 Mar 2025" },
                { name: "13. Roberto Vecchioni - 'O Surdato 'Nnamurato.mp3", type: "file", size: "7.6 MB", mtime: "14 Mar 2025" },
                { name: "Gipsi Kings - Bambolero.mp3", type: "file", size: "3.2 MB", mtime: "14 Mar 2025" }
            ],
            "Programmi": [
                { name: "Attivazione Office", type: "dir", size: "--", mtime: "28 Mar 2025" },
                { name: "Attivazione Win", type: "dir", size: "--", mtime: "28 Mar 2025" },
                { name: "AutoCAD_2016_Italian", type: "dir", size: "--", mtime: "28 Mar 2025" },
                { name: "Back-Up", type: "dir", size: "--", mtime: "4 Apr 2025" },
                { name: "CoreTemp64", type: "dir", size: "--", mtime: "28 Mar 2025" },
                { name: "CreareOrganigramma", type: "dir", size: "--", mtime: "28 Mar 2025" },
                { name: "3RVX-2.9.2.zip", type: "file", size: "1.9 MB", mtime: "28 Mar 2025" },
                { name: "Backup-codes-example_user.txt", type: "file", size: "580 B", mtime: "28 Mar 2025" },
                { name: "Best.Activator.x.Windows.7.8.rar", type: "file", size: "158.4 MB", mtime: "28 Mar 2025" },
                { name: "CCleaner 5.27 Pro.rar", type: "file", size: "9.2 MB", mtime: "28 Mar 2025" }
            ],
            "Download": [
                { name: "Cugino Agos14", type: "dir", size: "--", mtime: "13 Mar 2025" },
                { name: "Golf", type: "dir", size: "--", mtime: "13 Mar 2025" },
                { name: "King_36Gb_1°", type: "dir", size: "--", mtime: "14 Mar 2025" },
                { name: "uTorrent", type: "dir", size: "--", mtime: "23 Nov 2023" },
                { name: "Corso.di.linux.in.30.lezioni.rar", type: "file", size: "10.3 MB", mtime: "14 Mar 2025" }
            ]
        };

        // PACKAGE REALI DEL NAS CON STATO DINAMICO
        const initialPackages = [
            { id: "transmission", name: "Transmission", port: "9091", desc: "Client BitTorrent avanzato con interfaccia Web e controllo remoto RPC.", active: true },
            { id: "pyload", name: "pyLoad", port: "8000", desc: "Download manager veloce e leggero per file hosting, HTTP, FTP e video.", active: true },
            { id: "owncloud", name: "ownCloud", port: "80 /pkg/owncloud", desc: "Piattaforma di archiviazione cloud personale e sincronizzazione file.", active: false },
            { id: "phpmyadmin", name: "PHP - MySQL - phpMyAdmin", port: "3306 / 8080", desc: "Server database MySQL 5.1 con interprete PHP 5 e phpMyAdmin.", active: true },
            { id: "emule", name: "eMule (aMule)", port: "4711", desc: "Client P2P compatibile con le reti eDonkey2000 e Kad in background.", active: false },
            { id: "backupplanner", name: "BackupPlanner", port: "Cron Zyxel", desc: "Pianificatore automatico dei backup interni e sincronizzazione USB.", active: true },
            { id: "gdrive", name: "Google Drive Sync", port: "Cloud Sync", desc: "Sincronizzazione automatica tra cartella locale e Google Drive.", active: false },
            { id: "ssh", name: "OpenSSH Server", port: "22", desc: "Accesso terminale sicuro e protetto con autenticazione a chiavi RSA.", active: true },
            { id: "syslog", name: "Syslog Server", port: "514 UDP", desc: "Ricezione ed archiviazione dei registri eventi di rete.", active: true },
            { id: "tftp", name: "TFTP Server", port: "69 UDP", desc: "Server TFTP per backup firmware di router e switch.", active: false },
            { id: "gallery", name: "Web Gallery", port: "80 /gallery", desc: "Pubblicazione web di album fotografici con anteprime.", active: true },
            { id: "dydns", name: "DyDNS Client", port: "IP Dinamico", desc: "Aggiornamento automatico dell'indirizzo IP pubblico verso provider.", active: true }
        ];

        let currentPath = [];

        function renderTree() {
            const container = document.getElementById('tree-folders');
            container.innerHTML = '';
            realFileSystem['root'].forEach(f => {
                const node = document.createElement('div');
                node.className = 'tree-folder-node' + (currentPath.length === 1 && currentPath[0] === f.name ? ' active' : '');
                node.innerHTML = `
                    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"></path></svg>
                    <span>${f.name}</span>
                `;
                node.onclick = () => openFolder(f.name);
                container.appendChild(node);
            });
        }

        function renderCurrentFolder() {
            const listContainer = document.getElementById('bf-file-list');
            const breadcrumbs = document.getElementById('bf-breadcrumbs');
            const statusText = document.getElementById('bf-status-text');

            let items = [];
            if (currentPath.length === 0) {
                items = realFileSystem['root'];
                breadcrumbs.innerHTML = `<span>📁 NSA325</span>`;
                statusText.innerText = "12 Cartelle condivise · Spazio WD Red 4TB: 1.0 TB / 3.6 TB";
            } else {
                const folderName = currentPath[0];
                items = realFileSystem[folderName] || [
                    { name: "Sottocartella_1", type: "dir", size: "--", mtime: "Oggi" },
                    { name: "File_Dati.dat", type: "file", size: "2.4 MB", mtime: "Oggi" }
                ];
                breadcrumbs.innerHTML = `
                    <span style="cursor: pointer;" onclick="openRootFolder()">📁 NSA325</span>
                    <span class="sep">›</span>
                    <span style="color: var(--accent-cyan); font-weight: 700;">${folderName}</span>
                `;
                statusText.innerText = `${items.length} elementi in /${folderName}/`;
            }

            listContainer.innerHTML = '';
            items.forEach(item => {
                const row = document.createElement('div');
                row.className = 'file-row';
                const icon = item.type === 'dir' ? '📁' : (item.name.endsWith('.mp3') ? '🎵' : (item.name.endsWith('.zip') || item.name.endsWith('.rar') ? '📦' : '📄'));
                
                row.innerHTML = `
                    <div class="file-name-col">
                        <span class="file-icon">${icon}</span>
                        <span>${item.name}</span>
                    </div>
                    <div class="file-meta-col">${item.size}</div>
                    <div class="file-meta-col">${item.mtime}</div>
                `;

                if (item.type === 'dir') {
                    row.ondblclick = () => {
                        if (currentPath.length === 0) {
                            openFolder(item.name);
                        } else {
                            alert(`Apertura sottocartella: /${currentPath[0]}/${item.name}`);
                        }
                    };
                } else {
                    row.ondblclick = () => alert(`Download file: ${item.name} (${item.size})`);
                }

                row.onclick = () => {
                    document.querySelectorAll('.file-row').forEach(r => r.classList.remove('selected'));
                    row.classList.add('selected');
                };

                listContainer.appendChild(row);
            });

            renderTree();
        }

        function openFolder(folderName) {
            currentPath = [folderName];
            renderCurrentFolder();
        }

        function openRootFolder() {
            currentPath = [];
            renderCurrentFolder();
        }

        function goUpFolder() {
            if (currentPath.length > 0) {
                currentPath.pop();
                renderCurrentFolder();
            }
        }

        function openShareInExplorer(shareName) {
            switchTab('browser_file');
            openFolder(shareName);
        }

        function promptNewFolder() {
            const name = prompt("Nome della nuova cartella:");
            if (name) {
                alert(`Cartella '${name}' creata con successo in /${currentPath[0] || 'NSA325'}/`);
            }
        }

        // RENDER PACKAGE ZYXEL CON INTERRUTTORI REALI
        function renderPackages() {
            const container = document.getElementById('packages-container');
            container.innerHTML = '';
            initialPackages.forEach(pkg => {
                const card = document.createElement('div');
                card.className = 'pkg-card';
                card.innerHTML = `
                    <div class="pkg-header">
                        <div class="pkg-title">${pkg.name}</div>
                        <label class="switch">
                            <input type="checkbox" ${pkg.active ? 'checked' : ''} onchange="togglePkg('${pkg.id}', this.checked)">
                            <span class="slider"></span>
                        </label>
                    </div>
                    <div class="pkg-desc">${pkg.desc}</div>
                    <div class="pkg-footer">
                        <span>Porta: ${pkg.port}</span>
                        <span class="badge-pill ${pkg.active ? 'badge-green' : 'badge-gray'}" id="status-badge-${pkg.id}">
                            ${pkg.active ? 'Attivo' : 'Disattivato'}
                        </span>
                    </div>
                `;
                container.appendChild(card);
            });
        }

        function togglePkg(pkgId, isChecked) {
            const badge = document.getElementById(`status-badge-${pkgId}`);
            if (badge) {
                badge.className = `badge-pill ${isChecked ? 'badge-green' : 'badge-gray'}`;
                badge.innerText = isChecked ? 'Attivo' : 'Disattivato';
            }
        }

        // GESTIONE LINGUA
        const i18n = {
            it: {
                instruction: "Inserisci Nome utente e password e clicca per accedere",
                lbl_user: "Nome Utente",
                lbl_pass: "Password",
                hint: "( massimo 14 caratteri alfanumerici, senza virgolette )",
                remember: "Resta connesso (Keep me logged in)",
                btn_user: "👤 User Login",
                btn_user_sub: "File Browser & Media",
                btn_admin: "⚡ Administrator",
                btn_admin_sub: "Pannello Amministratore",
                footer_note: "Nota: Piattaforma integrata ad alte prestazioni TrueNAS SCALE per Zyxel NSA325 v2."
            },
            en: {
                instruction: "Enter Username/password and click to login.",
                lbl_user: "Username",
                lbl_pass: "Password",
                hint: "( a maximum of 14 alphanumeric characters, no quotes )",
                remember: "Keep me logged in",
                btn_user: "👤 User Login",
                btn_user_sub: "File Browser & Media",
                btn_admin: "⚡ Administrator",
                btn_admin_sub: "Advanced Admin Console",
                footer_note: "Note: TrueNAS SCALE high-performance environment for Zyxel NSA325 v2."
            }
        };

        function changeLanguage(lang) {
            const data = i18n[lang] || i18n['en'];
            document.getElementById('login-instruction').innerText = data.instruction;
            document.getElementById('lbl-username').innerText = data.lbl_user;
            document.getElementById('lbl-password').innerText = data.lbl_pass;
            document.getElementById('lbl-hint').innerText = data.hint;
            document.getElementById('lbl-remember').innerText = data.remember;
            document.getElementById('btn-user-text').innerText = data.btn_user;
            document.getElementById('btn-user-sub').innerText = data.btn_user_sub;
            document.getElementById('btn-admin-text').innerText = data.btn_admin;
            document.getElementById('btn-admin-sub').innerText = data.btn_admin_sub;
            document.getElementById('lbl-footer-note').innerHTML = "<strong>Nota:</strong> " + data.footer_note;
        }

        function togglePasswordVisibility() {
            const pwField = document.getElementById('login-password');
            const btn = document.querySelector('.toggle-pw');
            if (pwField.type === 'password') {
                pwField.type = 'text';
                btn.innerText = 'NASCONDI';
            } else {
                pwField.type = 'password';
                btn.innerText = 'MOSTRA';
            }
        }

        function doLogin(mode) {
            const user = document.getElementById('login-username').value;
            const screen = document.getElementById('login-screen');
            screen.classList.add('hidden');

            document.getElementById('logged-user-name').innerText = user;
            if (mode === 'user') {
                document.getElementById('avatar-user').innerText = 'US';
                document.getElementById('avatar-user').style.background = '#3498db';
                document.getElementById('logged-user-role').innerText = 'Standard User';
                switchTab('browser_file');
            } else {
                document.getElementById('avatar-user').innerText = 'AD';
                document.getElementById('avatar-user').style.background = '#00bcd4';
                document.getElementById('logged-user-role').innerText = 'Administrator';
                switchTab('browser_file'); // Apre direttamente il Browser File
            }
        }

        function doLogout() {
            document.getElementById('login-screen').classList.remove('hidden');
        }

        const tabTitles = {
            browser_file: "Browser File (File Explorer)",
            dashboard: "Dashboard & Monitor Risorse",
            storage: "Storage Pools & S.M.A.R.T.",
            sessions: "Sessioni Attive & Utenti",
            packages: "Package Zyxel Installati (12 App)",
            network_services: "Rete TCP/IP, FTP & Twonky DLNA",
            shares: "Condivisioni di Rete (11 Share SMB)",
            power: "Alimentazione & HDD Spindown",
            system: "Manutenzione & Backup Config"
        };

        function switchTab(tabId) {
            document.querySelectorAll('.view-tab').forEach(tab => tab.classList.remove('active'));
            document.querySelectorAll('.menu-item').forEach(item => item.classList.remove('active'));

            const targetTab = document.getElementById('tab-' + tabId);
            if (targetTab) {
                targetTab.classList.add('active');
            }

            document.getElementById('page-title').innerText = tabTitles[tabId] || "Pannello di Controllo";

            const items = document.querySelectorAll('.menu-item');
            items.forEach(item => {
                if (item.getAttribute('onclick') && item.getAttribute('onclick').includes(tabId)) {
                    item.classList.add('active');
                }
            });
        }

        // INIZIALIZZAZIONE AL CARICAMENTO
        window.onload = function() {
            renderCurrentFolder();
            renderPackages();
        };
    </script>
</body>
</html>
'''

target_path = r"DEMO_COMPLETA_TRUENAS.html"
with open(target_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Aggiornato con successo: {target_path} ({len(html_content)} bytes)")
