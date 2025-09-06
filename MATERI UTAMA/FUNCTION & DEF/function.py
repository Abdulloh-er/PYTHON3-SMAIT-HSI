# function
print("perbandingan (def) dan lamda\n")

def halo_maniezz(nama):
    print(f"rasa nya gimana kak? {nama}")
    print(f"apa kabar kak? {nama}")

halo_maniezz("naisa")

print("\nperbandingan (def) dan lamda\n")

# ....
halo_manis = lambda nama: print(f"halo kak {nama}")

halo_manis("kira")
halo_manis("amika")
halo_manis("kaila")

print("\n\n\n===============================")

# map()
uang_jajan = [100000, 200000, 250000]
print("uang jajan saya 3pekan terakhir :", uang_jajan)

print("\n\n\n===============================")

# sorted()
urutkan_uang = sorted(uang_jajan)
balik_uang = sorted(uang_jajan, reverse=True)
print("urutan uang :", urutkan_uang)
print("urutan terbalik nya :", balik_uang)

print("\n\n\n===============================")

# filter()
filter_uang_gede = filter(lambda uang: uang > 150000, uang_jajan)
list_uang_gede = list(filter_uang_gede)
print(f"filter uang di atas batas pekanan : {list_uang_gede}")

# materi tgl 19/08/2025
# file handling
print("\n\n\t\t<=================>")

# cari posisi file
file_path = r"C:\Users\DELL\Documents\VSCODE - HSI IDN\file_handling\pesan.txt"

# buka file nya
file_pesan = open(file_path, "r")

# baca file nya
baca_pesan = file_pesan.read()
print(f"isi pesannya : \n{baca_pesan}")

# done
file_pesan.close()
