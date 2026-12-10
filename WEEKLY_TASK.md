# Derece Film içerik görevi (@derecefilm)

Bu dosya, derecefilm gönderilerini hazırlayan zamanlanmış Claude görevinin tek geçerli talimatıdır.
Kaynak: Ali'nin 28 Ekim 2026 planı. 10 Ekim ve 23 Ekim tarihli eski planlar buna birleştirildi; eski hâlleri git geçmişinde duruyor.
Ali tamamen otomatik istiyor: onay bekleme, hazırla, zamanla. Sonunda önizlemeyi Ali'ye gönder.

Son durum (10 Aralık 2026): 7–25 Kasım arasında 2 günde bir 18:00'de liste gönderisi çıktı. 25 Kasım'dan sonra `schedule.json`'da kayıt yok.
Ali yeni bir takvim söylemedikçe bu kalıbı sürdür.

## REELS DENEMESİ (10 Aralık 2026 – 7 Ocak 2027): bu bölüm aşağıdakilerin üstündedir
Ali 10 Aralık'ta karusel üretimini durdurup Reels denemesini başlattı. Nedeni: hesabın verisinde Reels, aynı aylarda karuselin 5,7–8,4 katı etkileşim alıyor (Komuta Merkezi belgesi).
- **Sıklık:** haftada 3 Reels; pazartesi, çarşamba ve cuma 18:00. Bu dönemde karusel hazırlama.
- **Üretim:** `python3 tools/reels/make_reel.py --src <film dosyası> --start <sahne> --dur 15-25 --hook "1. satır|2. satır" --id <YYYY-MM-DD>_reels_<kısa-ad> --caption <dosya>`. Araç sahneyi gerçek dikey (9:16) kırpar, kanca yazısını animasyonla ekler, sesi -14 LUFS'e getirir ve `posts/<id>/` altına reel.mp4, cover.jpg ve caption.txt yazar.
- **Kaynak:** Ali'nin Mac'teki `~/Downloads/FİLMLER/` klasörü; Mac'e ulaşılamıyorsa o gün üretme, Ali'ye bildir. 4K kaynak varsa onu seç (1080p kaynakta araç büyütme uyarısı verir).
- **Film ve kanca seçimi:** hesabın en çok tutan Reels'leri kült, tuhaf, animasyon ve Türk filmleri (Four Lions, Shrek, Fantastic Mr. Fox, 964 Pinocchio, Duvara Karşı). Sahne tek başına merak uyandırmalı, spoiler vermemeli; çıplaklık ve ağır şiddet yok. Kanca 2 satır, satır başına en çok 20 karakter.
- **Açıklama:** film adı (yıl) ile başlayan 2–3 kısa paragraf, sonunda yoruma çeken tek soru, hashtag yok.
- **Takvim kaydı:** `{"id", "folder": "posts/<id>", "publish_at": "YYYY-MM-DDT18:00", "platforms": ["instagram"], "status": "planned", "kind": "reels"}`. Yayın betiği `kind: reels` kaydını tek başına Reels olarak paylaşır.
- **Ölçüt (7 Ocak):** `python3 scripts/analyze.py` ile deneme Reels'lerinin medyan puanı (beğeni + 3 × yorum). 60'ın üstündeyse Reels hattı kalıcı olur; altındaysa Ali'ye hesabı dondurma önerisi götürülür.

## Takvim
- **18:00 gönderisi:** hesabın en çok tutan tarzı. Film listeleri, "bunu sevdiysen şunu izle", animasyon, Türk sineması ve ruh hali listeleri olabilir. Her gönderi farklı konu ve türde olsun, art arda aynı format gelmesin. Çok karanlık konular seçme.
- **13:00 gönderisi (Ali açarsa):** yaklaşan veya güncel vizyon filmleri. Kuralları `VIZYON_TASK.md` dosyasında.
- Hangi günler: `schedule.json`'daki son `publish_at` tarihinden sonraki günden başla, önündeki 7 günü planla. Dolu günleri atla.

## 0. Hazırlık (tek seferde yap)
- Depo: `alibal123/Ali`, `main` dalı. Klonla ya da `git pull --rebase` yap.
- Kurulum: `pip install playwright pillow --break-system-packages` ve
  `npm i --prefix tools @fontsource/oswald @fontsource/inter @fontsource/playfair-display @fontsource/courier-prime @fontsource/dm-serif-display`.
  Bu yazı tiplerinin hepsi gerekli; biri eksik olursa başlıklar yedek yazı tipiyle çıkar.
- Analiz: `python3 scripts/analyze.py` çalıştır, sonra `insights/RAPOR.md` ve `insights/strategy.json` dosyalarını oku.
  - Format dağılımı için `strategy.json` içindeki haftalık plana uy. Puanı en düşük formatı bu hafta kullanma.
  - Tema için `top_carousels` ve `top_all` listelerine bak. Şimdiye kadar en çok tutanlar şunlar oldu: merak kancalı listeler ("Sonunu kimseye anlatamayacağın 5 film", karusel rekoru 721 beğeni / 69 yorum), Türk sineması, kült, tuhaf ve animasyon filmler.
- `history.json` dosyasını oku; orada geçen filmleri tekrar seçme.
- Film kaynakları:
  - Mac açıksa Ali'nin izleme listesi: `~/Downloads/DERECE FİLM/İzlenecek Filmler Listesi.pdf`.
  - Mac kapalıysa `history.json` ve kendi bilgine dayan.

