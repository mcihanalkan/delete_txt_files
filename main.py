import os
import glob




# Klasör yolu
klasor_yolu = r"C:\Users\hp\Downloads\cihansagadonulmez"

# .txt dosyalarını bul
txt_dosyalari = glob.glob(os.path.join(klasor_yolu, "*.txt"))

# Dosyaları sil
for dosya in txt_dosyalari:
    try:
        os.remove(dosya)
        print(f"Silindi: {dosya}")
    except Exception as e:
        print(f"Hata oluştu: {dosya} - {e}")
