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

## Seslendirme (her videoda zorunlu)
- Kurulum: `pip install --break-system-packages piper-tts==1.9.2`; ses modeli:
  https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-tr_TR-fettah-medium.tar.bz2 (m/ klasörüne aç, depoya ekleme).
- kit/seslendirme.py içindeki L listesini yeni konuya göre yaz: (başlangıç, bitiş, metin). Toplam süreyi (46) videonun süresine çevir.
- Sayıları ve birimleri okunduğu gibi yazıyla yaz (154 N -> "yüz elli dört nyuton"). Her replik kendi sahnesine sığsın; hız 1,15'i geçiyorsa metni kısalt ya da sahneyi uzat.
- Ekrandaki yazı ile söylenen cümle aynı şeyi anlatsın. Müzik konuşmanın altında kalsın:
  `ffmpeg -i video.mp4 -i a.wav -i v.wav -filter_complex "[2]aresample=48000,highpass=f=80,asplit[v][k];[1]volume=0.4[m];[m][k]sidechaincompress=threshold=0.04:ratio=5:attack=15:release=300[d];[d][v]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -ac 2 cikti.mp4`

## Strateji
- Hedef: "günlük hayattaki mekanizma neden böyle çalışır?" sorusunun Türkçe adresi olmak. Sıra: önce izlenme oranı, sonra izlenme, sonra abone.
- Konu seçimi: herkesin elinin değdiği bir nesne + şaşırtan bir soru + tek bir fikir. Soyut konuyu bir nesneye bağla.
- Seri: Ali karakteri her videoda geri gelir ve bir sorunla karşılaşır. Aynı renkler ve yazı tipi kanalı tanıtır.
- İlk 28 gün günde 1 video. Her hafta tek bir şeyi dene (açılış cümlesi, süre ya da konu türü) ve durum.json içine "denemeler" olarak yaz; birden fazla şeyi aynı anda değiştirme.
- Pazartesi: izlenme oranı ve izlenmeye göre en iyi konunun devamını sıraya ekle, en zayıf türü azalt. Az veriyle kesin sonuç çıkarma.
- Günlük sayı, kalite kontrolü aksamıyorsa ve ek videolar ortalamayı düşürmüyorsa artar.
- Yanıltıcı başlık, satın alınmış izlenme/abone, başkasının videosunu kopyalama, toplu yorum yok.
