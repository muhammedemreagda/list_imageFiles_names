# 📸 Python to JS: Auto Image Path Lister
### (Web Projeleri İçin Otomatik Resim Yolu Listeleyici)

**[English]**
This is a simple yet powerful Python script designed to automate the tedious task of manually writing file paths for web projects. It scans a specific folder, filters for image files, and prints a ready-to-use **JavaScript array** to the console.

**[Türkçe]**
Bu, web projelerinde dosya yollarını tek tek yazma zahmetini ortadan kaldırmak için tasarlanmış basit ama güçlü bir Python betiğidir. Belirtilen klasörü tarar, resim dosyalarını filtreler ve konsola **kullanıma hazır bir JavaScript dizisi (array)** yazdırır.

---

## 🚀 Features / Özellikler

* **⚡ JavaScript-Ready Output:** Generates output directly formatted as `const imageList = [...]`, ready to be pasted into your `.js` files.
    * *(Doğrudan `.js` dosyalarınıza yapıştırılmaya hazır formatta çıktı verir.)*
* **🎯 Smart Filtering:** Automatically detects `.jpg`, `.jpeg`, `.png`, and `.webp` files.
    * *(Yaygın resim formatlarını otomatik olarak algılar ve sadece bunları listeler.)*
* **📂 Relative Paths:** Keeps the folder structure in the path (e.g., `"resimler/photo.jpg"`).
    * *(Klasör yapısını dosya yolunda korur, böylece linkler kırılmaz.)*
* **🛡️ Error Handling:** Warns you if the target folder is missing.
    * *(Hedef klasör yoksa sizi uyarır.)*

---

## 🛠️ Setup & Usage / Kurulum ve Kullanım

1. Prepare Your Folder (Klasörünüzü Hazırlayın)
Ensure you have a folder named `resimler` in the same directory as the script. Place your images inside it.
*(Script'in yanına `resimler` adında bir klasör açın ve resimlerinizi içine atın.)*

text
{
Project Folder/
│
├── list_images.py    <-- This script (Bu kod)
└── resimler/         <-- Your images (Resimleriniz)
    ├── photo1.jpg
    ├── photo2.png
    └── 
    }

    Run the Script (Betiği Çalıştırın)
2. Open your terminal/command prompt and run: (Terminali açın ve şu komutu çalıştırın:)
{
python list_images.py
}

3. Get the Result (Sonucu Alın)
The script will print the code block to your console. Copy the content between the lines! (Script, kod bloğunu konsola yazdıracaktır. Çizgiler arasındaki kısmı kopyalayın!)

Console Output Example / Konsol Çıktı Örneği:
{
--- Kopyalanacak Kod Başlangıcı ---

const imageList = [
    "resimler/photo1.jpg",
    "resimler/my_vacation.png",
    "resimler/background_image.webp",
];

--- Kopyalanacak Kod Bitişi ---
}

📝 Why use this? / Neden kullanılmalı?
[EN] If you are building a gallery, a game (like "Guess Who?"), or a slider in HTML/JS, manually writing paths like "resimler/img1.jpg", "resimler/img2.jpg"... is tedious and error-prone. This script does it for you in seconds.

[TR] Eğer HTML/JS ile bir galeri, oyun ("Kim Bu?" gibi) veya slider yapıyorsanız; dosya yollarını tek tek "resimler/resim1.jpg", "resimler/resim2.jpg"... şeklinde yazmak zahmetli ve hataya açıktır. Bu araç bunu sizin için saniyeler içinde yapar.
