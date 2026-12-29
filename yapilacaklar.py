from google import genai

client = genai.Client()

import os
import json

gorevler = []
komut = ""

def listele():
    for gorev in gorevler:
        if gorev["bitti"]:
            print("✔", gorev["ad"])
        else:
            print("-", gorev["ad"])
    

def kaydet():
    with open("gorevler.json", "w", encoding="utf-8") as dosya:
        json.dump(gorevler, dosya, ensure_ascii=False)


def yukle():
    if os.path.exists("gorevler.json"):
        with open("gorevler.json", "r", encoding="utf-8") as dosya:
            gorevler.extend(json.load(dosya))
yukle()

def oneri_al():
    metin = ""
    for gorev in gorevler:
        if not gorev["bitti"]:
            metin = metin + gorev["ad"] + ", "

    if metin == "":
        return "Bitmemiş görev kalmamış!"

    soru = "Şu görevlerden hangisiyle başlamalıyım ve neden: " + metin
    try:
        cevap = client.interactions.create(
            model="gemini-3.1-flash-lite",
            input=soru
        )
        return cevap.output_text
    except Exception as hata:
        return "Yapay zekaya bağlanırken hata oluştu: " + str(hata)
    
while komut != "çıkış":
    komut = input("Komut (ekle / listele / sil / bitti / öneri / çıkış): ")

    if komut == "ekle":
        print("Mevcut gorevler: ")
        listele()
        gorev =input("Ne Yapmak Istiyorsun?: ")
        gorevler.append({"ad": gorev, "bitti": False})
        kaydet()

    elif komut == "sil":
        aranan = input("Hangi görevi silmek istiyorsun?: ")
        bulundu = False

        for gorev in gorevler:
            if gorev["ad"] == aranan:
                gorevler.remove(gorev)
                bulundu = True
                break

        if bulundu:
            listele()
            kaydet()
        else:
            print("Böyle bir görev yok.")

    elif komut == "listele":
        listele()
    elif komut == "bitti":
        aranan = input("Hangi görev bitti?: ")
        bulundu = False
        for gorev in gorevler:
            if gorev["ad"] == aranan:
                bulundu = True
                gorev["bitti"] = True
        if bulundu:
            listele()
            kaydet()
        else:
            print("Böyle bir görev yok.")
            
    elif komut == "öneri":
        metin = ""
        for gorev in gorevler:
            if not gorev["bitti"]:
                metin = metin + gorev["ad"] + ", "

        if metin == "":
            print("Bitmemiş görev kalmamış!")
        else:
            soru = "Şu görevlerden hangisiyle başlamalıyım ve neden: " + metin
            try:
                cevap = client.interactions.create(
                    model="gemini-3.1-flash-lite",
                    input=soru
                )
                print(cevap.output_text)
            except Exception as hata:
                print("Yapay zekaya bağlanırken hata oluştu:", hata)
        
print("Görüşürüz!")