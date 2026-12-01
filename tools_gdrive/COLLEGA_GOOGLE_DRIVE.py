# -*- coding: utf-8 -*-
import getpass
import os
import subprocess


def main():
    print("=" * 75)
    print("  ZYXEL NAS - GOOGLE DRIVE OAUTH SETUP (RCLONE)")
    print("=" * 75)
    print("")

    nas_host = os.getenv("NAS_HOST") or input("NAS IP address (e.g. 192.168.1.100): ").strip()
    if not nas_host:
        print("Error: NAS IP address is required.")
        return

    nas_user = os.getenv("NAS_SSH_USER") or input("NAS SSH user [root]: ").strip() or "root"
    nas_pass = os.getenv("NAS_SSH_PASS") or getpass.getpass("NAS SSH password: ")
    nas_volume = os.getenv("NAS_VOLUME_PATH") or input("NAS volume path [/i-data/volume1]: ").strip() or "/i-data/volume1"

    email = input("Google email address to link (e.g. your-email@example.com): ").strip()
    if not email:
        print("Error: email address is required.")
        return

    remote_name = "gdrive_" + email.replace("@", "_").replace(".", "_")
    script_dir = os.path.dirname(os.path.abspath(__file__))

    rclone_candidates = [
        os.path.join(script_dir, "rclone.exe"),
        os.path.join(script_dir, "rclone"),
        "rclone.exe",
        "rclone",
    ]
    rclone_bin = next((c for c in rclone_candidates if os.path.exists(c)), "rclone")

    plink_candidates = [
        os.path.join(script_dir, "plink.exe"),
        r"C:\Program Files\PuTTY\plink.exe",
        "plink.exe",
    ]
    putty_plink = next((c for c in plink_candidates if os.path.exists(c)), None)

    pscp_candidates = [
        os.path.join(script_dir, "pscp.exe"),
        r"C:\Program Files\PuTTY\pscp.exe",
        "pscp.exe",
    ]
    putty_pscp = next((c for c in pscp_candidates if os.path.exists(c)), None)

    if not putty_plink or not putty_pscp:
        print("Error: plink.exe or pscp.exe not found (install PuTTY or place them in tools_gdrive/).")
        return

    print("\n1. Starting official Google OAuth authorization via rclone...")
    proc = subprocess.Popen([rclone_bin, "authorize", "drive"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    stdout, stderr = proc.communicate()

    token_str = ""
    lines = stdout.splitlines()
    for i, line in enumerate(lines):
        if "Paste the following into your remote machine" in line and i + 1 < len(lines):
            token_str = lines[i + 1].strip()
            break
        if line.strip().startswith('{"access_token"'):
            token_str = line.strip()
            break

    if not token_str:
        start = stdout.find('{"access_token"')
        if start != -1:
            end = stdout.find("}", start)
            if end != -1:
                token_str = stdout[start : end + 1]

    if not token_str:
        print("Error: could not capture OAuth token.")
        print("Stderr:", stderr)
        return

    print(f"Token received! Configuring NAS ({nas_host})...")
    nas_conf_block = (
        f"\n[{remote_name}]\n"
        f"type = drive\n"
        f"scope = drive.readonly\n"
        f"root_folder_id = root\n"
        f"token = {token_str}\n"
        f"email = {email}\n"
    )
    local_tmp_conf = os.path.join(script_dir, "new_remote.conf")
    with open(local_tmp_conf, "w", encoding="utf-8") as f:
        f.write(nas_conf_block)

    target_dir = f"{nas_volume}/Google-Drive"
    ssh_target = f"{nas_user}@{nas_host}"

    subprocess.run([putty_plink, "-ssh", "-batch", "-pw", nas_pass, ssh_target, f"mkdir -p /root/.config/rclone {target_dir}/{email}"], check=True)
    subprocess.run([putty_pscp, "-pw", nas_pass, local_tmp_conf, f"{ssh_target}:/tmp/new_remote.conf"], check=True)

    remote_script = f"""
mkdir -p /root/.config/rclone {target_dir}
cat /tmp/new_remote.conf >> /root/.config/rclone/rclone.conf
cat /tmp/new_remote.conf >> {target_dir}/.rclone.conf
rm -f /tmp/new_remote.conf
chmod 600 /root/.config/rclone/rclone.conf {target_dir}/.rclone.conf
/usr/local/zy-pkgs/bin/rclone --config {target_dir}/.rclone.conf lsd {remote_name}: | head -n 10
"""
    res = subprocess.run([putty_plink, "-ssh", "-batch", "-pw", nas_pass, ssh_target, remote_script], capture_output=True, text=True)
    if os.path.exists(local_tmp_conf):
        os.remove(local_tmp_conf)

    print("\n" + "=" * 75)
    print("  GOOGLE DRIVE LINKED SUCCESSFULLY!")
    print("=" * 75)
    print(f"Account: {email}")
    print(f"NAS folder: {target_dir}/{email}")
    print(f"Windows share: \\\\{nas_host}\\Google-Drive\\{email}")
    print("\nTop-level folders detected:")
    print(res.stdout if res.stdout else "(Empty or no top-level folders)")

    ans = input("\nStart background sync on NAS now? (y/N): ").strip().lower()
    if ans in ("y", "yes", "s", "si"):
        subprocess.run([putty_plink, "-ssh", "-batch", "-pw", nas_pass, ssh_target, "/usr/local/zy-pkgs/bin/sincronizza_gdrive.sh >/dev/null 2>&1 &"])
        print(f"Sync started! Web UI: http://{nas_host}/pkg/gdrive/")


if __name__ == "__main__":
    main()
