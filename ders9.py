gorevler = [
    {"ad": "spor", "bitti": False},
    {"ad": "ders", "bitti": True}
]

aranan = input("Hangi görev bitti?: ")

for gorev in gorevler:
    if gorev["ad"] == aranan:
        gorev["bitti"] = True

for gorev in gorevler:
    if gorev["bitti"]:
        print("✔", gorev["ad"])
    else:
        print("-", gorev["ad"])