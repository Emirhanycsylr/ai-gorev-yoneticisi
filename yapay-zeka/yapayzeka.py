from google import genai

client = genai.Client()

soru = ""

onceki_id = None

while soru != "cikis":
    soru = input("Merhaba, ne sormak istersin?: ")

    if soru == "cikis":
        break

    try:
        cevap = client.interactions.create(
            model="gemini-3.1-flash-lite",
            input=soru,
            previous_interaction_id=onceki_id,
            system_instruction="Sen sabırlı bir Python öğretmenisin. Kısa ve sade Türkçe cevap ver. Yıldız işareti kullanma."
        )
        print(cevap.output_text)
        onceki_id = cevap.id

    except Exception as hata:
        print("Bir sorun oluştu:", hata)