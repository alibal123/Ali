"""Hesabın son gönderilerini ve erişim ölçümlerini toplar.

insights/media.json   : son 200 gönderi (beğeni, yorum) + son DETAIL_DAYS günün gönderilerinde erişim, izlenme, kaydetme, paylaşım
insights/account.json : günlük takipçi geçmişi + son 28 günde takipçi / takipçi olmayan erişimi
Erişim ölçümleri için anahtarda instagram_business_manage_insights izni gerekir. İzin yoksa betik durmaz:
eski ölçümleri korur ve account.json'a "insights_izni": false yazar.
"""
import json, os, sys, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

API = "https://graph.instagram.com/v25.0"
TOKEN = os.environ["IG_TOKEN"]
LIMIT = int(os.environ.get("MAX_MEDIA", "200"))
DETAIL_DAYS = int(os.environ.get("DETAIL_DAYS", "45"))


def get(url):
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} {e.read().decode()[:300]}")


def api(path, **p):
    p["access_token"] = TOKEN
    return get(f"{API}/{path}?" + urllib.parse.urlencode(p))


def metrics(media):
    """Tek gönderinin ölçümleri. Desteklenmeyen bir ölçüm bütün isteği bozduğu için gerekirse tek tek sorulur."""
    reel = media.get("media_product_type") == "REELS"
    names = ["reach", "views", "saved", "shares", "total_interactions"]
    names += ["ig_reels_avg_watch_time"] if reel else ["follows", "profile_visits"]

    def ask(ns):
        data = api(f"{media['id']}/insights", metric=",".join(ns)).get("data", [])
        return {d["name"]: d["values"][0]["value"] for d in data if d.get("values")}
    try:
        return ask(names)
    except RuntimeError as e:
        if "permission" in str(e).lower() or '"code":10' in str(e):
            raise PermissionError(str(e))
    out = {}
    for n in names:
        try:
            out.update(ask([n]))
        except RuntimeError:
            pass
    return out


def main():
    os.makedirs("insights", exist_ok=True)
    now = datetime.now(timezone.utc)
    me = api("me", fields="username,followers_count,follows_count,media_count")
    items, url = [], f"{API}/me/media?" + urllib.parse.urlencode({
        "fields": "id,caption,media_type,media_product_type,timestamp,like_count,comments_count,permalink",
        "limit": "50", "access_token": TOKEN})
    while url and len(items) < LIMIT:
        page = get(url)
        items += page.get("data", [])
        url = page.get("paging", {}).get("next")
    items = items[:LIMIT]

    old = {}
    if os.path.exists("insights/media.json"):
        old = {m["id"]: m.get("insights") for m in json.load(open("insights/media.json", encoding="utf-8"))["media"]}
    allowed, err = True, None
    for m in items:
        m["caption"] = (m.get("caption") or "")[:400]
        if old.get(m["id"]):
            m["insights"] = old[m["id"]]
        age = now - datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")
        if allowed and (age < timedelta(days=DETAIL_DAYS) or not m.get("insights")):
            try:
                got = metrics(m)
                if got:
                    m["insights"] = got
            except PermissionError as e:
                allowed, err = False, str(e)[:300]
    json.dump({"account": me, "media": items}, open("insights/media.json", "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

    path = "insights/account.json"
    acc = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {"takipci_gecmisi": {}}
    acc["takipci_gecmisi"][f"{datetime.now(ZoneInfo('Europe/Istanbul')):%Y-%m-%d}"] = me.get("followers_count")
    acc["insights_izni"] = allowed
    acc.pop("hata", None)
    if err:
        acc["hata"] = err
    if allowed:
        since, until = int((now - timedelta(days=28)).timestamp()), int(now.timestamp())
        for name, extra in {"erisim_28g": {"metric": "reach", "breakdown": "follow_type"},
                            "erisim_tur_28g": {"metric": "reach", "breakdown": "media_product_type"},
                            "izlenme_28g": {"metric": "views", "breakdown": "follow_type"},
                            "takip_28g": {"metric": "follows_and_unfollows", "breakdown": "follow_type"}}.items():
            try:
                d = api("me/insights", period="day", metric_type="total_value", since=since, until=until, **extra)["data"][0]["total_value"]
                br = (d.get("breakdowns") or [{}])[0].get("results", [])
                acc[name] = {"toplam": d.get("value"), "dagilim": {r["dimension_values"][0]: r["value"] for r in br}}
            except (RuntimeError, KeyError, IndexError) as e:
                acc.setdefault("olculemeyen", {})[name] = str(e)[:200]
    json.dump(acc, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"@{me.get('username')}: {me.get('followers_count')} takipçi, {len(items)} gönderi, erişim ölçümü izni: {allowed}")
    if err:
        print("::warning::Erişim ölçümleri alınamadı:", err, file=sys.stderr)


if __name__ == "__main__":
    main()
