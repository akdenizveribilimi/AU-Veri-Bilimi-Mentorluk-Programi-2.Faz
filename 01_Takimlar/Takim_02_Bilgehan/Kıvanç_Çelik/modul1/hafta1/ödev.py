ogrenciler = [
    {"isim": "Azra", "bölüm": "hukuk", "not": 100},
    {"isim": "Ecrin", "bölüm": "veri yönetimi", "not": 100},
    {"isim": "Kıvanç", "bölüm": "yapay zeka ve veri mühendisliği", "not": 98},
    {"isim": "Elif", "bölüm": "bilgisayar programcılığı", "not": 80},
]

def gecenler(liste, gecme):
    return [o for o in liste if o["not"] >= gecme]

def bolum_ortalamalari(liste):
    toplamlar = {}
    for o in liste:
        bolum = o["bölüm"]
        if bolum not in toplamlar:
            toplamlar[bolum] = []
        toplamlar[bolum].append(o["not"])
    return {b: sum(notlar) / len(notlar) for b, notlar in toplamlar.items()}

print(gecenler(ogrenciler, 90))
print(bolum_ortalamalari(ogrenciler))




  