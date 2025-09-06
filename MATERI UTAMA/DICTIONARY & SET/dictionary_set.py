# dictionary & set

# set{} gak berurutan, dan g bisa duplikat
# dict {key:value} bisa berurutan berdasarkan key, berubah, key tidak duplikat

# 1. set + len() (penghitung jumlah sebuah variabel)
game_ujang = {"mlbb", "csgo"}
game_odah = {"nfs", "valorant"}

game_odah.add("delta")
game_ujang.add("mlbb")
game_ujang.add("valorant")

print("\n\ngame nya ujang :", len(game_ujang), ">>", game_ujang)
print("game nya odah :", len(game_odah), ">>", game_odah)

# buat ngegabungin 2 set()
game_digabung = game_odah.union(game_ujang)
print("game keduanya adalah :", game_digabung)

# intersection (nyari persamaan antara 2 set)
game_sama = game_ujang.intersection(game_odah)

# difference (nyari perbedaan antara 2 set)
game_beda = game_odah.difference(game_ujang)

print("\ngame yang beda :", game_beda)
print("game yang sama :", game_sama)

# dictionary
daftar_anime = {
    "jjk": "gojo satoru",
    "one puch man": "saitama",
    "one piece": "luffy",
    "waifu": {
        "jjk": "sukuna",
        "lebanon": "mia"
    }
}

print("\ndaftar anime:", daftar_anime)
print("mc di anime one puch man:", daftar_anime["one puch man"])
print("\nehem", daftar_anime["waifu"]["jjk"])
