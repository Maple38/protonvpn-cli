import sys
import os
import json

def find_config_path():
    os_name = sys.platform
    if os_name in ("win32", "win64"):
        drive = os.path.abspath(os.sep)
        vpn_path = os.path.join(drive, r"Program Files\Proton\VPN")
        if not os.path.isdir(vpn_path):
            vpn_path = input("Auto-detect failed, enter the ProtonVPN path, the one with 'ProtonVPN.Launcher.exe':  ")
        versions = [x for x in os.listdir(vpn_root) if x[0] == "v"]
        vpn_path = os.path.join(
            vpn_path, max(versions, key=lambda var: tuple(map(int, x.split("."))))
        )
        return os.path.join(vpn_path, r"ServiceData\ServiceSettings.json")
    return None


def modify_config(path):
    with open(path, "w") as file:
        options = json.loads(file.read())
        tunneled_apps = options["SplitTunnel"]["AppPaths"]
        print(tunneled_apps)


if __name__ == "__main__":
    config_path = find_config_path()
    modify_config(config_path)