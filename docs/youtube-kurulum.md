# YouTube Shorts otomatik yükleme kurulumu (Mac, bir kerelik, ~10 dakika)

Reels videoları (posts/<id>/*.mp4, 1080x1920) aynen YouTube Shorts olarak yüklenir. schedule.json'da
gönderinin `platforms` listesine `"youtube"` eklenince, Instagram ile aynı saatte yüklenir.
Üç gizli değer girilmeden YouTube adımı hiç çalışmaz, başka hiçbir şeyi bozmaz.

1. Tarayıcıda console.cloud.google.com'u aç, Derece Film'in YouTube kanalının bağlı olduğu Google hesabıyla gir.
2. Üstten yeni proje oluştur (ad: derecefilm).
3. "APIs & Services > Library" içinde **YouTube Data API v3**'ü bul, **Enable**.
4. "APIs & Services > OAuth consent screen": External seç, uygulama adı Derece Film, kendi e-postan.
   "Test users" kısmına kanalın Google hesabını ekle. (Yayına alma adımına gerek yok.)
5. "APIs & Services > Credentials > Create credentials > OAuth client ID": tür **Desktop app**.
   İndir düğmesiyle JSON dosyasını indir (Downloads'a client_secret_....json olarak iner).
6. Terminal'i aç (Cmd + Boşluk, "Terminal" yaz) ve Ali deposunun klasöründe şunu çalıştır:
   `python3 tools/youtube_yetki.py ~/Downloads/client_secret_*.json`
   Açılan sayfada kanalın hesabını seç, "Devam" de. Terminal'de üç değer yazar.
7. GitHub'da Ali deposu > Settings > Secrets and variables > Actions > New repository secret ile
   üçünü ayrı ayrı ekle: `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`.

Not: Test modundaki Google uygulamalarında yenileme anahtarı 7 günde bir düşebilir. Kalıcı olması için
4. adımdaki ekranda "Publish app" de (Google onayı gerekmez, yalnızca kendi kanalına yüklediğin için uyarı ekranı çıkar).

Gizlilik varsayılanı herkese açık (public). Önce gizli denemek istersen Settings > Variables'a
`YT_PRIVACY = private` ekle.

## TikTok
TikTok uygulaması TikTok'un denetiminden geçene kadar API yalnızca "sadece ben" (SELF_ONLY) paylaşabilir.
Bu yüzden gönderilerde `tiktok_manual: true` var: 9:16 slaytlar posts/<id>/tiktok/ klasöründe hazır durur,
TikTok uygulamasından elle paylaşılır. Denetim geçince `tiktok_manual` kaldırılır ve TIKTOK_PRIVACY
değişkeni PUBLIC_TO_EVERYONE yapılır.
