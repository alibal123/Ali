# Derece Film içerik görevi (@derecefilm)

Bu dosya, derecefilm gönderilerini hazırlayan zamanlanmış Claude görevinin tek geçerli talimatıdır.
Kaynak: Ali'nin 28 Ekim 2026 planı. 10 Ekim ve 23 Ekim tarihli eski planlar buna birleştirildi; eski hâlleri git geçmişinde duruyor.
Ali tamamen otomatik istiyor: onay bekleme, hazırla, zamanla. Sonunda önizlemeyi Ali'ye gönder.

Son durum (17 Aralık 2026): 11–16 Aralık arasında 3 Reels ve 2 Doomsday karuseli çıktı. 17 Aralık'tan sonrası bu dosyadaki yeni düzene göre ilerler.

## GÜNCEL DÜZEN (Ali'nin 11 Aralık kuralı, 17 Aralık'ta işlendi): bu bölüm aşağıdakilerin hepsinin üstündedir
Ali'nin kuralı: haftada 2 karusel. 17 Aralık'ta Ali gün ve saatleri tamamen bize bıraktı ("derecefilm için de hepsini sen belirle ve otomatik olsun"); aşağıdaki takvim verilere göre seçildi. Diğer günler son haftada dünyada en çok etkileşim alan filmler ve gönderiler üzerinden ilerler. Her gönderi TikTok için de hazırlanır; videolar YouTube Shorts ve TikTok biçimine uyarlanır.

**Neden (17 Aralık analizi, son 200 gönderi):**
- Reels medyan puanı 72,5, karusel 14,5. Hesabın en çok tutan 10 gönderisinin hepsi Reels: Four Lions, Shrek the Third, Fantastic Mr. Fox, 964 Pinocchio, Duvara Karşı, Narın Rengi, İstanbul Hatırası, Bir Koyun Polisiyesi, Yeti, They Will Kill You.
- Video medyanı aylara göre: Nisan 62, Mayıs 126, Haziran 135, Temmuz 202, Ağustos 169. Eylül'de düzenli Reels durdu (Eylül 44, Ekim 41) ve Aralık'ta 7,5'e düştü. Erişimi geri getirecek şey düzenli Reels.
- Aralık'taki yeni vizyon aksiyon Reels'leri (The Furious 0, Black Box 6, Your Mother 9) ve Doomsday karuselleri (5 ve 3) tutmadı. Gişe filmi değil, **kült, tuhaf, animasyon, Türk ve sanat filmi** sahneleri tutuyor.
- En iyi karusel kalıbı merak kancası: "Sonunu kimseye anlatamayacağın 5 film" (928 beğeni / 84 yorum), "İzledikten sonra günlerce peşini bırakmayan 5 film" (274/25), "Türk sinemasının sessiz başyapıtları" (108/29).

**Saat ve gün analizi (17 Aralık, son 200 gönderi, her gönderinin puanı kendi ayının medyanına bölündü):**
- Reels: 12:00–14:00 arası 1,2–1,4 kat, 18:00–20:00 arası 0,4–0,7 kat. Günlerden pazartesi 1,8, pazar 1,5, cuma 1,3 kat.
- Karusel: 20:00 1,19 kat, 18:00 1,0 kat, öğlen 0,5–0,8 kat. Günlerden pazar 1,5, cuma 1,3 kat; çarşamba en zayıf (0,8).

