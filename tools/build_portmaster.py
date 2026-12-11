"""Builds the PortMaster package for muOS and other handheld firmwares.

    python tools/build_portmaster.py

Output (in dist/):
    ports/guessword/            -> copy to the SD card's ports folder
    ROMS/Ports/Guess Word.sh    -> copy to the SD card's ROMS/Ports folder
    guessword.zip               -> the same files as one PortMaster-style zip
"""
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PM = ROOT / "portmaster"
DIST = ROOT / "dist"
PORT = "guessword"
LAUNCHER = "Guess Word.sh"

# What the game needs at runtime (tools/, dist/ and Windows files stay out).
GAME_ITEMS = ["main.lua", "conf.lua", "src", "assets"]


def copy_game(dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for item in GAME_ITEMS:
        src = ROOT / item
        if src.is_dir():
            shutil.copytree(src, dest / item)
        else:
            shutil.copy2(src, dest / item)


def write_lf(src: Path, dest: Path) -> None:
    """Copies a text file with LF line endings (CRLF breaks the launcher)."""
    text = src.read_text(encoding="utf-8").replace("\r\n", "\n")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    if DIST.exists():
        shutil.rmtree(DIST)

    port_dir = DIST / "ports" / PORT
    copy_game(port_dir / "gamedata")
    (port_dir / "conf").mkdir(parents=True)
    (port_dir / "conf" / ".keep").write_text("")
    write_lf(PM / "port.json", port_dir / "port.json")
    shutil.copy2(PM / "screenshot.png", port_dir / "screenshot.png")
    shutil.copy2(PM / "gameinfo.xml", port_dir / "gameinfo.xml")
    shutil.copy2(PM / "README.md", port_dir / "README.md")
    if (PM / "licenses").is_dir():
        shutil.copytree(PM / "licenses", port_dir / "licenses")

    launcher = DIST / "ROMS" / "Ports" / LAUNCHER
    write_lf(PM / LAUNCHER, launcher)
    json.loads((port_dir / "port.json").read_text(encoding="utf-8"))  # must stay valid JSON

    # Zip: launcher + port folder at the root. Unix mode 755 on the .sh so it stays executable.
    zip_path = DIST / f"{PORT}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        info = zipfile.ZipInfo(LAUNCHER)
        info.external_attr = (0o100755 << 16)
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, launcher.read_bytes())
        for path in sorted(port_dir.rglob("*")):
            if path.is_file():
                z.write(path, Path(PORT) / path.relative_to(port_dir))

    print(f"Built {zip_path}")
    print(f"  SD card: {DIST / 'ports' / PORT}  ->  /mnt/mmc/ports/{PORT}")
    print(f"  SD card: {launcher}  ->  /mnt/mmc/ROMS/Ports/{LAUNCHER}")


if __name__ == "__main__":
    main()
