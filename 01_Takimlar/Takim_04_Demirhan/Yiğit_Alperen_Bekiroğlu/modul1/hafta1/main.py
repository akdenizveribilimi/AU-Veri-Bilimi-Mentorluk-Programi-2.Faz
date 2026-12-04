"""1. Hafta ödevi: Python temelleri ve öğrenci verileri."""

ogrenciler = [
    {"isim": "Ayşe Yılmaz", "not": 85, "bolum": "Bilgisayar Mühendisliği"},
    {"isim": "Mehmet Demir", "not": 72, "bolum": "Elektrik-Elektronik Mühendisliği"},
    {"isim": "Zeynep Kaya", "not": 91, "bolum": "Bilgisayar Mühendisliği"},
    {"isim": "Ali Çelik", "not": 64, "bolum": "Makine Mühendisliği"},
    {"isim": "Elif Şahin", "not": 78, "bolum": "Elektrik-Elektronik Mühendisliği"},
    {"isim": "Can Aydın", "not": 88, "bolum": "Makine Mühendisliği"},
]


def notun_uzerindeki_ogrenciler(ogrenci_listesi, esik_not):
    """Eşik notun üzerinde not alan öğrencileri döndürür."""
    return [
        ogrenci
        for ogrenci in ogrenci_listesi
        if ogrenci["not"] > esik_not
    ]


def bolum_ortalamasini_hesapla(ogrenci_listesi):
    """Bölümlere göre not ortalamalarını sözlük olarak döndürür."""
    bolum_notlari = {}

    for ogrenci in ogrenci_listesi:
        bolum = ogrenci["bolum"]
        notu = ogrenci["not"]

        if bolum not in bolum_notlari:
            bolum_notlari[bolum] = []

        bolum_notlari[bolum].append(notu)

    return {
        bolum: sum(notlar) / len(notlar)
        for bolum, notlar in bolum_notlari.items()
    }


if __name__ == "__main__":
    esik = 80
    print(f"Notu {esik} üzerindeki öğrenciler:")
    for ogrenci in notun_uzerindeki_ogrenciler(ogrenciler, esik):
        print(f'- {ogrenci["isim"]}: {ogrenci["not"]}')

    print("\nBölümlere göre not ortalamaları:")
    for bolum, ortalama in bolum_ortalamasini_hesapla(ogrenciler).items():
        print(f"{bolum}: {ortalama:.2f}")