**Haftalık takvim (4 Ocak 2027 haftasından itibaren):**
- **Cuma ve pazar 20:00:** karusel (aşağıdaki 1–4. bölümler). Konu merak kancalı liste ya da Türk/kült/animasyon seçkisi; iki karusel art arda aynı kalıbı kullanmasın. Takvim kaydı: `"publish_at": "YYYY-MM-DDT20:00", "platforms": ["instagram", "tiktok"], "tiktok_manual": true`. TikTok'ta aynı slaytlar fotoğraf gönderisi olarak TikTok Studio'da aynı saate zamanlanır.
- **Pazartesi, salı, çarşamba, perşembe, cumartesi 13:00:** Reels. Önce o hafta dünyada konuşulan kült/tuhaf/animasyon/Türk film var mı bak (ör. yeni çıkan ve viral olan); yoksa kanıtlanmış tarzdan seç. Gişe aksiyon filmleri seçme. En güçlü Reels'i pazartesiye koy.
- **Geçiş (zaten planlananlar değişmez; TikTok planlı gönderiyi düzenlemiyor):** 21 ve 23 Aralık karuselleri 18:00'de kalır. 23 Aralık açıklaması "Pazartesi 18:00'de yeni liste geliyor" dediği için 28 Aralık pazartesi 18:00'de karusel var. 1 Ocak cuma Reels 13:00, 3 Ocak pazar karusel 20:00. 24–31 Aralık arası diğer günler Reels 13:00.
- **Reels üretimi:** `python3 tools/reels/make_reel.py --src <film dosyası> --start <sahne> --dur 15-25 --hook "1. satır|2. satır" --id <YYYY-MM-DD>_reels_<kısa-ad> --caption <dosya>`. Gerçek film sahnesi zorunlu; arka plan + hareketli yazı ("slayt gösterisi") yasak. 4K kaynak varsa onu seç.
- **Reels kaynağı:** Ali'nin Mac'teki `~/Downloads/FİLMLER/` klasörü. Mac'e ulaşılamıyorsa o günün Reels'ini `plans/reels_queue.json` kuyruğuna (film, yıl, sahne tarifi, kanca, açıklama) yaz; Mac'e ilk ulaşıldığında kuyruktaki Reels'ler sırayla üretilir ve en yakın boş günlere zamanlanır. Başka sitelerden film indirme.
- **Reels yayını:** Instagram takvim kaydı `"platforms": ["instagram"], "kind": "reels", "tiktok_manual": true, "youtube_note": "YouTube Studio'da Shorts olarak zamanlandı"`. Aynı video TikTok Studio'da ve YouTube Studio'da (Derece kanalı) Shorts olarak aynı saate zamanlanır; takvime `"youtube"` ekleme, yoksa çift yüklenir.
- **Kanca:** 2 satır, satır başına en çok 20 karakter. **Açıklama:** "Film (yıl)" ile başlar, 2–3 kısa paragraf, yoruma çeken tek soruyla biter. Hashtag yok.
- **Ölçüt (7 Ocak 2027):** `python3 scripts/analyze.py` ile 17 Aralık sonrası Reels'lerin ve karusellerin medyan puanı (beğeni + 3 × yorum). Hangisi düşükse ertesi hafta onun konusunu değiştir.

**Değişmez kurallar:** Hesap iş veya kurgu DM'i atmaz. Logo kullanılır, Ali'nin fotoğrafı asla. Spoiler, çıplaklık, ağır şiddet yok. Hiçbir şeyi silme (gönderi, dosya, taslak). Ücretli kredi harcama, satın alma yapma; önce yerel ve ücretsiz araçlar.

## Takvim (eski düzen, GÜNCEL DÜZEN'le çelişirse GÜNCEL DÜZEN geçerli)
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
1. Haftanın bütün filmleri için yazısız kare adreslerini önce topla:
   - TMDB id'sini film adı ve yılıyla WebSearch'te bul.
   - Bulut tarayıcıda `https://www.themoviedb.org/movie/<TMDB-id>/images/backdrops?image_language=xx` sayfasını aç ("No Language" = üstünde yazı olmayan kareler). Sayfadaki `https://image.tmdb.org/t/p/original/<yol>.jpg` bağlantılarını al. Çerez bandında "Reject All" seç.
   - Poster/kolaj/hayran çizimi gibi görünenleri, silah, kan, çıplaklık içerenleri alma. Film başına 3–4 aday yeter.
   - Eski yol (`tmdb-backdrops.yml`, wrathofhobo) 403/429 veriyor, kullanma.
