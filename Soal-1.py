# mahasiswa= int(input("Masukan Jumlah Mahasiswa = "))

# mobil= (mahasiswa // 7 ) +1
# sisa= mahasiswa & 7

# print("Maka jumlah mobil yang diperlukan = ", mobil)
# print(mahasiswa // 7,"mobil penuh dan", "1 mobil berisi ", mahasiswa % 7)

# print(f"Jumlah mahasiswa {mahasiswa}")

N = int(input("Masukkan jumlah mahasiswa: "))
kapasitas = 7

penuh = N // kapasitas   # banyak mobil penuh
sisa = N % kapasitas     # sisa mahasiswa di mobil terakhir

if sisa == 0:
    mobil = penuh
    print("Jumlah mobil yang diperlukan:", mobil)
    print(f"Penjelasan: {mobil} mobil penuh tanpa sisa penumpang.")
elif penuh == 0:
    mobil = 1
    print("Jumlah mobil yang diperlukan:", mobil)
    kosong = kapasitas - sisa
    print(f"Penjelasan: 1 mobil dengan {kosong} bangku kosong.")
else:
    mobil = penuh + 1
    print("Jumlah mobil yang diperlukan:", mobil)
    print(f"{penuh} mobil penuh dan 1 mobil berisi {sisa} orang.")