# Haftada 2 karusel düzeni (Ali'nin 10 Aralık 2026 isteği)

- **Gün ve saat:** Pazartesi ve Çarşamba, 18:00 (İstanbul). Instagram + TikTok (TikTok elle, `tiktok_manual: true`).
- **Konu:** Son 7 günde dünyada en çok konuşulan / etkileşim alan filmler. Vizyon haftası büyük bir film varsa
  (ör. 14-16 Aralık 2026: Avengers: Doomsday) iki gönderi o filme ayrılabilir.
- **Diğer günler:** Reels akışı (tools/reels/make_reel.py) devam eder; karusel yalnızca bu iki gündür.

## Her hafta (Perşembe hazırlanır, Ali'ye gösterilir)
1. Trend listesini çıkar (en az 3 kaynak): ABD/dünya gişe hafta sonu sıralaması (Box Office Mojo / The Numbers),
   Letterboxd "Popular this week", Google Trends film aramaları, IMDb MOVIEmeter, fragman/klip izlenmeleri.
   Kendi hesabın: insights/RAPOR.md (hangi format tuttu).
2. İki konu seç: biri haber/merak (kadro, gişe, bilinmeyen gerçekler), biri liste (izleme listesi, "bunu sevdiysen").
   Türk filmi vizyon gönderisine girmez. Spoiler yok. Her bilgi 2 kaynakla doğrulanır.
3. Tasarım: tools/doomsday/gonderi.py yapısını kopyala (tools/haftalik/gonderi.py). Her gönderi farklı yerleşim,
   okunur yazı, logo her gönderide farklı renk/konumda, internet kültürüne uygun başlık. Ali'nin kendi fotoğrafı kullanılmaz.
   Push edince "Gönderi görsellerini üret" akışı GitHub'da slaytları ve 9:16 TikTok sürümlerini üretir.
4. Slaytları ve açıklamaları Ali'ye göster. **Ali onay vermeden schedule.json'a eklenmez** (herkese açık paylaşım).
5. Onaydan sonra schedule.json'a ekle:
   `{"id": "...", "folder": "posts/<id>", "publish_at": "YYYY-MM-DDT18:00", "platforms": ["instagram","tiktok"],
     "status": "planned", "kind": "liste", "tiktok_manual": true}`
   scripts/publish.py zamanı gelince paylaşır.

## Sahne kareleri
- assets/stills/request.json'a {ad: görsel adresi} ekleyip push et: "Sahne karelerini indir" akışı indirir.
- TMDB sitesi Aralık 2026'dan beri GitHub makinelerini engelliyor (tmdb-backdrops akışı 403 veriyor).
  Kareler Mac'ten (ekran görüntüsü / indirilen fragman) ya da elde olan görsellerden alınır.
