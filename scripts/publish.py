"""derecefilm otomatik paylaşım: schedule.json'da zamanı gelen gönderileri Instagram'a karusel olarak yayınlar.

GitHub Actions her 15 dakikada bir çalıştırır. Gerekli gizli değişkenler (repo > Settings > Secrets):
  IG_TOKEN   : Instagram uzun ömürlü erişim anahtarı (Instagram Login ile, instagram_business_content_publish izni)
  IG_USER_ID : Instagram hesap kimliği
Görseller herkese açık adresten okunur: https://raw.githubusercontent.com/<repo>/<branch>/<dosya>
"""
import json, os, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

API = "https://graph.instagram.com/v21.0"
TOKEN = os.environ["IG_TOKEN"]
IG_USER = os.environ["IG_USER_ID"]
REPO = os.environ["GITHUB_REPOSITORY"]
BRANCH = os.environ.get("GITHUB_REF_NAME", "main")
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}"
DRY = os.environ.get("DRY_RUN") == "1"
WAIT_AHEAD = timedelta(hours=5, minutes=45)  # GitHub zamanlayıcısı saatlerce susabildiği için: öğleden sonra gelen ilk çalışma 20:00'ye kadar bekler
LATE_LIMIT = timedelta(hours=12)  # gecikse de paylaş (Ali: kaçırılmasın); 12 saati geçerse atla
MAX_TRIES = 6  # hata alan gönderi sonraki çalışmalarda tekrar denenir; 6 denemeden sonra "failed"


def call(method, path, **params):
    params["access_token"] = TOKEN
    data = urllib.parse.urlencode(params).encode()
    if method == "GET":
        req = urllib.request.Request(f"{API}/{path}?{data.decode()}")
    else:
        req = urllib.request.Request(f"{API}/{path}", data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {path}: {e.code} {e.read().decode()[:500]}")


SHA = os.environ.get("GITHUB_SHA", BRANCH)
# Videoları Instagram'ın doğru içerik türüyle (video/mp4) çekebilmesi için jsDelivr üzerinden ver
CDN = f"https://cdn.jsdelivr.net/gh/{REPO}@{SHA}"


def wait_ready(container_id, tries=30):
    for _ in range(tries):
        s = call("GET", container_id, fields="status_code,status").get("status_code")
        if s == "FINISHED":
            return
        if s in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"container {container_id} durumu: {s}")
        time.sleep(5)
    raise RuntimeError(f"container {container_id} zamanında hazır olmadı")


def is_reel(post):
    """Reels gönderisi: kind "reels" ya da klasörde tek bir .mp4 (cover.jpg dışında görsel yok)."""
    if post.get("kind") == "reels":
        return True
    files = [f.lower() for f in os.listdir(post["folder"])]
    vids = [f for f in files if f.endswith(".mp4")]
    imgs = [f for f in files if f.endswith((".jpg", ".jpeg")) and f != "cover.jpg"]
    return len(vids) == 1 and not imgs


def publish_reel(post):
    folder = post["folder"]
    video = sorted(f for f in os.listdir(folder) if f.lower().endswith(".mp4"))[0]
    caption = open(os.path.join(folder, "caption.txt"), encoding="utf-8").read().strip()
    q = urllib.parse.quote(video)
    extra = {}
    if os.path.exists(os.path.join(folder, "cover.jpg")):
        extra["cover_url"] = f"{RAW}/{folder}/cover.jpg"
    print(f"[{post['id']}] Reels: {video}, açıklama {len(caption)} karakter")
    if DRY:
        return "dry-run"
    try:
        c = call("POST", f"{IG_USER}/media", media_type="REELS", video_url=f"{CDN}/{folder}/{q}",
                 caption=caption, share_to_feed="true", **extra)["id"]
        wait_ready(c, tries=90)  # Reels işlenmesi birkaç dakika sürebilir
    except RuntimeError as ex:
        print(f"Reels jsDelivr ile hata verdi ({ex}); GitHub raw adresiyle yeniden deneniyor")
        c = call("POST", f"{IG_USER}/media", media_type="REELS", video_url=f"{RAW}/{folder}/{q}",
                 caption=caption, share_to_feed="true", **extra)["id"]
        wait_ready(c, tries=90)
    return call("POST", f"{IG_USER}/media_publish", creation_id=c)["id"]


