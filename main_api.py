# main_api.py

from fastapi import FastAPI
from pydantic import BaseModel

from layers import analyze_layers
from fabric import dokuma
from rituals import handle_ritual

app = FastAPI(
    title="Anka AI Ritüel API",
    description="Anka AI'nin ritüel tabanlı sohbet beyninin hafif backend'i.",
    version="0.1.0",
)

class AnkaRequest(BaseModel):
    user_input: str

@app.post("/rituel")
def rituel_cagir(req: AnkaRequest):
    text = req.user_input.strip()

    # Komut mu, normal cümle mi?
    if text.startswith("/"):
        response_text, meta = handle_ritual(text)
        return {
            "type": "rituel",
            "response": response_text,
            "meta": meta,
        }
    else:
        layers = analyze_layers(text)
        yanki = dokuma(layers)
        return {
            "type": "yanki",
            "response": yanki,
            "layers": layers,
        }

@app.get("/")
def root():
    return {"message": "Anka AI Ritüel API çalışıyor.", "hint": "POST /rituel"}