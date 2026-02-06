import minecraft_launcher_lib as mc
import subprocess
import json
import os
from colorama import Fore, init

init(autoreset=True)

VERSION = "b1.8.1"
ROOT = ".minecraft_beta"
CONFIG = "config.json"

def get_data():
    data = {"username": "Player", "ram": "2048"}
    if os.path.exists(CONFIG):
        with open(CONFIG, "r") as f:
            data = json.load(f)
    
    u = input(f"{Fore.WHITE}Username [{data['username']}]: ") or data['username']
    r = input(f"{Fore.WHITE}RAM (MB) [{data['ram']}]: ") or data['ram']
    
    with open(CONFIG, "w") as f:
        json.dump({"username": u, "ram": r}, f)
    return u, r

print(f"{Fore.MAGENTA}=== Minecraft Beta Launcher ===")

user, ram = get_data()

settings = {
    "username": user,
    "uuid": "9d370fef-9d4f-4a54-b681-0564e590326e",
    "token": "token",
    "jvmArguments": [f"-Xmx{ram}M", f"-Xms{ram}M"]
}

print(f"{Fore.GREEN}[*] Checking files...")
mc.install.install_minecraft_version(VERSION, ROOT)

print(f"{Fore.BLUE}[!] Launching as {Fore.YELLOW}{user}...")
cmd = mc.command.get_minecraft_command(VERSION, ROOT, settings)
subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)