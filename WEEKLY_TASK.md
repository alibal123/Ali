# Derece Film içerik görevi (@derecefilm)

Bu dosya zamanlanmış Claude görevinin **tek geçerli** talimatıdır (31 Aralık 2026'da verilerle baştan yazıldı; eski sürümler git geçmişinde).
Ali her şeyi otomatik istiyor: onay bekleme, hazırla, zamanla, sonunda önizleme gönder. Türkçe ve kısa yaz.

## 0. Gerek var mı? (ucuz kontrol)
`schedule.json` içinde bugünden sonraki son `planned` gönderi 5 günden uzaktaysa tek satır yaz ve dur: "Kuyruk <tarih>'e kadar dolu."
Değilse o tarihten sonraki **4 gönderiyi** hazırla.

## 1. Neyi neden paylaşıyoruz
`insights/RAPOR.md` ve `insights/strategy.json` her gün güncellenir (erişim, kaydetme, paylaşım, takip). Önce onları oku. 31 Aralık'ta görülen tablo:
- Gönderilerin getirdiği takibin neredeyse tamamı (yaklaşık 950'nin 900'ü) **film listelerinden** geldi. Haber, vizyon, oyun, gişe filmi, karşılaştırma, veri ve tek film tanıtımı hiç yayılmadı. Bunları yapma.
- Karuseller ya ~1.000 kişide kalıyor ya da on binlere çıkıyor. 29 listenin 5'i tuttu. Hedef her gönderinin tutması değil, kanıtlanmış kalıpla **haftada 4 deneme** yapmak.
- Tutanların ortak yanı: kapakta tek cümlelik merak ya da itiraf, 5 film, çoğu kişinin izlemediği ama adını duyduğu filmler, her filmde tek çarpıcı bilgi. Kaydetme oranı %3 üstü, paylaşım %1,5 üstü.
- Aynı başlık ikinci kez çalışmıyor ("Sonunu anlatma": 88.993 erişim, tekrarı 1.953). Kalıbı koru, cümleyi ve konuyu değiştir.
- Türk sineması listeleri iki kez tuttu. Haftada bir tane olsun, ama açısı hep farklı olsun.
- İlişki/şehir hayatı esprili başlıklar (situationship, ghostlanma, red flag) tutmadı.

**Büyüyen film üreticilerinden dersler** (ayrıntı: `plans/uretici_takip.json`):
- @bymarinamay (205 B, 334 gönderi), @cinesantiaro (27,9 B, 73 gönderi): kendi tasarladıkları karuseller, film karesini baskı dokusu/tek renk ile işliyorlar, konu "duygu ya da durum + film".
- @alierengez (105 B, Türkçe): "günlerce aklından çıkmayacak", "rahatsız edici", "ezber bozan" + sayı + film önerisi. Tutan başlığı bölüm bölüm sürdürüyor.
- Instagram 30 Nisan 2026'dan beri çoğunlukla başkasının içeriğini paylaşan hesabı önerilerden çıkarıyor (son 30 güne bakar). Ham film klibi, sadece filigran ya da altyazı eklemek özgün sayılmaz; yeni bilgi ve kendi tasarımın eklenmiş karusel sayılır.

## 2. Takvim
- **Pazar, salı, perşembe, cumartesi 18:00:** karusel. Takipçilerin en kalabalık olduğu dilim 18:00-21:00 ve en çok tutan üç gönderi de 18:00-20:20 arasında çıktı.
- Dört gönderinin biri Türk sineması, biri tuhaf/kült, ikisi serbest (durum, süre, gerçek hikâye, itiraf, yönetmen bağı...).
- **Reels:** varsayılan olarak yok. Tutan Reels'lerde ortalama izlenme 14-33 sn idi; Aralık'ta kesme kurgulu olanlar 5-7 sn'de kaldı ve 600-900 kişide durdu. Yalnızca şu ikisi birlikte varsa yap: (a) tek kesintisiz, kendi başına anlaşılan bir sahne ya da baştan sona tek hikâye anlatımı, (b) kaynağı resmî fragman/basın görüntüsü ya da telifsiz film. Tam ekran dikey, bulanık arka plan yok. Film indirme sitesi kullanma.
- 48 saat sonra 5.000 erişimi geçen gönderinin konusunu iki hafta içinde yeni bir açıyla sürdür.

## 3. Hazırlık
- Depo: `git clone --depth 1 https://github.com/alibal123/Ali /home/claude/Ali` (varsa `git pull --rebase`). Push gerekiyorsa add_repo ile `push` erişimi al (owner alibal123, repo Ali).
- `history.json` → `films`: oradaki hiçbir filmi tekrar seçme. Hint filmi seçme.
- Yazı tipleri: `cd tools && npm i --silent --no-save @fontsource/oswald @fontsource/anton @fontsource/inter @fontsource/dm-serif-display @fontsource/playfair-display @fontsource/archivo-black @fontsource/bebas-neue @fontsource/fraunces @fontsource/bricolage-grotesque @fontsource/instrument-serif`.
- Güncel bak: WebSearch ile son 2 haftada hangi filmlerin/temaların konuşulduğuna bak; tarayıcıda Instagram açıksa "movies to watch" ve "film onerileri" aramalarından takipçisine göre çok beğeni almış son gönderilere bak. Kopyalama, kalıbı al.

## 4. Kareler
1. TMDB kimliğini bul: `https://www.themoviedb.org/search/movie?query=<ad> y:<yıl>`. Sonra `https://www.themoviedb.org/movie/<id>/images/backdrops?image_language=xx` sayfasından yazısız karelerin `/t/p/original/<yol>.jpg` adreslerini al (tarayıcıyla; olmazsa WebFetch ile dene). Film başına 5-6 aday.
2. Hepsini tek seferde `assets/stills/request.json`'a ekle (`"o27_<film>_<n>": "https://image.tmdb.org/t/p/original/<yol>.jpg"`), tek push. "Sahne karelerini indir" akışı 1-2 dakikada indirir; `git pull --rebase` yap.
3. İletişim sayfası yapıp **gözle bak**. Afiş, kolaj, hayran çizimi, yazılı kare, silah, kan, çıplaklık kullanma. Bir gönderide aynı kareyi iki kez kullanma.

## 5. Tasarım
- Örnek motor: `tools/ocak/gonderi.py` (dört ayrı görsel dil, taşma/çakışma denetimi). Kopyalayıp `tools/<ay>/gonderi.py` yap, `python3` ile burada üret. Chromium yoksa `render-posts.yml`'i `script` girdisiyle çalıştır.
- 1080×1350, kapak + 5 film = 6 görsel. Kapak tam sayfa tek kare, büyük kalın başlık. **Her gönderinin yazı tipi, rengi ve düzeni öncekilerden farklı** olsun; ızgarada yan yana aynı şablon görünmesin.
- Çok sade: kutu, çerçeve, madde işareti, numaralı paragraf, eğik kart, bant, çıkartma yok. Gönderi içinde tek başlık boyu. Yazı yüze binmesin, okunaklı olsun, tek kelimelik satır sonu kalmasın.
- Her film görselinde: ad, yönetmen ve yıl, en çok üç satırlık tek çarpıcı bilgi. Spoiler yok. Türkçe büyük harfte İ/ı doğru olsun.
- Küçük logo (`assets/logo/`), rengi gönderiye göre. "derecefilm" yazısı ve Ali'nin fotoğrafı kullanılmaz.
- Üretimden sonra bütün görselleri gözle kontrol et; bir sinema sayfasının tasarımcısı bunu yayınlar mıydı? Değilse düzelt.

## 6. Metin
- Her ödül, süre, tarih ve "gerçek hikâye" bilgisi en az **iki kaynakta** geçmeli. Emin değilsen yazma.
- Açıklama: ilk satır kancayı sürdürür (film adlarıyla başlama), sonra filmler alt alta (yıl), sonra kaydetmeye ya da birine göndermeye yönelten tek cümle. **Sonda soru sorma.** En çok 3 etiket. Kaynak varsa tek satır.
- `tiktok_title.txt`: en çok 90 karakter.

## 7. Zamanla
1. `schedule.json` → `posts`: `{"id","folder":"posts/<id>","publish_at":"YYYY-MM-DDT18:00","platforms":["instagram","tiktok"],"status":"planned","kind":"liste","tiktok_manual":true}`. Kimlik: `YYYY-MM-DD_liste_<kısa-ad>`.
2. `history.json` → `films` listesine kullanılan filmleri ekle.
3. Tek commit, `git pull --rebase`, `git push origin HEAD:main`. Bot da schedule.json yazıyor; çakışırsa botun yazdığı durumları koru.
4. Yayını GitHub kendi yapar (`publish.yml`, içindeki nöbet işi gönderi saatine kadar bekler). Akşam görevi 18:14'te kontrol eder.
5. Mac'teki Chrome'da TikTok Studio oturumu açıksa aynı görselleri aynı saate zamanla; değilse atla ve raporda tek satır söyle.
   - Önce `schedule.json` içinde `tiktok_zamanlandi: true` olmayan gönderileri bul ve TikTok Studio > Gönderiler listesine bak; listede olanı tekrar yükleme.
   - Etiketleri tek tek yaz, her birinde açılan listeden birebir aynı etiketi seç; üçü de gerçek etikete dönüşmeden zamanlama.
   - Tarih, saat (18:00) ve "Herkes" ekranda doğrulanınca "Planla"ya bas; listede göründükten sonra o gönderiye `"tiktok_zamanlandi": true` ekleyip gönder.

## 8. Rapor
Önce 2-3 satır: geçen haftanın en iyi ve en kötü gönderisi (erişim, kaydetme, takip) ve bu hafta neyi neden değiştirdiğin. Sonra takvim ve bütün görsellerin iletişim sayfası (SendUserFile). `plans/uretici_takip.json`'daki takipçi sayılarını tarayıcı varsa güncelle.

## Değişmez kurallar
Hesaptan iş/kurgu DM'i atılmaz. Hiçbir gönderi ya da dosya silinmez. Ücretli kredi harcanmaz, satın alma yapılmaz. Gizli anahtarlara (IG_TOKEN vb.) dokunulmaz.
