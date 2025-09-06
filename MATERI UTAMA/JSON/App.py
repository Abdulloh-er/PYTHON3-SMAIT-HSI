import requests

print("\t\tAPI - LEARN\n")

#mengubah/menghancurkan url
#dan di ganti.
tangal = input("masukan tanggal :")
kota = input("\nmasukan nama kota :")

#url publik
url = "https://api.aladhan.com/v1/timingsByCity/{tangal}?city={kota}&country=Indonesia&method=5"

respone = requests.get(url)
data_json = respone.json()
print(data_json['data'] ['timings'])

#manggil tanggal nya
tglmasehi = data_json['data'] ['date']

print(f"tanggal hijriyah : {tglmasehi["readable"]}\n")

#manggil 1 per 1
print("\njadwal sholat: \n")
jadwal_sholat = data_json['data'] ['timings']

print(f">> shubuh : {jadwal_sholat['Fajr']}")
print(f"\n>> dzuhur : {jadwal_sholat['Dhuhr']}")
print(f"\n>> asar : {jadwal_sholat['Asr']}")
print(f"\n>> Maghrib : {jadwal_sholat['Maghrib']}")
print(f"\n>> isya : {jadwal_sholat['Isha']}")