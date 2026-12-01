# -*- coding: utf-8 -*-
"""
Script per rendere 100% Mobile Responsive sia TrueNAS SCALE Core che Google Drive Cloud Vault
con ottimizzazione specifica per Samsung Galaxy S23 Ultra e dispositivi mobili.
"""
import os
import re

def update_gdrive():
    path = "Deploy_NAS/gdrive_deployed.html"
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    responsive_css = """
        /* ========================================================= */
        /* RESPONSIVE MOBILE OPTIMIZATIONS (S23 ULTRA & SMARTPHONES) */
        /* ========================================================= */
        @media (max-width: 768px) {
            body, html {
                overflow-x: hidden !important;
                max-width: 100vw !important;
            }

            #gdrive-topbar {
                padding: 12px 14px !important;
                flex-direction: column !important;
                align-items: stretch !important;
                gap: 12px !important;
                height: auto !important;
            }

            .brand-group {
                gap: 10px !important;
            }

            .brand-logo {
                width: 32px !important;
                height: 32px !important;
                font-size: 16px !important;
            }

            .brand-title {
                font-size: 15px !important;
            }

            .brand-subtitle {
                font-size: 10px !important;
                line-height: 1.3 !important;
            }

            .topbar-actions {
                display: grid !important;
                grid-template-columns: 1fr 1fr !important;
                gap: 8px !important;
                width: 100% !important;
            }

            .btn-nav {
                justify-content: center !important;
                padding: 8px 10px !important;
                font-size: 11px !important;
            }

            main.gdrive-container {
                max-width: 100vw !important;
                padding: 0 12px !important;
                margin: 16px auto !important;
                gap: 20px !important;
                overflow-x: hidden !important;
            }

            /* METRICHE IN GRIGLIA COMPATTA 2 COLONNE */
            .stats-grid {
                grid-template-columns: 1fr 1fr !important;
                gap: 10px !important;
            }

            .stat-card {
                padding: 14px 12px !important;
                gap: 4px !important;
            }

            .stat-label {
                font-size: 10px !important;
            }

            .stat-val {
                font-size: 18px !important;
            }

            .stat-sub {
                font-size: 9px !important;
                line-height: 1.3 !important;
            }

            #sched-card input[type="time"] {
                width: 80px !important;
                min-width: 80px !important;
                font-size: 12px !important;
                padding: 4px 6px !important;
            }

            #sched-card select {
                font-size: 11px !important;
                padding: 5px 8px !important;
            }

            /* INTESTAZIONE SEZIONE E PULSANTI DOWNLOAD */
            .section-header {
                flex-direction: column !important;
                align-items: stretch !important;
                gap: 12px !important;
            }

            .section-header > div:last-child {
                display: flex !important;
                flex-direction: column !important;
                width: 100% !important;
                gap: 8px !important;
            }

            .section-header .btn-nav, .btn-action-primary {
                width: 100% !important;
                justify-content: center !important;
                padding: 11px 14px !important;
                font-size: 13px !important;
            }

            /* SCHEDE ACCOUNT & CONSOLE LIVE */
            .account-row {
                grid-template-columns: 1fr !important;
                gap: 16px !important;
            }

            .account-card {
                padding: 16px !important;
                gap: 14px !important;
            }

            .acc-identity {
                gap: 10px !important;
                min-width: 0 !important;
            }

            .acc-email {
                font-size: 14px !important;
                word-break: break-all !important;
                overflow-wrap: anywhere !important;
            }

            .acc-path {
                font-size: 10px !important;
                word-break: break-all !important;
                overflow-wrap: anywhere !important;
            }

            .acc-meta {
                grid-template-columns: 1fr 1fr !important;
                gap: 8px !important;
            }

            .meta-field-label {
                font-size: 9px !important;
            }

            .meta-field-val {
                font-size: 11px !important;
                word-break: break-all !important;
            }

            .acc-console-header {
                padding: 10px 14px !important;
                flex-wrap: wrap !important;
                gap: 6px !important;
            }

            .acc-console-body {
                min-height: 150px !important;
                max-height: 200px !important;
                font-size: 10px !important;
                padding: 10px 12px !important;
                line-height: 1.4 !important;
                word-break: break-all !important;
                white-space: pre-wrap !important;
            }
        }

        @media (max-width: 480px) {
            .stats-grid {
                grid-template-columns: 1fr !important;
            }
        }
    """

    if "/* RESPONSIVE MOBILE OPTIMIZATIONS (S23 ULTRA" not in html:
        html = html.replace("</style>", responsive_css + "\n    </style>")

    os.makedirs("Deploy_NAS/gdrive", exist_ok=True)
    out_path = "Deploy_NAS/gdrive/index.html"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("GDrive responsive updated successfully:", len(html), "bytes")


