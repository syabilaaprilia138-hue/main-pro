
anggota = []
total_iuran = 0

print("=== PROGRAM IURAN ANGGOTA ===")

jumlah = int(input("Masukkan jumlah anggota: "))
iuran = int(input("Masukkan nominal iuran: Rp "))

for i in range(jumlah):
    print("\nAnggota ke-", i + 1)
    nama = input("Nama anggota: ")
    bayar = input("Sudah membayar? (ya/tidak): ")

    if bayar.lower() == "ya":
        status = "Lunas"
        total_iuran += iuran
    else:
        status = "Belum lunas"

    anggota.append([nama, status])

print("\n=== LAPORAN IURAN ===")

for data in anggota:
    print(data[0], "-", data[1])

print("\nTotal uang terkumpul: Rp", total_iuran)
print("Total anggota:", jumlah)
print("Sisa tagihan: Rp", (jumlah * iuran) - total_iuran)
