# jadwal piket
print("jadwal piket hari ini :\n")
piket = ["1. abdul ", "2. zain", "3. bilal", "4. juna", "5. yunus"]

for orang in piket :
    print(orang) 


# rukun islam
print("\nrukun islam ada 5 :\n")
rukun_islam = ('Syahadat', 'Shalat', 'Zakat', 'Puasa', 'Haji\n')

for angka in range(len(rukun_islam)):
    print(f"{angka + 1}. {rukun_islam[angka]}")


# biografi
biodata = {
    'nama': 'abdulloh',
    'kelas': '10 - c',
    'hafalan_juz': 22
}

for key, value in biodata.items():
    print(f"{key} = {value}")


#done