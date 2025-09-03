import json
import csv
#materi tgl 6/8/2025
#list and tuple and dictionary
#python data structure

#1. list[] > berurutan, berubah, & duplikat

task_bulanagustus = ["Sepatu futsal"#index1
 , "jersey"#index2
 , "celana manset"#index3
  ]

print("kebutuhan bulan agustus :", task_bulanagustus)

#akses item(spesifik) pake index(0,1,2,3....)
print("\nakhir bulan udah harus punya :",task_bulanagustus[0])
print("bulan ini harus udah ada :",task_bulanagustus[1])
print('pas jersey udah ada harus udah beli :',task_bulanagustus[2])

#append() untuk menanmbah item ke list terakhir
task_bulanagustus.append("kaos kaki")

print("kebutuhan skrg : ",task_bulanagustus)

#insert mengubah posisi index
task_bulanagustus.insert(0, "sepatu futsal")
print("\nkebutuhan bulan agustus :",task_bulanagustus)

#remove
task_bulanagustus.remove("sepatu futsal")
print("\ntask yg skrg : ",task_bulanagustus)

#menggabungkan list++
tambahanbulan_sept = ["baju", "celana olahraga"]
tambahanbulan_okt = ['sempak', 'sisir']

task_seluruhbulan = tambahanbulan_sept + tambahanbulan_okt
print("\ntotal 3 bulan :",task_seluruhbulan)

print("---------------------------")

#list multi dimensi(dr.strange)
daftar_game = [
    ["mlbb" ,"pubg", "minecraft"],
    ["beach buggy", "payback2"],
]
print("daftar game fav :",daftar_game)

#tuple
#ga se interaktif list

ttl = ("tangsel",10 ,"oktober",2009)
print("tanggal lahir saya :",ttl[1])

#bongkar
tempat_lahir, tgl_lahir, bulan_lahir, thn_lahir = ttl
print('tahun lahir :',thn_lahir)

#materi tgl 9/8/25
#dictionary & set

#set{} gak berurutan, dan g bisa duplikat
#dict {key:value} bisa berurutan berdasarkan key, berubah key tidak duplikat


#1. set + len() (penghitung jumlah sebuah variabel)

game_ujang = {'mlbb', 'csgo'}
game_odah = {'nfs', 'valorant'}
game_odah.add("delta")
game_ujang.add("mlbb")
game_ujang.add("valorant")

print("\n\ngame nya ujang :",len(game_ujang),'>>',game_ujang)
print("game nya odah :",len(game_odah),'>>',game_odah)

game_digabung = game_odah.union(game_ujang)#buat ngegabungin 2 set()

print("game keduanya adalah :",game_digabung)

#intersection(nyari persamaan antara 2 set)
game_sama = game_ujang.intersection(game_odah)

#dfference(nyari perbedaan antara 2 set)
game_beda = game_odah.difference(game_ujang)

print("\ngame yang beda :",game_beda)
print("game yang sama :",game_sama)

#dictionary
daftar_anime = {
    "jjk": "gojo satoru",
    "one puch man": "saitama",
    "one piece": "luffy",
    "waifu":{
        "jjk": "sukuna",
        "lebanon": "mia"
    }
}

print("daftar anime: ",daftar_anime)
print("mc di anime one puch man :",daftar_anime["one puch man"])
print("\nehem",daftar_anime["waifu"]["jjk"])


#materi tanggal 13/08/2025
#def
print("\n\n\n")
print("\n\n==========")

#parameter nna
def slamekom(nna):
    print(">>", nna)
    print("============")


slamekom("damn")
slamekom("ksj")
slamekom("nna cyu")


print("\n\n\n===============================")

def jajar_genjang(panjang ,lebar):
    print("p :",panjang)
    print("l :",lebar)
    rumus = panjang * lebar
    print("hasil luas persegi panjang : ",rumus)

jajar_genjang(15,5)

#exam
print("\n\n\n===============================")

def luas_segitiga(alas, tinggi):
    
    print("alas : ",alas)
    print("tinggi : ",tinggi)
    rumusnya = 0.5 * alas * tinggi 
    print("hasil nya : ",rumusnya)

luas_segitiga(10, 10)


#examm2
print("\n\n\n===============================")

def keliling_lingkaran(pi, r):
    print("jari jari :",r)
    print("jari jari :",r)
    rumusssny = 22/7 * r 
    print("hasilnya : ",rumusssny)

keliling_lingkaran(10, 10)