2. **Bütün adresleri tek seferde** `assets/stills/request.json` dosyasına ekle (ad biçimi: `dAA_<film>_<n>`, ör. `d21_game_1`), tek commit ve tek push yap. "Sahne karelerini indir" iş akışı bir kez çalışır. 1–2 dakika sonra `git pull` yap ve kareleri gözle kontrol et.
3. Yazılı backdrop'larda yazısız bölgeyi PIL ile kırp ve `assets/stills/lc_<ad>.jpg` olarak kaydet.
4. Mac açıksa (isteğe bağlı): `~/Downloads/FİLMLER/` altındaki filmlerden ffmpeg ile gerçek kare çıkarabilirsin. Çıplaklık ve şiddet içeren kareleri kullanma.
5. Slaytları bu kapta üretme (Chromium indirilemiyor): tasarım modülünü `tools/haftalik/` altına koy ve push et; "Gönderi görsellerini üret" iş akışı GitHub'da üretip `posts/` altına işler. Sonra `git pull` ile slaytları açıp tek tek bak.

## 3. Metin
- Türkçe, sade ve merak uyandıran bir dil kullan. Kapak başlığı ve açıklamanın ilk cümlesi güçlü bir kanca olsun; akışta yalnızca ilk satır görünür.
- Türkçe metin içinde geçen İngilizce adı `<span lang='en'>…</span>` içine al; yoksa "İ" hatası çıkar.
- Açıklama: kısa paragraflar, hashtag yok. Sonuna yoruma çeken tek bir soru koy, çünkü yorumlar puanda 3 kat sayılır.
- Açıklamanın son satırı bir sonraki gönderiyi duyursun: `Bir sonraki liste <gün> 20:00'de: <tek cümle>` (karuselde) ya da `Yarın 13:00'te yeni sahne geliyor.` (Reels'te). Saat, o gönderinin takvimdeki gerçek saatiyle aynı olmalı.

## 4. Üret, kontrol et, zamanla
1. Bütün gönderileri üret, sonra bütün slaytları **tek iletişim sayfasında** gözle kontrol et: taşan metin, "İ" hatası, yazılı veya yanlış kare, tekrar eden kare. Sorunlu olanları düzeltip yalnız onları yeniden üret.
2. `schedule.json` → `posts` listesine her gün için şunu ekle:
   `{"id": "<id>", "folder": "posts/<id>", "publish_at": "YYYY-MM-DDT20:00", "platforms": ["instagram", "tiktok"], "status": "planned", "kind": "liste", "tiktok_manual": true}`.
   Ardından `history.json`'a kullanılan filmleri ekle.
3. Tek commit at (oturum atıf satırlarıyla), sonra `git pull --rebase && git push` yap. Paylaşım botu `schedule.json`'u güncelliyor olabilir.
4. "Zamanı gelen gönderileri paylaş" iş akışını bir kez `dry_run=1` ile çalıştır. Bu deneme, görsellerin herkese açık adresten okunabildiğini doğrular.
   Yayının kendisi `publish.yml` içindeki zamanlayıcılarla ve akşam görevinin `tetik/ping.txt` push'uyla başlar (13:00 için 09:07, 11:37 ve 12:33 zamanlayıcıları; 20:00 için 15:07, 17:37 ve 19:33 zamanlayıcıları var).

## 5. Ali'ye rapor
- `SendUserMessage` ve `SendUserFile` ile gönder. Raporun başına 2–3 satır yaz: geçen haftanın en iyi ve en kötü gönderisi, bu hafta neyi neden artırdığın.
- Haftanın takvimini (gün · tür · filmler) ve iletişim sayfasını ekle.
- Önceki haftanın durumunu yaz: kaç gönderi `published`, kaçı `failed`. `failed` olanların hatasını ekle.

## Sınırlar
- Instagram API: günde en fazla 100 paylaşım; karusel en fazla 10 görsel ve JPG olmalı.
- TikTok API her paylaşımda kullanıcı onayı istiyor; bu yüzden TikTok ve YouTube Shorts zamanlaması TikTok Studio ve YouTube Studio üzerinden yapılır (Ali 11 Aralık'ta Derece Film paylaşımlarına onay verdi).
- Gizli anahtarlara (IG_TOKEN vb.) dokunma.
