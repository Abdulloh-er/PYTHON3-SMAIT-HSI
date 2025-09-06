# 1. list[] > berurutan, berubah, & duplikat

task_bulanagustus = [
    "Sepatu futsal",  # index1
    "jersey",         # index2
    "celana manset"   # index3
]

print("kebutuhan bulan agustus :", task_bulanagustus)
print("----------------------------" * 4, "\n")

# akses item (spesifik) pake index (0,1,2,3....)
print("\nakhir bulan udah harus punya :", task_bulanagustus[0])
print("bulan ini harus udah ada :", task_bulanagustus[1])
print("pas jersey udah ada harus udah beli :", task_bulanagustus[2])
print("----------------------------" * 4, "\n")

# append() untuk menambah item ke list terakhir
task_bulanagustus.append("kaos kaki")
print("kebutuhan skrg : ", task_bulanagustus)
print("----------------------------" * 4, "\n")

# insert mengubah posisi index
task_bulanagustus.insert(0, "sepatu futsal")
print("\nkebutuhan bulan agustus :", task_bulanagustus)
print("----------------------------" * 4, "\n")

# remove
task_bulanagustus.remove("sepatu futsal")
print("\ntask yg skrg : ", task_bulanagustus)
print("----------------------------" * 4, "\n")

# menggabungkan list++
tambahanbulan_sept = ["baju", "celana olahraga"]
tambahanbulan_okt = ["sempak", "sisir"]

task_seluruhbulan = tambahanbulan_sept + tambahanbulan_okt
print("\ntotal 3 bulan :", task_seluruhbulan)
print("----------------------------" * 4, "\n")

# list multi dimensi (dr.strange)
daftar_game = [
    ["mlbb", "pubg", "minecraft"],
    ["beach buggy", "payback2"],
]
print("daftar game fav :", daftar_game)

# tuple
# ga se interaktif list
ttl = ("tangsel", 10, "oktober", 2009)
print("tanggal lahir saya :", ttl[1])

# bongkar
tempat_lahir, tgl_lahir, bulan_lahir, thn_lahir = ttl
print("tahun lahir :", thn_lahir,"\n")
