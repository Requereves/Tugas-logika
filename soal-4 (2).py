bil = int(input("Masukkan bilangan: "))

if bil % 3 == 0 and bil % 5 == 0:
    print("Kelipatan 3 dan 5")
elif bil % 3 == 0:
    print("Kelipatan 3")
elif bil % 5 == 0:
    print("Kelipatan 5")
else:
    print("Bukan kelipatan 3 atau 5")