def publish_instagram(post):
    if is_reel(post):
        return publish_reel(post)
    folder = post["folder"]
    items = sorted(f for f in os.listdir(folder) if f.lower().endswith((".jpg", ".jpeg", ".mp4")))[:10]
    caption = open(os.path.join(folder, "caption.txt"), encoding="utf-8").read().strip()
    def url_of(f):
        base = CDN if f.lower().endswith(".mp4") else RAW
        return f"{base}/{folder}/{urllib.parse.quote(f)}"
    urls = [url_of(f) for f in items]
    print(f"[{post['id']}] {len(urls)} öğe ({sum(f.endswith('.mp4') for f in items)} video), açıklama {len(caption)} karakter")
    if DRY:
        return "dry-run"
    if len(urls) == 1 and not items[0].endswith(".mp4"):
        c = call("POST", f"{IG_USER}/media", image_url=urls[0], caption=caption)["id"]
    else:
        children = []
        for f, u in zip(items, urls):
            if f.lower().endswith(".mp4"):
                try:
                    cid = call("POST", f"{IG_USER}/media", media_type="VIDEO", video_url=u, is_carousel_item="true")["id"]
                    wait_ready(cid, tries=72)  # video işlenmesi birkaç dakika sürebilir
                except RuntimeError as ex:
                    # jsDelivr yolu hata verdiyse aynı videoyu doğrudan GitHub adresinden dene
                    print(f"video {f} jsDelivr ile hata verdi ({ex}); GitHub raw adresiyle yeniden deneniyor")
                    ru = f"{RAW}/{folder}/{urllib.parse.quote(f)}"
                    cid = call("POST", f"{IG_USER}/media", media_type="VIDEO", video_url=ru, is_carousel_item="true")["id"]
                    wait_ready(cid, tries=72)
            else:
                cid = call("POST", f"{IG_USER}/media", image_url=u, is_carousel_item="true")["id"]
                wait_ready(cid)
            children.append(cid)
        c = call("POST", f"{IG_USER}/media", media_type="CAROUSEL", children=",".join(children), caption=caption)["id"]
    wait_ready(c)
    return call("POST", f"{IG_USER}/media_publish", creation_id=c)["id"]


# ---------------- TikTok (Content Posting API, fotoğraf karuseli) ----------------
TT_ACCESS = os.environ.get("TIKTOK_ACCESS_TOKEN", "")
TT_REFRESH = os.environ.get("TIKTOK_REFRESH_TOKEN", "")
TT_KEY = os.environ.get("TIKTOK_CLIENT_KEY", "")
TT_SECRET = os.environ.get("TIKTOK_CLIENT_SECRET", "")
# TikTok görselleri yalnızca doğrulanmış alan adından çeker: örn. https://medya.ornek.com/Ali  (GitHub Pages özel alan adı)
TT_MEDIA_BASE = os.environ.get("TIKTOK_MEDIA_BASE", "").rstrip("/")
TT_PRIVACY = os.environ.get("TIKTOK_PRIVACY", "SELF_ONLY")  # denetimden geçmemiş uygulama yalnızca SELF_ONLY yapabilir
TT_API = "https://open.tiktokapis.com/v2"


def tt_enabled():
    return bool((TT_ACCESS or TT_REFRESH) and TT_MEDIA_BASE)


def tt_post(path, body, token):
    req = urllib.request.Request(f"{TT_API}/{path}", data=json.dumps(body).encode(), method="POST",
                                 headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"TikTok {path}: {e.code} {e.read().decode()[:400]}")


def tt_token():
    """Erişim anahtarı 24 saat geçerli: yenileme anahtarı varsa her çalışmada yeniler."""
    if TT_REFRESH and TT_KEY and TT_SECRET:
        data = urllib.parse.urlencode({"client_key": TT_KEY, "client_secret": TT_SECRET,
                                       "grant_type": "refresh_token", "refresh_token": TT_REFRESH}).encode()
        req = urllib.request.Request(f"{TT_API}/oauth/token/", data=data, method="POST",
                                     headers={"Content-Type": "application/x-www-form-urlencoded"})
        with urllib.request.urlopen(req, timeout=60) as r:
            tok = json.load(r).get("access_token")
        if tok:
            return tok
    return TT_ACCESS


