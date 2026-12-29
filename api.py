from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from database import baglan, tablo_olustur

app = FastAPI()
client = genai.Client()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

tablo_olustur()

class YeniGorev(BaseModel):
    ad: str

@app.get("/")
def ana_sayfa():
    return {"mesaj": "Görev API çalışıyor!"}

@app.get("/gorevler")
def gorevleri_getir():
    conn = baglan()
    satirlar = conn.execute("SELECT id, ad, bitti FROM gorevler").fetchall()
    conn.close()
    return [
        {"id": s["id"], "ad": s["ad"], "bitti": bool(s["bitti"])}
        for s in satirlar
    ]

@app.post("/gorevler")
def gorev_ekle(yeni: YeniGorev):
    conn = baglan()
    imlec = conn.execute(
        "INSERT INTO gorevler (ad, bitti) VALUES (?, ?)",
        (yeni.ad, 0)
    )
    conn.commit()
    yeni_id = imlec.lastrowid
    conn.close()
    return {"id": yeni_id, "ad": yeni.ad, "bitti": False}

@app.put("/gorevler/{gorev_id}")
def gorev_tamamla(gorev_id: int):
    conn = baglan()
    imlec = conn.execute(
        "UPDATE gorevler SET bitti = 1 WHERE id = ?",
        (gorev_id,)
    )
    conn.commit()
    conn.close()
    if imlec.rowcount == 0:
        raise HTTPException(status_code=404, detail="Görev bulunamadı.")
    return {"id": gorev_id, "bitti": True}

@app.delete("/gorevler/{gorev_id}")
def gorev_sil(gorev_id: int):
    conn = baglan()
    imlec = conn.execute(
        "DELETE FROM gorevler WHERE id = ?",
        (gorev_id,)
    )
    conn.commit()
    conn.close()
    if imlec.rowcount == 0:
        raise HTTPException(status_code=404, detail="Görev bulunamadı.")
    return {"mesaj": f"ID {gorev_id} silindi"}

@app.get("/oneri")
def oneri_al():
    conn = baglan()
    satirlar = conn.execute("SELECT ad FROM gorevler WHERE bitti = 0").fetchall()
    conn.close()

    if len(satirlar) == 0:
        return {"oneri": "Bitmemiş görev kalmamış!"}

    metin = ", ".join(s["ad"] for s in satirlar)
    soru = "Şu görevlerden hangisiyle başlamalıyım ve neden: " + metin
    try:
        cevap = client.interactions.create(
            model="gemini-3.1-flash-lite",
            input=soru
        )
        return {"oneri": cevap.output_text}
    except Exception as hata:
        return {"hata": str(hata)}