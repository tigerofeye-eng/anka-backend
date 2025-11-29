# fabric.py

from typing import Dict

IMZA = "(Bu cevap, kumaşın ipliklerinden dokundu.)"

def dokuma(layers: Dict[str, str]) -> str:
    surface = layers.get("surface", "")
    intent = layers.get("intent", "")
    root = layers.get("root", "")

    # Basit ama karakterli bir stil:
    return (
        f"'{surface}' cümleni, '{intent}' niyetin ve "
        f"'{root}' kökün içinden okuyorum. {IMZA}"
    )