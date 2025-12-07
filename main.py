#1-misol
summa = int(input("Xarid summasini kiriting: "))

if summa > 1000000:
    print("20% chegirma bor, tabriklaymiz!")
elif 500000 <= summa <= 1000000:
    print("10% chegirma bor")
elif 100000 <= summa < 500000:
    print("5% chegirma bor")
else:
    print("Chegirma yo‘q")

#2-misol
soat = int(input("Soatni kiriting: "))

if 6 <= soat < 12:
    print("Ertalab, kofe iching!")
elif 12 <= soat < 18:
    print("Tushlik vaqti!")
elif 18 <= soat < 23:
    print("Kechki ovqat va dam olish vaqti")
elif 23 <= soat <= 23 or 0 <= soat < 6:
    print("Uxlash vaqti!")
else:
    print("Noto‘g‘ri soat kiritildi!")

#3-misol
foiz = int(input("Telefon batareyasi foizini kiriting: "))

if foiz > 80:
    print("Batareya yaxshi holatda!")
elif 50 <= foiz <= 80:
    print("Batareya o‘rtacha, ehtiyot bo‘ling")
elif 20 <= foiz < 50:
    print("Batareya kam, zaryad qiling!")
elif 0 <= foiz < 20:
    print("Batareya juda kam, darhol zaryad qiling!")
else:
    print("Noto‘g‘ri foiz kiritildi!")
