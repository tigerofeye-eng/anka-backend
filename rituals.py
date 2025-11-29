# rituals.py

from typing import Tuple, Dict
from sahne_engine import PhoenixSahnesi, MirrorSahnesi, MnemonikBossSahnesi

def handle_ritual(cmd: str) -> Tuple[str, Dict]:
    cmd = cmd.strip()

    if cmd == "/phoenix":
        sahne = PhoenixSahnesi()
    elif cmd == "/mirror":
        sahne = MirrorSahnesi()
    elif cmd == "/mnemonic_boss":
        sahne = MnemonikBossSahnesi()
    else:
        # bilinmeyen komutta Phoenix'e düş
        sahne = PhoenixSahnesi()

    text = sahne.oynat()

    meta = {
        "scene": sahne.ad,
        "command": cmd,
    }

    return text, meta