## 1. Tasarım
- **Tasarım sistemi:** `tools/week2/pro.py` (kapak mozaik/hero, film/bilgi/eşleştirme slaytları, CTA). Örnekler: `tools/week2/p01.py … p10.py`. Çalıştırma: `python3 tools/week2/run.py pXX`.
- `tools/week2/engine.py` yazıyı otomatik sığdırır. Çıktıda `UYARI` kalmayana kadar metni kısalt.
- Kapak: tam sayfa sahne karesi (`hero`). Başlıkta merak kancası olsun ve kanca her gönderide farklı olsun.
- Kapakta ve her film slaytında yazısız, logosuz gerçek sahne karesi kullan. Bir gönderide aynı kareyi iki kez kullanma; kapak kolajı ile film slaytı aynı filmin farklı karelerini kullansın.
- Her slaytta `assets/logo/` logosu sabit konumda dursun (`logo()`). Slaytta ve açıklamada "derecefilm" yazısı kullanma.
- Kullanma: eğik kart, bant, çıkartma, rastgele daire, `tools/studio.py`, Higgsfield. Ali 12–21 Ekim'de bunlarla yapılan tasarımları beğenmeyip sildirdi.
- Renk: her gönderide farklı vurgu rengi kullan. Tek renkli, birbirinin aynısı gönderiler olmasın.

## 2. Sahne kareleri (toplu yap)
1. Haftanın bütün filmleri için kare adreslerini önce topla:
   - TMDB backdrop'ları: `https://wrathofhobo.duckdns.org/movie/<TMDB-id>` sayfasını WebFetch ile oku. TMDB id'sini film adı ve yılıyla WebSearch'te bul.
   - Diğer yol: otomasyon deposundaki `derecefilm-stills` iş akışı (`derecefilm/stills/request.json`).
2. **Bütün adresleri tek seferde** `assets/stills/request.json` dosyasına ekle (`/original/` adresiyle), tek commit ve tek push yap. "Sahne karelerini indir" iş akışı bir kez çalışır. 1–2 dakika sonra `git pull` yap.
3. Yazılı backdrop'larda yazısız bölgeyi PIL ile kırp ve `assets/stills/lc_<ad>.jpg` olarak kaydet.
4. Mac açıksa (isteğe bağlı): `~/Downloads/FİLMLER/` altındaki filmlerden ffmpeg ile gerçek kare çıkarabilirsin. Çıplaklık ve şiddet içeren kareleri kullanma.

## 3. Metin
- Türkçe, sade ve merak uyandıran bir dil kullan. Kapak başlığı ve açıklamanın ilk cümlesi güçlü bir kanca olsun; akışta yalnızca ilk satır görünür.
- Türkçe metin içinde geçen İngilizce adı `<span lang='en'>…</span>` içine al; yoksa "İ" hatası çıkar.
- Açıklama: kısa paragraflar, hashtag yok. Sonuna yoruma çeken tek bir soru koy, çünkü yorumlar puanda 3 kat sayılır.
- Açıklamanın son satırı bir sonraki gönderiyi duyursun: `Bir sonraki gönderi <gün> 18:00'de: <tek cümle>`. Haftanın son gönderisi: `Yeni haftada da 18:00'de buradayız. Takipte kal.`

## 4. Üret, kontrol et, zamanla
1. Bütün gönderileri üret, sonra bütün slaytları **tek iletişim sayfasında** gözle kontrol et: taşan metin, "İ" hatası, yazılı veya yanlış kare, tekrar eden kare. Sorunlu olanları düzeltip yalnız onları yeniden üret.
2. `schedule.json` → `posts` listesine her gün için şunu ekle:
   `{"id": "<id>", "folder": "posts/<id>", "publish_at": "YYYY-MM-DDT18:00", "platforms": ["instagram"], "status": "planned", "kind": "liste"}`.
   Ardından `history.json`'a kullanılan filmleri ekle.
3. Tek commit at (oturum atıf satırlarıyla), sonra `git pull --rebase && git push` yap. Paylaşım botu `schedule.json`'u güncelliyor olabilir.
4. "Zamanı gelen gönderileri paylaş" iş akışını bir kez `dry_run=1` ile çalıştır. Bu deneme, görsellerin herkese açık adresten okunabildiğini doğrular.
   Yayının kendisi `publish.yml` içindeki zamanlayıcılarla ve 18:00 görevinin `tetik/ping.txt` push'uyla başlar.

## 5. Ali'ye rapor
- `SendUserMessage` ve `SendUserFile` ile gönder. Raporun başına 2–3 satır yaz: geçen haftanın en iyi ve en kötü gönderisi, bu hafta neyi neden artırdığın.
- Haftanın takvimini (gün · tür · filmler) ve iletişim sayfasını ekle.
- Önceki haftanın durumunu yaz: kaç gönderi `published`, kaçı `failed`. `failed` olanların hatasını ekle.

## Sınırlar
- Instagram API: günde en fazla 100 paylaşım; karusel en fazla 10 görsel ve JPG olmalı.
- TikTok bu akışın dışında; TikTok her paylaşımda kullanıcı onayı istiyor.
- Gizli anahtarlara (IG_TOKEN vb.) dokunma.