print("\n\n\n===============================")

#materi tanggal 16/08/2025
#function
print("perbandingan (def) dan lamda\n")
def halo_maniezz(nama):
    print(f"rasa nya gimana kak? {nama}")
    print(f"apa kabar kak? {nama}")

halo_maniezz("naisa")

print("\nperbandingan (def) dan lamda\n")
#....
halo_manis = lambda nama : print(f"halo kak {nama}")

halo_manis('kira')
halo_manis('amika')
halo_manis('kaila')

print("\n\n\n===============================")
#map()

uang_jajan = [100000,200000,250000]
print("uang jajan saya 3pekan terakhir : ",uang_jajan)

print("\n\n\n===============================")
#sorted()
urutkan_uang = sorted(uang_jajan)
balik_uang = sorted(uang_jajan, reverse=True)
print("urutan uang : ",urutkan_uang)
print("urutan terbalik nya : ",balik_uang)

print("\n\n\n===============================")
#filter()

filter_uang_gede = filter(lambda uang: uang > 150000, uang_jajan)
list_uang_gede = list(filter_uang_gede)
print(f"filter uang di atas batas pekanan : {list_uang_gede}")


#materi tgl 19/08/2025
#file handling
print("\n\n\t\t<=================>")

#cari posisi file
file_path = r"C:\Users\DELL\Documents\VSCODE - HSI IDN\file_handling\pesan.txt"
#buka file nya
file_pesan = open(file_path, "r")
#baca file nya
baca_pesan = file_pesan.read()
print(f"isi pesannya : \n{baca_pesan}")

#done
file_pesan.close()


#csv
#nyari alamat csv
csv_alamat_path = r"C:\Users\DELL\Documents\VSCODE - HSI IDN\file_handling\alamat.csv"
#buka file nya
with open(csv_alamat_path, "r") as file_alamat:
    baca_alamat = csv.reader(file_alamat)
    list_alamat = list(baca_alamat)
    print(f"Daftar alamat : \n{list_alamat}")


print("\n\nnambahin row di csv")
alamt_baru = [6, "abdul","tangsel"]
print(f"berhasil menambahkan : {alamt_baru}")

with open(csv_alamat_path, "a", newline="") as file_alamat:
    edit_alamat = csv.writer(file_alamat)
    
    edit_alamat.writerow(alamt_baru)
    

#update row csv
#buka filenya > baca filenya >ambil datanya > jadikan list
print("\n\n\n\n======= materi baru =======  ")
#nyari alamat csv
csv_alamat_path = r"C:\Users\DELL\Documents\VSCODE - HSI IDN\file_handling\alamat.csv"

#buka file nya
data_alamat = []
with open(csv_alamat_path, "r") as file_alamat:
    baca_alamat = csv.reader(file_alamat)
    for item_alamat in baca_alamat:
        data_alamat.append(item_alamat)

for item in data_alamat:
    #cek kolom nama(index 1)
    if item[1] == 'yulianti':
        print("data di temukan, ganti alamat data sekarang")
        item[2] = "israel" #kolom alamat

    else:
        print("Bukan data yang di cari")
        

#hapus data index
del data_alamat[3]

data_baru = [7, 'Abdullah', 'Bandung']
with open(csv_alamat_path, "a", newline="") as file_alamat:
     edit_alamat = csv.writer(file_alamat)
    
     edit_alamat.writerow(data_baru)
#ubah data alamat (index 2)
print(f"list data alamat : {data_alamat}")




#materi terakhir bulan agustus sebelum mulai html
#json

#nyari alamat csv
file_json_path = r"C:\Users\DELL\Documents\VSCODE - HSI IDN\challenge.json"

#buka file nya
data_alamat_json = []
with open(file_json_path, "r") as file_json:
    data_json = json.load(file_json)
    print(f"judul file : {data_json['judul']}")
    print(f"jumlahnya :{data_json['jumlah']}")
    print("daftar rukun islam :")
    for item_rukunnya in data_json ['rukunnya']:
        print(item_rukunnya)


#test
print("-" * 50)
print("\ndaftar 3 surat alquran\n")
print("-" * 50)

print("| NO. | NAMA SURAT | ")
print("-" * 50)
for surat in data_json['surat']:
    print(f"| {surat['nomor']} | {surat['nama_surat']} |")





print("\n\t","_" * 50)
#MATERI TERAKHIR DI SEMESTER INI
#OPEN API
#VENV
#PIP
#(DI FILE BELAJAR - API)
