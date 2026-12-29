import  random

sayi = random.randint(1, 50)
tahmin = 0
hak = 5

while tahmin != sayi and hak > 0:
    tahmin = int(input("Tahminin : "))
    hak = hak - 1
    print(f"Kalan hakkın: {hak}")

    if tahmin < sayi:
        print("Daha büyük bir sayı gir.")
    elif tahmin > sayi:
        print("Daha küçük bir sayı gir.")

if tahmin == sayi:
    print(f"Tebrikler doğru bildin! Sayı: {sayi}")
else:
    print(f"Tahmin hakkını kaybettin. Sayı: {sayi}")
