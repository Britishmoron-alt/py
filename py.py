#!/usr/bin/env python3
import os
import subprocess
import sys

# Base directory where games/ROMs are stored
BASE_DIR = os.path.expanduser("~/games")

# Mapping file extensions to launch commands
EMULATORS = {
    ".sfc": "snes9x",
    ".smc": "snes9x",
    ".nes": "fceux",
    ".gen": "genesis_plus_gx",
    ".iso": "pcsxr",
    ".cue": "pcsxr",
    ".exe": "wine",       # DOS/Windows EXE
    ".bat": "dosbox",     # DOS batch files
    ".apk": "waydroid"    # Android APK
}

# Clear the screen
os.system("clear")

print("=== Universal Pi Emulator Launcher ===\n")

# List available files by extension
all_games = []

for root, dirs, files in os.walk(BASE_DIR):
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        if ext in EMULATORS:
            all_games.append(os.path.join(root, f))

if not all_games:
    print("No supported games found in ~/games/")
    sys.exit(0)

# Show menu
for i, game_path in enumerate(all_games):
    game_name = os.path.relpath(game_path, BASE_DIR)
    print(f"{i+1}) {game_name}")

print("\nSelect a game to launch (q to quit): ", end="")
choice = input().strip()

if choice.lower() == "q":
    sys.exit(0)

try:
    choice_idx = int(choice) - 1
    selected_game = all_games[choice_idx]
except:
    print("Invalid selection.")
    sys.exit(1)

# Determine emulator
ext = os.path.splitext(selected_game)[1].lower()
emulator_cmd = EMULATORS.get(ext)

if emulator_cmd is None:
    print("No emulator found for this file type.")
    sys.exit(1)

# Special handling for Waydroid APKs
if ext == ".apk":
    print(f"Installing and launching APK via Waydroid: {selected_game}")
    subprocess.run(["waydroid", "session", "start"])
    subprocess.run(["waydroid", "app", "install", selected_game])
else:
    print(f"Launching {selected_game} with {emulator_cmd}...")
    subprocess.run([emulator_cmd, selected_game])
