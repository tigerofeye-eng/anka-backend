# layers.py

def analyze_layers(text: str) -> dict:
    text_lower = text.lower()

    # surface: direkt metin
    surface = text

    # intent ve root için çok basit kurallar (ileri sürümlerde genişletilir)
    if any(word in text_lower for word in ["sıkıldım", "sıkıcı", "yoruldum", "bıktım"]):
        intent = "duygusal boşaltım"
        root = "yorgunluk / anlam kaybı"
    elif any(word in text_lower for word in ["nasıl", "nedir", "ne demek", "açıkla"]):
        intent = "bilgi arayışı"
        root = "kendini bilme arzusu"
    elif any(word in text_lower for word in ["korku", "korkuyorum", "endişe", "panik"]):
        intent = "güvence arayışı"
        root = "kaygı / güvenlik ihtiyacı"
    else:
        intent = "serbest ifade"
        root = "arayış / keşif"

    return {
        "surface": surface,
        "intent": intent,
        "root": root,
    }