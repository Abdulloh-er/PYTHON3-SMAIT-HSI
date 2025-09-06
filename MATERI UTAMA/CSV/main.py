import csv

# nyari alamat csv
csv_alamat_path = r"isi.csv" #ini file nya ada di atas file ini

# buka file nya (baca)
with open(csv_alamat_path, "r") as file_alamat:
    baca_alamat = csv.reader(file_alamat)
    list_alamat = list(baca_alamat)
    print(f"Daftar alamat : \n{list_alamat}")

# tambah row baru
print("\n\nnambahin row di csv")
alamat_baru = [6, "abdul", "tangsel"]
print(f"berhasil menambahkan : {alamat_baru}")

with open(csv_alamat_path, "a", newline="") as file_alamat:
    edit_alamat = csv.writer(file_alamat)
    edit_alamat.writerow(alamat_baru)

# update row csv
print("\n\n\n\n======= materi baru =======")

data_alamat = []
with open(csv_alamat_path, "r") as file_alamat:
    baca_alamat = csv.reader(file_alamat)
    for item_alamat in baca_alamat:
        data_alamat.append(item_alamat)

for item in data_alamat:
    # cek kolom nama (index 1)
    if item[1] == "yulianti":
        print("data di temukan, ganti alamat data sekarang")
        item[2] = "israel"  # ubah kolom alamat
    else:
        print("Bukan data yang di cari")

# hapus data index ke-3
if len(data_alamat) > 3:
    del data_alamat[3]

# tambah data baru lagi
data_baru = [7, "Abdullah", "Bandung"]
data_alamat.append(data_baru)

# tulis ulang seluruh data ke file (supaya update & delete tersimpan)
with open(csv_alamat_path, "w", newline="") as file_alamat:
    edit_alamat = csv.writer(file_alamat)
    edit_alamat.writerows(data_alamat)

# tampilkan data terbaru
print(f"list data alamat (update): {data_alamat}")
