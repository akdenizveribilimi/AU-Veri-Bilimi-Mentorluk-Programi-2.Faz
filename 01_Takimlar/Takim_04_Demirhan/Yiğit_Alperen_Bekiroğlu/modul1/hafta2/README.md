# PR #2 - Titanic Veri Analizi (Pandas)

## Proje amacı
Kaggle Titanic eğitim verisini Pandas ile okuyup `info()` ve `describe()` ile incelemek, eksik değerleri gerekçeli biçimde ele almak ve `groupby` analizi yapmak.

## Klasör yapısı
```text
Titanic_PR2/
├── data/
│   └── train.csv
├── outputs/
│   ├── missing_values_before.csv
│   ├── train_cleaned.csv
│   ├── survival_by_sex.csv
│   └── survival_by_class_and_sex.csv
├── analysis.py
├── Titanic_PR2_Analysis.ipynb
├── requirements.txt
└── README.md
```

## Çalıştırma
Python 3.9 veya üzeri önerilir. Proje klasöründe terminal açın:

```bash
pip install -r requirements.txt
python analysis.py
```

Alternatif olarak `Titanic_PR2_Analysis.ipynb` dosyasını Jupyter Notebook veya VS Code ile açıp hücreleri sırayla çalıştırabilirsiniz. Veri dosyası proje içinde bulunduğu için ayrıca indirme gerekmez.

## Eksik veri kararları
- `Age`: `Pclass` ve `Sex` gruplarının medyanı ile dolduruldu. Gruplama, yaş dağılımındaki olası farklılıkları korumaya yardımcı olur. Medyan uç değerlerden ortalamaya göre daha az etkilenir. Grup medyanı bulunamazsa genel medyan kullanılır.
- `Embarked`: İki eksik kayıt en sık görülen kategori (mod) ile dolduruldu. Değişken kategorik olduğu için ortalama uygun değildir.
- `Cabin`: 891 kaydın 687'sinde (yaklaşık %77,1) eksik olduğu için bu başlangıç analizinde sütun çıkarıldı. Bu tercih, kabin değişkeninin her analizde gereksiz olduğu anlamına gelmez.

## Groupby analizi
Cinsiyete göre yolcu sayısı ve hayatta kalma oranı hesaplandı. Ek olarak `Pclass` ve `Sex` kırılımında oranlar incelendi. `Survived` 0/1 değerlerinden oluştuğu için ortalaması hayatta kalma oranını verir.

## Kontrol sorusu
**Eksik bir değeri ortalama ile doldurmak ne zaman yanıltıcı olabilir?**

Ortalama uç değerlerden etkilenebilir. Dağılım çarpıksa veya veri farklı alt gruplardan oluşuyorsa genel ortalama her grup için temsil edici olmayabilir. Titanic verisinde yaş, bilet sınıfı ve cinsiyete göre değişebilir. Eksik yaşları tek bir genel ortalamayla doldurmak gruplar arasındaki farkları azaltabilir. Bu nedenle medyan veya grup bazlı medyan gibi yöntemler değerlendirilebilir.

## Veri kaynağı
- Kaggle yarışma sayfası: https://www.kaggle.com/competitions/titanic/data
- Açık veri dosyası aynası: https://github.com/kaggle-crew/titanic/blob/master/data/train.csv

Veri, Kaggle'ın Titanic yarışmasında kullanılan 891 satırlık eğitim setidir. Kaggle sayfasındaki yarışma kuralları ve veri kullanım koşulları geçerlidir.
