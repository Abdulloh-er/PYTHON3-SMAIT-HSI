import requests

#ayatnya
url = f"https://api.alquran.cloud/v1/ayah/2:255/quran-simple"
response = requests.get(url)
data_json = response.json()
tugas_arab = data_json['data']

print("ayat kursi bahasa arab")
print(f"{tugas_arab["text"]}")

#terjemhan
terjemah = f"https://api.alquran.cloud/v1/ayah/2:255/en.asad"
response = requests.get(terjemah)
data_jsonn = response.json()
tugas_inggris = data_jsonn['data']

print("\nTERJEMAH EN :")
print(f"{tugas_inggris['text']}")