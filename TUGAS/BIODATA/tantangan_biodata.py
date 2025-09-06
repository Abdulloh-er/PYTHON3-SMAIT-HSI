print("\t\t======= MASUKAN BIODATA =======\n")

print("MASUKAN NAMA MU :\n")
nama = input(">> ")

print("\nMASUKAN UMUR MU :\n")
umur = int(input(">> "))

print("\nMASUKAN KELAS MU :\n")
kelas = input(">> ")

print("\nAPA CITA-CITA MU :\n")
cita_cita = input(">> ")

print("\nAPA HOBI MU :\n")
hobi = input(">> ")

print("\nKAMU SUKA BELAJAR KAPAN? :")
print("\n1. MALEM")
print("2. PAGI")
pagiormalem = input("\n>> ")

if pagiormalem == "1":
    hasilpagiormalem = "malem"
elif pagiormalem == "2":
    hasilpagiormalem = "pagi"
else:
    hasilpagiormalem = "tidak diketahui"

# tipe digital
print("\t\t======= TIPE GAYA DIGITAL =======\n")
print("1. Wibu")
print("2. Gamer")
print("3. K-popers")
print("4. Anak konten")
print("5. Anak nongki")
pilihangayadigital = input("\nKAMU YANG MANA? : ")

if pilihangayadigital == "1":
    waifu = input("Waifu/husbando mu siapa? : ")
    tipe = "Wibu keras"
elif pilihangayadigital == "2":
    game_fav = input("Apa game favorit kamu? : ")
    tipe = "Gamer tulen"
elif pilihangayadigital == "3":
    biass = input("Siapa bias kamu? : ")
    tipe = "K-poper"
elif pilihangayadigital == "4":
    platform = input("Apa platform favorit kamu? : ")
    tipe = "Suka ngonten"
elif pilihangayadigital == "5":
    tempat_nongki = input("Biasa nongkrong dimana : ")
    tipe = "Suka nongkrong"
else:
    tipe = "Tidak diketahui"

# soal bonus
print("\n\t\t======== FUN CHECK ========")
print("Temen di samping mu bau gak?")
bauornot = input("y/g : ")

bauu = ""
gakbau = ""
if bauornot == "y":
    bauu = "Bau parah wakk 😸😸"
elif bauornot == "g":
    gakbau = "Tumben banget ya ga bau 😁😁"

# hasil output
print("\n\t\t======== BIODATA ========")
print("NAMA :", nama)
print("UMUR :", umur)
print("TAHUN LAHIR :", 2025 - umur)  # perbaikan
print("KELAS :", kelas)
print("CITA - CITA :", cita_cita)
print("HOBI :", hobi)
print("KAMU SUKA BELAJAR WAKTU :", hasilpagiormalem)

# digital
print("\n\t\t======= GAYA DIGITAL =======\n")
if pilihangayadigital == "1":
    print("KAMU ORANGNYA :", tipe)
    print("WAIFU / HUSBANDO KAMU :", waifu)
elif pilihangayadigital == "2":
    print("KAMU ORANGNYA :", tipe)
    print("GAME FAVORIT KAMU :", game_fav)
elif pilihangayadigital == "3":
    print("KAMU ORANGNYA :", tipe)
    print("BIAS KAMU :", biass)
elif pilihangayadigital == "4":
    print("KAMU ORANGNYA :", tipe)
    print("PLATFORM FAVORIT KAMU :", platform)
elif pilihangayadigital == "5":
    print("KAMU ORANGNYA :", tipe)
    print("TEMPAT NONGKRONG TERBAIK :", tempat_nongki)

# output soal bonus
print("\n\t\t======= FUN CHECK =======\n")
if bauornot == "y":
    print("Temen samping mu bau gak?:\n")
    print(bauu)
elif bauornot == "g":
    print("Temen samping mu bau gak?:\n")
    print(gakbau)
