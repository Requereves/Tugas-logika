
total = float(input("Masukkan total belanja: "))
asesmen = input("Apakah sedang asesmen CLO? (true/false): ").lower() == "true"

if asesmen:
    total_akhir = total * 0.65  # diskon 35%
    print("Mahasiswa sedang asesmen CLO.")
else:
    total_akhir = total
    print("Tidak sedang asesmen CLO.")

print("Total yang harus dibayar:", total_akhir)

