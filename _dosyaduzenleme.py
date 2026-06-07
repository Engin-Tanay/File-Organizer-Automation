import os
import shutil

path = "C:\\Users\\engin\\Desktop\\dosyaduzenle"

klasorler = [
    "metinler",
    "resimler",
    "pdfler",
    "muzikler",
    "videolar",
    "zipler",
    "tablolar",
    "wordler",
    "sunumlar",
    "digerler"
]

dosyaTipleri = {
    ".txt": "metinler",

    ".jpg": "resimler",
    ".png": "resimler",

    ".pdf": "pdfler",

    ".pptx": "sunumlar",
    ".ppt": "sunumlar",

    ".mp3": "muzikler",

    ".mp4": "videolar",

    ".zip": "zipler",

    ".csv": "tablolar",
    ".xlsx": "tablolar",

    ".docx": "wordler",
    ".doc": "wordler"
}

# klasörleri oluştur
for klasor in klasorler:

    klasor_yolu = os.path.join(path, klasor)

    if not os.path.exists(klasor_yolu):
        os.makedirs(klasor_yolu)

# dosyaları düzenle
dosyalar = os.listdir(path)

for dosya in dosyalar:

    dosya_yolu = os.path.join(path, dosya)

    # klasörleri atla
    if os.path.isdir(dosya_yolu):
        continue

    dosya_adi, dosya_uzantisi = os.path.splitext(dosya)

    dosya_uzantisi = dosya_uzantisi.lower()

    if dosya_uzantisi in dosyaTipleri:

        hedef_klasor = os.path.join(
            path,
            dosyaTipleri[dosya_uzantisi]
        )

    else:
        hedef_klasor = os.path.join(path, "digerler")

    shutil.move(
        dosya_yolu,
        os.path.join(hedef_klasor, dosya)
    )

print("Dosyalar başarıyla düzenlendi.")