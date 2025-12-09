import os

# Resimlerin olduğu klasör adı (Python dosyasıyla yan yana olmalı)
klasor_yolu = "resimler"

# Desteklenen uzantılar
uzantilar = (".jpg", ".jpeg", ".png", ".webp")

try:
    # Klasördeki dosyaları listele ve sadece uzantısı uyanları al
    dosyalar = [f for f in os.listdir(klasor_yolu) if f.lower().endswith(uzantilar)]

    print("\n--- Kopyalanacak Kod Başlangıcı ---\n")
    print("const imageList = [")
    for dosya in dosyalar:
        # JavaScript dizisine uygun formatta yazdır
        print(f'    "{klasor_yolu}/{dosya}",')
    print("];")
    print("\n--- Kopyalanacak Kod Bitişi ---\n")

except FileNotFoundError:
    print(f"HATA: '{klasor_yolu}' klasörü bulunamadı. Lütfen dosyanın yanına bu klasörü oluşturun.")
except Exception as e:
    print(f"Beklenmedik bir hata oluştu: {e}")