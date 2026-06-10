nama_file = "data_mahasiswa.txt"

# Baca isi file
with open(nama_file, "r") as f:
    semua_isi = f.readlines()

# Tampilkan dengan nomor urut
print("=== Daftar Mahasiswa ===")
for nomor, nama in enumerate(semua_isi, start=1):
    print(f"{nomor}. {nama.strip()}")