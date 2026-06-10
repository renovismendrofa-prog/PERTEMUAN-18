import os

nama_file = "log.txt"

# Cek apakah file log.txt ada
if os.path.exists(nama_file):
    # Jika ada, tampilkan isinya
    with open(nama_file, "r") as f:
        isi = f.read()
    print("Isi file log.txt:")
    print(isi)
else:
    # Jika tidak ada, buat file baru dan tulis pesan
    with open(nama_file, "w") as f:
        f.write("Log dimulai")
    print("File log.txt baru dibuat!")