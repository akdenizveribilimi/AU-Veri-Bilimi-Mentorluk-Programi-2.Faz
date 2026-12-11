"""Titanic PR #2 - Pandas ile veri inceleme ve eksik değer analizi."""
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "train.csv"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# 1. Veriyi oku ve ilk kontrolleri yap.
df = pd.read_csv(DATA_PATH)
print("İlk 5 satır:")
print(df.head())
print("\nVeri seti bilgisi:")
df.info()
print("\nSayısal değişkenlerin özeti:")
print(df.describe())

# 2. Eksik değerleri say ve oranlarını hesapla.
missing_summary = pd.DataFrame({
    "Eksik_Deger_Sayisi": df.isna().sum(),
    "Eksik_Oran_%": (df.isna().mean() * 100).round(2)
})
missing_summary = missing_summary[missing_summary["Eksik_Deger_Sayisi"] > 0]
missing_summary = missing_summary.sort_values("Eksik_Deger_Sayisi", ascending=False)
print("\nEksik değer özeti:")
print(missing_summary)
missing_summary.to_csv(OUTPUT_DIR / "missing_values_before.csv", encoding="utf-8-sig")

# 3. Eksik değerleri gerekçeli biçimde ele al.
clean = df.copy()
# Yaş, bilet sınıfı ve cinsiyete göre farklılaşabileceği için bu grupların
# medyanıyla doldurulur. Bir grupta medyan üretilemezse genel medyan kullanılır.
age_group_median = clean.groupby(["Pclass", "Sex"])["Age"].transform("median")
clean["Age"] = clean["Age"].fillna(age_group_median)
clean["Age"] = clean["Age"].fillna(clean["Age"].median())

# Embarked sütununda yalnızca iki eksik kayıt olduğu için en sık limanla doldurulur.
clean["Embarked"] = clean["Embarked"].fillna(clean["Embarked"].mode()[0])

# Cabin sütununda eksiklik oranı çok yüksek (~%77). Bu başlangıç analizinde
# sütunu silmek, çok sayıda yapay değer üretmekten daha uygundur.
clean = clean.drop(columns=["Cabin"])

print("\nTemizleme sonrası eksik değer sayıları:")
print(clean.isna().sum())
clean.to_csv(OUTPUT_DIR / "train_cleaned.csv", index=False)

# 4. Groupby: cinsiyete göre yolcu sayısı ve hayatta kalma oranı.
survival_by_sex = (
    df.groupby("Sex")["Survived"]
      .agg(Passenger_Count="count", Survival_Rate="mean")
      .reset_index()
)
survival_by_sex["Survival_Rate_%"] = (survival_by_sex["Survival_Rate"] * 100).round(2)
survival_by_sex = survival_by_sex.drop(columns="Survival_Rate")
print("\nCinsiyete göre hayatta kalma:")
print(survival_by_sex)
survival_by_sex.to_csv(OUTPUT_DIR / "survival_by_sex.csv", index=False, encoding="utf-8-sig")

# Ek inceleme: bilet sınıfı ve cinsiyet kırılımında hayatta kalma oranı.
survival_by_class_sex = (
    df.groupby(["Pclass", "Sex"])["Survived"]
      .mean()
      .reset_index(name="Survival_Rate")
)
survival_by_class_sex["Survival_Rate_%"] = (survival_by_class_sex["Survival_Rate"] * 100).round(2)
survival_by_class_sex = survival_by_class_sex.drop(columns="Survival_Rate")
print("\nBilet sınıfı ve cinsiyete göre hayatta kalma:")
print(survival_by_class_sex)
survival_by_class_sex.to_csv(OUTPUT_DIR / "survival_by_class_and_sex.csv", index=False, encoding="utf-8-sig")

print("\nAnaliz tamamlandı. Çıktılar outputs klasörüne kaydedildi.")
