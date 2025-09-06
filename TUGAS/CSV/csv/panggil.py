import csv

#baca semua data
with open("keuangan.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    data = list(reader)

print(data)

#tampilkan semua data yang ada di keuangan.csv
print("\n🎶 semua tanggal :")
for row in data:
    print(f"{row['Tanggal']} | {row ['Keterangan']} | {row['Keterangan']} | {row['Jumlah']}")

#mentotal kan seluruh jumlah uang nya

totaluang = sum(int(row['Jumlah'])for row in data)
print(f"\ntotal pengeluaran ulan ini : Rp.{totaluang}")