def publish_tiktok_video(post):
    folder = post["folder"]
    video = sorted(f for f in os.listdir(folder) if f.lower().endswith(".mp4"))[0]
    caption = open(os.path.join(folder, "caption.txt"), encoding="utf-8").read().strip()
    url = f"{TT_MEDIA_BASE}/{folder}/{urllib.parse.quote(video)}"
    print(f"[{post['id']}] TikTok video: {video}, gizlilik {TT_PRIVACY}")
    if DRY:
        return "dry-run"
    body = {"post_info": {"title": caption[:2200], "privacy_level": TT_PRIVACY,
                          "disable_comment": False, "disable_duet": False, "disable_stitch": False},
            "source_info": {"source": "PULL_FROM_URL", "video_url": url}}
    res = tt_post("post/publish/video/init/", body, tt_token())
    err = res.get("error", {})
    if err.get("code") not in (None, "ok"):
        raise RuntimeError(f"TikTok: {err}")
    return res["data"]["publish_id"]


def publish_tiktok(post):
    if is_reel(post):
        return publish_tiktok_video(post)
    folder = post["folder"]
    # posts/<id>/tiktok/ varsa TikTok'a 9:16 (1080x1920) sürümü gider, yoksa Instagram slaytları
    img_dir = os.path.join(folder, "tiktok") if os.path.isdir(os.path.join(folder, "tiktok")) else folder
    items = sorted(f for f in os.listdir(img_dir) if f.lower().endswith((".jpg", ".jpeg")))[:35]
    caption = open(os.path.join(folder, "caption.txt"), encoding="utf-8").read().strip()
    title = " ".join(caption.split())[:90]  # TikTok foto başlığı en çok 90 karakter
    urls = [f"{TT_MEDIA_BASE}/{img_dir}/{urllib.parse.quote(f)}" for f in items]
    print(f"[{post['id']}] TikTok: {len(urls)} görsel, gizlilik {TT_PRIVACY}")
    if DRY:
        return "dry-run"
    token = tt_token()
    body = {"post_info": {"title": title, "description": caption[:4000], "privacy_level": TT_PRIVACY,
                          "disable_comment": False, "auto_add_music": True},
            "source_info": {"source": "PULL_FROM_URL", "photo_cover_index": 0, "photo_images": urls},
            "post_mode": "DIRECT_POST", "media_type": "PHOTO"}
    res = tt_post("post/publish/content/init/", body, token)
    err = res.get("error", {})
    if err.get("code") not in (None, "ok"):
        raise RuntimeError(f"TikTok: {err}")
    return res["data"]["publish_id"]


# ---------------------------------------------------------------- YouTube Shorts
# Gizli değişkenler: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (Google Cloud > YouTube Data API v3, OAuth "Masaüstü uygulaması").
# Kurulum adımları: docs/youtube-kurulum.md. Değişkenler yoksa YouTube adımı sessizce atlanır.
YT_ID = os.environ.get("YT_CLIENT_ID", "")
YT_SECRET = os.environ.get("YT_CLIENT_SECRET", "")
YT_REFRESH = os.environ.get("YT_REFRESH_TOKEN", "")
YT_PRIVACY = os.environ.get("YT_PRIVACY", "public")


def yt_enabled():
    return bool(YT_ID and YT_SECRET and YT_REFRESH)


def yt_token():
    data = urllib.parse.urlencode({"client_id": YT_ID, "client_secret": YT_SECRET,
                                   "refresh_token": YT_REFRESH, "grant_type": "refresh_token"}).encode()
    with urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=data), timeout=60) as r:
        return json.load(r)["access_token"]