def update_truenas():
    path = "Deploy_NAS/truenas_deployed.html"
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    responsive_css = """
        /* ========================================================= */
        /* RESPONSIVE MOBILE OPTIMIZATIONS (TRUENAS SCALE - S23)     */
        /* ========================================================= */
        .mobile-hamburger {
            display: none;
            flex-direction: column;
            justify-content: space-around;
            width: 36px;
            height: 36px;
            background: rgba(0, 188, 212, 0.12);
            border: 1px solid rgba(0, 188, 212, 0.3);
            border-radius: 8px;
            padding: 8px 7px;
            cursor: pointer;
            z-index: 101;
            margin-right: 6px;
        }
        .mobile-hamburger span {
            display: block;
            width: 100%;
            height: 2px;
            background-color: var(--accent-cyan);
            border-radius: 2px;
            transition: all 0.25s ease;
        }

        #sidebar-backdrop {
            display: none;
            position: fixed;
            inset: 0;
            background: rgba(0, 0, 0, 0.75);
            backdrop-filter: blur(4px);
            -webkit-backdrop-filter: blur(4px);
            z-index: 999;
        }
        #sidebar-backdrop.active {
            display: block;
        }

        .btn-mobile-tree {
            display: none;
            background: rgba(0, 188, 212, 0.15);
            color: var(--accent-cyan);
            border: 1px solid rgba(0, 188, 212, 0.35);
            padding: 5px 10px;
            border-radius: 6px;
            font-size: 11px;
            font-weight: 700;
            cursor: pointer;
            align-items: center;
            gap: 5px;
        }

        @media (max-width: 768px) {
            body, html {
                overflow-x: hidden !important;
                max-width: 100vw !important;
            }

            .mobile-hamburger {
                display: flex !important;
            }

            .btn-mobile-tree {
                display: inline-flex !important;
            }

            /* SIDEBAR MOBILE A SCOMPARSA (OFF-CANVAS DRAWER) */
            #sidebar {
                position: fixed !important;
                top: 0 !important;
                left: -285px !important;
                bottom: 0 !important;
                width: 275px !important;
                height: 100vh !important;
                z-index: 1000 !important;
                box-shadow: 4px 0 35px rgba(0, 0, 0, 0.85) !important;
                transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
            }

            #sidebar.mobile-open {
                transform: translateX(285px) !important;
            }

            /* TOPBAR MOBILE */
            #topbar {
                height: 54px !important;
                padding: 0 12px !important;
            }

            .topbar-left {
                gap: 8px !important;
            }

            .page-title {
                font-size: 13px !important;
                font-weight: 700 !important;
                white-space: nowrap !important;
                overflow: hidden !important;
                text-overflow: ellipsis !important;
                max-width: 140px !important;
            }

            .live-status-pill {
                font-size: 10px !important;
                padding: 3px 8px !important;
                gap: 5px !important;
            }

            .topbar-right span[style*="font-family: 'JetBrains Mono'"],
            .telemetry-pill-cpu,
            .telemetry-pill-ram {
                display: none !important;
            }

            /* FILE MANAGER (EXPLORER) ADATTIVO 100% LARGHEZZA */
            .browser-file-container {
                height: calc(100vh - 110px) !important;
                border-radius: 8px !important;
                margin: 6px !important;
            }

            .bf-topbar {
                padding: 6px 10px !important;
                height: auto !important;
                min-height: 44px !important;
                flex-wrap: wrap !important;
                gap: 6px !important;
            }

            .bf-breadcrumbs {
                font-size: 11px !important;
                max-width: 160px !important;
                overflow: hidden !important;
                text-overflow: ellipsis !important;
                white-space: nowrap !important;
            }

            .bf-main {
                position: relative !important;
                display: flex !important;
                flex-direction: column !important;
                overflow: hidden !important;
            }

            /* ALBERO A SINISTRA: SU MOBILE DIVENTA A SCOMPARSA */
            .bf-tree-pane {
                display: none;
                position: absolute !important;
                top: 0 !important;
                left: 0 !important;
                bottom: 0 !important;
                width: 230px !important;
                z-index: 50 !important;
                background: #0d141f !important;
                box-shadow: 4px 0 20px rgba(0, 0, 0, 0.75) !important;
            }

            .bf-tree-pane.mobile-tree-open {
                display: block !important;
            }

            .bf-file-pane {
                width: 100% !important;
                padding: 6px !important;
                overflow-x: auto !important;
                -webkit-overflow-scrolling: touch !important;
            }

            .bf-table {
                min-width: 440px !important;
            }

            /* SCHERMATA LOGIN ADATTIVA */
            .login-topbar {
                position: static !important;
                margin-top: 14px !important;
                margin-bottom: 16px !important;
                justify-content: center !important;
                flex-wrap: wrap !important;
                gap: 8px !important;
            }

            .login-card {
                width: 92% !important;
                max-width: 380px !important;
                padding: 24px 18px !important;
                margin: 0 auto !important;
            }

            .login-title {
                font-size: 19px !important;
            }

            div[style*="grid-template-columns: 1fr 1.2fr"] {
                grid-template-columns: 1fr !important;
                gap: 10px !important;
            }

            /* DASHBOARD CARDS GENERALI */
            .cards-grid {
                grid-template-columns: 1fr !important;
                padding: 10px !important;
                gap: 12px !important;
            }

            .table-responsive {
                overflow-x: auto !important;
                -webkit-overflow-scrolling: touch !important;
            }
        }
    """

    if "/* RESPONSIVE MOBILE OPTIMIZATIONS (TRUENAS SCALE - S23)" not in html:
        html = html.replace("</style>", responsive_css + "\n    </style>")

    # Inserimento pulsante hamburger nella topbar
    old_topbar_left = '<div class="topbar-left">'
    new_topbar_left = '''<div class="topbar-left">
                <button id="mobile-hamburger-btn" class="mobile-hamburger" onclick="toggleMobileSidebar()" title="Apri Menu">
                    <span></span><span></span><span></span>
                </button>'''
    if 'id="mobile-hamburger-btn"' not in html:
        html = html.replace(old_topbar_left, new_topbar_left, 1)

    # Inserimento backdrop per il sidebar
    if 'id="sidebar-backdrop"' not in html:
        html = html.replace('<div id="app-layout">', '<div id="sidebar-backdrop" onclick="closeMobileSidebar()"></div>\n    <div id="app-layout">', 1)

    # Inserimento pulsante per mostrare/nascondere albero cartelle nel file manager
    old_bf_actions = '<div style="display: flex; gap: 8px;">'
    new_bf_actions = '''<div style="display: flex; gap: 8px;">
                        <button class="btn-mobile-tree" onclick="toggleMobileTree()" title="Mostra/Nascondi Albero Cartelle">
                            <span>📂 Albero</span>
                        </button>'''
    if 'btn-mobile-tree' not in html:
        html = html.replace(old_bf_actions, new_bf_actions, 1)

    # Inserimento funzioni JS per gestione mobile
    mobile_js = """
        // GESTIONE RESPONSIVE SIDEBAR MOBILE (S23 ULTRA & SMARTPHONE)
        function toggleMobileSidebar() {
            const sidebar = document.getElementById('sidebar');
            const backdrop = document.getElementById('sidebar-backdrop');
            if (sidebar) sidebar.classList.toggle('mobile-open');
            if (backdrop) backdrop.classList.toggle('active');
        }

        function closeMobileSidebar() {
            const sidebar = document.getElementById('sidebar');
            const backdrop = document.getElementById('sidebar-backdrop');
            if (sidebar) sidebar.classList.remove('mobile-open');
            if (backdrop) backdrop.classList.remove('active');
        }

        function toggleMobileTree() {
            const tree = document.querySelector('.bf-tree-pane');
            if (tree) tree.classList.toggle('mobile-tree-open');
        }
    """
    if "toggleMobileSidebar" not in html:
        html = html.replace("function switchTab(tabId) {", mobile_js + "\n        function switchTab(tabId) {\n            closeMobileSidebar();")

    os.makedirs("Deploy_NAS/truenas", exist_ok=True)
    out_path = "Deploy_NAS/truenas/index.html"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    # Aggiorna anche DEMO_COMPLETA_TRUENAS.html
    with open("DEMO_COMPLETA_TRUENAS.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("TrueNAS responsive updated successfully:", len(html), "bytes")

if __name__ == "__main__":
    update_gdrive()
    update_truenas()
