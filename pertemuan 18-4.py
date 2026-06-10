import os
import shutil

nama_folder = "arsip"
nama_file = "data_mahasiswa.txt"

# a. Buat folder arsip jika belum ada
if not os.path.exists(nama_folder):
    os.makedirs(nama_folder)
    print(f"Folder {nama_folder} berhasil dibuat!")
else:
    print(f"Folder {nama_folder} sudah ada!")

# b. Pindahkan file ke folder arsip
if os.path.exists(nama_file):
    sumber = nama_file
    tujuan = os.path.join(nama_folder, nama_file)
    shutil.move(sumber, tujuan)
    print(f"File {nama_file} berhasil dipindahkan ke folder {nama_folder}!")
else:
    print(f"File {nama_file} tidak ditemukan!")