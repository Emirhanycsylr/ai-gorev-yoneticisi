filmler = ["Matrix", "Inception", "Interstellar"]

# 1) Buraya bir film daha ekleyen satırı yaz
filmler.append("Odysse")
# 2) Buraya tüm filmleri yazdıran for döngüsünü yaz
for film in filmler:
    print(film)
# 3) Buraya listede kaç film olduğunu yazdır
print(len(filmler))
print(f"Tüm filmler : {', '.join(filmler)}")