def publish_youtube(post):
    """Dikey (9:16) videoyu YouTube Shorts olarak yükler. Başlık: youtube_title.txt ya da açıklamanın ilk satırı."""
    folder = post["folder"]
    videos = sorted(f for f in os.listdir(folder) if f.lower().endswith(".mp4"))
    if not videos:
        raise RuntimeError("YouTube: klasörde .mp4 yok")
    path = os.path.join(folder, videos[0])
    caption = open(os.path.join(folder, "caption.txt"), encoding="utf-8").read().strip()
    tpath = os.path.join(folder, "youtube_title.txt")
    title = open(tpath, encoding="utf-8").read().strip() if os.path.exists(tpath) else caption.splitlines()[0]
    title = title.replace("<", "").replace(">", "")[:90].rstrip()
    if "#shorts" not in title.lower():
        title = f"{title} #Shorts"[:100]
    desc = (caption + "\n\n#Shorts #film #sinema").replace("<", "").replace(">", "")[:4900]
    print(f"[{post['id']}] YouTube Shorts: {videos[0]}, gizlilik {YT_PRIVACY}")
    if DRY:
        return "dry-run"
    token = yt_token()
    meta = {"snippet": {"title": title, "description": desc, "categoryId": "1", "defaultLanguage": "tr"},
            "status": {"privacyStatus": YT_PRIVACY, "selfDeclaredMadeForKids": False}}
    size = os.path.getsize(path)
    init = urllib.request.Request(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        data=json.dumps(meta).encode(), method="POST",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    with urllib.request.urlopen(init, timeout=60) as r:
        upload_url = r.headers["Location"]
    with open(path, "rb") as fh:
        up = urllib.request.Request(upload_url, data=fh.read(), method="PUT",
                                    headers={"Authorization": f"Bearer {token}", "Content-Type": "video/mp4"})
        with urllib.request.urlopen(up, timeout=600) as r:
            return json.load(r)["id"]


def _norm(s):
    return " ".join((s or "").split())


def already_on_instagram(post):
    """Aynı açıklamayla son 3 günde paylaşılmış bir gönderi varsa onun id'sini döndürür (çift paylaşım koruması)."""
    caption = _norm(open(os.path.join(post["folder"], "caption.txt"), encoding="utf-8").read())
    items = call("GET", f"{IG_USER}/media", fields="id,caption,timestamp", limit="20").get("data", [])
    cutoff = datetime.now(ZoneInfo("UTC")) - timedelta(days=3)
    for m in items:
        ts = datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        if ts >= cutoff and _norm(m.get("caption")) == caption:
            return m["id"]
    return None


def refresh_repo():
    """Bekleme sırasında başka bir çalışma durumu güncellemiş olabilir: deponun en güncel halini çek."""
    import subprocess
    r = subprocess.run(["git", "pull", "--rebase", "-q"], capture_output=True, text=True)
    if r.returncode != 0:
        print("git pull uyarısı:", r.stderr.strip()[:300])


def check():
    """Paylaşım yapmadan: anahtar geçerli mi, hesap doğru mu, görseller herkese açık mı?"""
    me = call("GET", "me", fields="user_id,username,account_type")
    print(f"Anahtar geçerli → hesap: @{me.get('username')} ({me.get('account_type')}), id {me.get('user_id')}")
    if str(me.get("user_id")) != str(IG_USER.strip()):
        print(f"UYARI: IG_USER_ID ({IG_USER}) hesapla eşleşmiyor ({me.get('user_id')})")
    sched = json.load(open("schedule.json", encoding="utf-8"))
    for post in sched["posts"]:
        if not os.path.isdir(post["folder"]):
            print(f"[{post['id']}] UYARI klasör yok: {post['folder']}")
            continue
        jpgs = sorted(x for x in os.listdir(post["folder"]) if x.endswith(".jpg"))
        if jpgs:
            u = f"{RAW}/{post['folder']}/{jpgs[0]}"
            with urllib.request.urlopen(urllib.request.Request(u, method="HEAD"), timeout=30) as r:
                print(f"[{post['id']}] {post['publish_at']} → görsel erişilebilir ({r.status}, {r.headers.get('Content-Type')})")
        for v in sorted(x for x in os.listdir(post["folder"]) if x.endswith(".mp4")):
            vu = f"{CDN}/{post['folder']}/{v}"
            try:
                with urllib.request.urlopen(urllib.request.Request(vu, method="HEAD"), timeout=60) as r:
                    print(f"   video {v}: {r.status} {r.headers.get('Content-Type')} {r.headers.get('Content-Length')} bayt")
            except Exception as ex:
                print(f"   UYARI video {v} erişilemedi: {ex}")
    for post in sched["posts"]:
        if post.get("status") == "published":
            found = already_on_instagram(post)
            print(f"[{post['id']}] çift paylaşım koruması: Instagram'da {'BULUNDU ' + found if found else 'bulunamadı'}")
    print("KONTROL TAMAM")


def main():
    if DRY:
        check()
        return
    sched = json.load(open("schedule.json", encoding="utf-8"))
    tz = ZoneInfo(sched.get("timezone", "Europe/Istanbul"))
    now = datetime.now(tz)
    # GitHub zamanlayıcısı gecikebildiği için iş erken başlar; yakında saati gelecek gönderi varsa tam saatine kadar bekle.
    upcoming = [datetime.fromisoformat(p["publish_at"]).replace(tzinfo=tz) for p in sched["posts"]
                if p.get("status") == "planned"]
    overdue = [p for p in sched["posts"] if p.get("status") == "planned" and datetime.fromisoformat(p["publish_at"]).replace(tzinfo=tz) <= now]
    soon = [t for t in upcoming if now < t <= now + WAIT_AHEAD]
    if soon and not overdue:  # gecikmiş gönderi varsa beklemeden önce onu paylaş
        wait = (min(soon) - now).total_seconds()
        print(f"{min(soon):%H:%M} gönderisi için {int(wait)} sn bekleniyor…")
        time.sleep(wait + 5)
        refresh_repo()
        sched = json.load(open("schedule.json", encoding="utf-8"))
        now = datetime.now(tz)
    changed = False
    for post in sched["posts"]:
        if post.get("status") != "planned":
            continue
        at = datetime.fromisoformat(post["publish_at"]).replace(tzinfo=tz)
        if at > now:
            continue
        if now - at > LATE_LIMIT:
            post["status"] = "skipped_late"
            changed = True
            print(f"[{post['id']}] çok gecikti, atlandı")
            continue
        results = post.setdefault("results", {})
        try:
            if "instagram" in post["platforms"] and "instagram" not in results:
                existing = already_on_instagram(post)
                if existing:
                    print(f"[{post['id']}] Instagram'da zaten var ({existing}), tekrar paylaşılmadı")
                    results["instagram"] = existing
                else:
                    results["instagram"] = publish_instagram(post)
            if "tiktok" not in results and tt_enabled() and not post.get("tiktok_manual"):  # Instagram ile aynı saatte, aynı içerik
                try:
                    results["tiktok"] = publish_tiktok(post)
                except Exception as tex:  # TikTok hatası Instagram sonucunu bozmasın
                    post["tiktok_error"] = str(tex)[:400]
                    print(f"[{post['id']}] TikTok HATA: {tex}", file=sys.stderr)
            if "youtube" in post["platforms"] and "youtube" not in results and yt_enabled() and is_reel(post):
                try:
                    results["youtube"] = publish_youtube(post)
                except Exception as yex:  # YouTube hatası Instagram sonucunu bozmasın
                    post["youtube_error"] = str(yex)[:400]
                    print(f"[{post['id']}] YouTube HATA: {yex}", file=sys.stderr)
            post["status"] = "published"
            post.pop("error", None)
            post["published_at"] = now.isoformat(timespec="minutes")
        except Exception as e:
            post["tries"] = post.get("tries", 0) + 1
            post["error"] = str(e)[:500]
            post["status"] = "failed" if post["tries"] >= MAX_TRIES else "planned"
            print(f"[{post['id']}] HATA (deneme {post['tries']}/{MAX_TRIES}): {e}", file=sys.stderr)
        changed = True
    if changed and not DRY:
        json.dump(sched, open("schedule.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    if any(p.get("status") == "failed" for p in sched["posts"]):
        sys.exit(1)


if __name__ == "__main__":
    main()
