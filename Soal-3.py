kar = input("Masukkan satu huruf: ")

if not ('a' <= kar.lower() <= 'z'):
    print("Bukan huruf")
elif kar.lower() in ['a', 'i', 'u', 'e', 'o']:
    print("Bukan konsonan")
else:
    print("Konsonan")
