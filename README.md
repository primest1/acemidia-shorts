# Acemidia Shorts
Mekanik nişinde Türkçe Shorts üretim deposu. Kanal: Acemidia, UCThozUIf_3Jl1l6mdypPY2g

## Biçim
- 1080x1920, 30 fps, 30-60 saniye, H.264 + AAC, Türkçe.
- Her videoda üç tarz bir arada: hareketli yazı ve şekiller, çizimli mini hikâye, grafik ve sayılar.
- İlk 2 saniyede soru ya da çelişki; sonda tek cümlelik ders. Ekranda aynı anda en fazla 3 kısa satır yazı.
- Yazılar x 70-950, y 220-1580 arasında. Yazı tipleri Archivo Black ve Fira Sans. Renkler ornek-vites.html içindeki P paleti.
- Müzik ve efektler kodla üretilir (kit/ornek-ses.py); hazır müzik, marka, logo, bilinen karakter, gerçek kişi yok.

## Üretim
1. kit/ornek-vites.html örneğinden yeni konu için YENİ sahneler yaz; draw(t) deterministik olmalı. S (sahne başlangıçları) ve END değerlerini değiştir. render.py içindeki html yolunu yeni dosyaya çevir.
2. `python3 render.py s 3.8 8 ...` ile kareler al ve bak: çakışma, taşma, kırpılma, Türkçe harfler.
3. `python3 render.py 0 0 N/2` ve `python3 render.py 1 N/2 N` komutlarını paralel çalıştır (N = kare sayısı), concat ile -c copy birleştir, sesi loudnorm=I=-14:TP=-1.5 ile ekle.
4. videos/ altına ASCII adla koy (mekanik-shorts-KONU.mp4).
