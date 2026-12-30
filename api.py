from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
from database import baglan, tablo_olustur
import json

app = FastAPI()
from dotenv import load_dotenv
load_dotenv()
client = genai.Client()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173",
                   "https://ai-gorev-yoneticisi.vercel.app",
                   ],
    allow_methods=["*"],
    allow_headers=["*"],
)

tablo_olustur()

class YeniGorev(BaseModel):
    ad: str
    kullanici: str = "genel"

class Hedef(BaseModel):
    hedef: str
    kullanici: str = "genel"


@app.get("/")
def ana_sayfa():
    return {"mesaj": "Görev API çalışıyor!"}

@app.get("/gorevler")
def gorevleri_getir(kullanici: str = "genel"):
    conn = baglan()
    satirlar = conn.execute(
        "SELECT id, ad, bitti FROM gorevler WHERE kullanici = ?",
        (kullanici,)
    ).fetchall()
    conn.close()
    return [
        {"id": s["id"], "ad": s["ad"], "bitti": bool(s["bitti"])}
        for s in satirlar
    ]

@app.post("/gorevler")
def gorev_ekle(yeni: YeniGorev):
    conn = baglan()
    imlec = conn.execute(
        "INSERT INTO gorevler (kullanici, ad, bitti) VALUES (?, ?, ?)",
        (yeni.kullanici, yeni.ad, 0)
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
def oneri_al(kullanici: str = "genel"):
    conn = baglan()
    satirlar = conn.execute(
        "SELECT ad FROM gorevler WHERE bitti = 0 AND kullanici = ?",
        (kullanici,)
    ).fetchall()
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

@app.post("/hedef-parcala")
def hedef_parcala(veri: Hedef):
    prompt = (
        f"Şu hedefi gerçekleştirmek için kısa, net ve uygulanabilir 4 alt görev yaz: {veri.hedef}. "
        'Sadece geçerli bir JSON dizisi olarak döndür, başka hiçbir açıklama veya ``` işareti ekleme. '
        'Örnek: ["Görev 1", "Görev 2", "Görev 3", "Görev 4"]'
    )
    try:
        cevap = client.interactions.create(
            model="gemini-3.1-flash-lite",
            input=prompt
        )
        ham_metin = cevap.output_text.strip()
        # Eğer model yine de ```json ... ``` eklerse temizle
        ham_metin = ham_metin.replace("```json", "").replace("```", "").strip()
        alt_gorevler = json.loads(ham_metin)

        conn = baglan()
        eklenenler = []
        for ad in alt_gorevler:
            imlec = conn.execute(
                 "INSERT INTO gorevler (kullanici, ad, bitti) VALUES (?, ?, ?)",
                  (veri.kullanici, str(ad), 0)
                )
            eklenenler.append({"id": imlec.lastrowid, "ad": str(ad), "bitti": False})
        conn.commit()
        conn.close()
        return {"eklenenler": eklenenler}
    except Exception as hata:
        raise HTTPException(status_code=500, detail=f"Hedef parçalanamadı: {hata}")

@app.put("/gorevler/{gorev_id}/duzenle")
def gorev_duzenle(gorev_id : int, yeni: YeniGorev):
    conn = baglan()
    imlec = conn.execute(
        "Update gorevler SET ad = ? WHERE id = ?",
        (yeni.ad, gorev_id)
    )
    conn.commit()
    conn.close()
    if imlec.rowcount == 0:
        raise HTTPException(status_code=404, detail="Görev değiştirelemedi.")
    return {"id": gorev_id, "ad": yeni.ad}