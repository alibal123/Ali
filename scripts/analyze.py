"""Etkileşim analizi: insights/media.json + account.json + schedule.json → insights/strategy.json ve insights/RAPOR.md

Hesap büyümesini belirleyen şey beğeni değil, gönderinin takipçi dışına yayılıp yayılmadığıdır. Bu yüzden:
- "Tuttu" = erişim >= HIT_REACH. Karuseller ya ~1.000 kişide kalıyor ya da on binlere çıkıyor, ortalama yanıltır.
- Kaydetme ve paylaşım oranı (erişime göre) başlık/konu kalitesini gösterir; tutmayan gönderileri de kıyaslamaya yarar.
- Reels'te ortalama izlenme süresi belirleyici: tutanlar 14 sn üstünde.
48 saatten genç gönderiler puana girmez."""
import json, os, re, statistics as st
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HIT_REACH = 5000
MIN_AGE = timedelta(hours=48)
# Sıra önemli: ilk eşleşen kazanır
FORMAT_RULES = [(r"reel", "REELS"), (r"vizyon", "VİZYON"), (r"haber", "HABER"), (r"doomsday", "GİŞE FİLMİ"),
                (r"esle[sş]", "EŞLEŞTİRME"), (r"oyun", "OYUN"), (r"veri", "VERİ"), (r"karsilastirma", "KARŞILAŞTIRMA"),
                (r"sahne", "SAHNE"), (r"belgesel", "BELGESEL"), (r"_film_|incendies|jagten", "TEK FİLM"), (r"liste", "LİSTE")]


def fmt_of(pid):
    return next((name for pat, name in FORMAT_RULES if re.search(pat, pid)), "DİĞER")


def ts(m):
    return datetime.strptime(m["timestamp"], "%Y-%m-%dT%H:%M:%S%z")


def row(m, pid=None):
    i = m.get("insights") or {}
    r = i.get("reach") or 0
    wt = i.get("ig_reels_avg_watch_time")
    return {"id": pid, "date": m["timestamp"][:10], "reel": m.get("media_product_type") == "REELS", "reach": r,
            "likes": m.get("like_count") or 0, "comments": m.get("comments_count") or 0,
            "saved": i.get("saved") or 0, "shares": i.get("shares") or 0, "follows": i.get("follows"),
            "save_rate": round(100 * (i.get("saved") or 0) / r, 2) if r else None,
            "share_rate": round(100 * (i.get("shares") or 0) / r, 2) if r else None,
            "watch_s": round(wt / 1000, 1) if wt else None,
            "caption": (m.get("caption") or "").split("\n")[0][:90], "permalink": m.get("permalink")}


def kuyruk(sched, now):
    """Önümüzdeki günlerde kaç gönderi hazır, geciken ya da başarısız olan var mı?"""
    tz = ZoneInfo("Europe/Istanbul")
    ist = now.astimezone(tz)
    at = lambda p: datetime.fromisoformat(p["publish_at"]).replace(tzinfo=tz)
    plan = sorted((p for p in sched["posts"] if p.get("status") == "planned"), key=at)
    ileri = [p for p in plan if at(p) > ist]
    return {"hazir": len(ileri), "son_hazir": ileri[-1]["publish_at"] if ileri else None,
            "hazir_gun": round((at(ileri[-1]) - ist).total_seconds() / 86400, 1) if ileri else 0,
            "geciken": [p["id"] for p in plan if at(p) < ist - timedelta(minutes=20)],
            "basarisiz": [p["id"] for p in sched["posts"] if p.get("status") in ("failed", "skipped_late")
                          and at(p) > ist - timedelta(days=7)]}


def main():
    now = datetime.now(timezone.utc)
    data = json.load(open("insights/media.json", encoding="utf-8"))
    acc = json.load(open("insights/account.json", encoding="utf-8")) if os.path.exists("insights/account.json") else {}
    sched = json.load(open("schedule.json", encoding="utf-8"))
    pid = {str((p.get("results") or {}).get("instagram")): p["id"] for p in sched["posts"]}
    media = [m for m in data["media"] if now - ts(m) >= MIN_AGE and (m.get("insights") or {}).get("reach")]
    rows = [row(m, pid.get(m["id"])) for m in media]
    son60 = [r for r in rows if r["date"] >= f"{now - timedelta(days=60):%Y-%m-%d}"]

    fmts = {}
    for f in sorted({fmt_of(r["id"]) for r in rows if r["id"]}):
        xs = [r for r in rows if r["id"] and fmt_of(r["id"]) == f]
        fmts[f] = {"n": len(xs), "medyan_erisim": round(st.median(r["reach"] for r in xs)),
                   "tutan": sum(r["reach"] >= HIT_REACH for r in xs),
                   "medyan_kaydetme_%": round(st.median(r["save_rate"] or 0 for r in xs), 2),
                   "medyan_paylasim_%": round(st.median(r["share_rate"] or 0 for r in xs), 2),
                   "takip": sum(r["follows"] or 0 for r in xs)}
    kar = [r for r in rows if not r["reel"]]
    ree = [r for r in rows if r["reel"]]
    hit_k = sorted((r for r in kar if r["reach"] >= HIT_REACH), key=lambda r: -r["reach"])
    reels = {"tutan_medyan_izlenme_sn": round(st.median([r["watch_s"] for r in ree if r["reach"] >= HIT_REACH and r["watch_s"]] or [0]), 1),
             "tutmayan_medyan_izlenme_sn": round(st.median([r["watch_s"] for r in ree if r["reach"] < HIT_REACH and r["watch_s"]] or [0]), 1)}
    q = kuyruk(sched, now)
    hist = acc.get("takipci_gecmisi", {})
    gun = sorted(hist)
    fark = lambda n: (hist[gun[-1]] - hist[max(g for g in gun if g <= f"{datetime.fromisoformat(gun[-1]) - timedelta(days=n):%Y-%m-%d}")]
                      if gun and any(g <= f"{datetime.fromisoformat(gun[-1]) - timedelta(days=n):%Y-%m-%d}" for g in gun) else None)
    out = {"generated_at": now.isoformat(timespec="minutes"), "followers": data["account"].get("followers_count"),
           "takipci_degisim": {"7g": fark(7), "28g": fark(28)}, "kuyruk": q, "formats": fmts, "reels": reels,
           "tutan_karuseller": hit_k[:12], "tutan_reels": sorted((r for r in ree if r["reach"] >= HIT_REACH), key=lambda r: -r["reach"])[:12],
           "umut_veren": sorted((r for r in son60 if not r["reel"] and r["reach"] < HIT_REACH and r["reach"] >= 800),
                                key=lambda r: -((r["save_rate"] or 0) + 2 * (r["share_rate"] or 0)))[:8],
           "son_60_gun": son60}
    json.dump(out, open("insights/strategy.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    t = acc.get("takip_28g", {}).get("dagilim", {})
    e = acc.get("erisim_28g", {})
    L = [f"# Derece Film raporu, {now:%Y-%m-%d}", "",
         f"- Takipçi: **{out['followers']}** (7 gün: {fark(7) if fark(7) is not None else '—'}, 28 gün: {fark(28) if fark(28) is not None else '—'})",
         f"- Son 28 gün: {t.get('FOLLOWER', '—')} takip eden, {t.get('NON_FOLLOWER', '—')} takibi bırakan; erişim {e.get('toplam', '—')}, bunun {e.get('dagilim', {}).get('NON_FOLLOWER', '—')} kadarı takipçi olmayan",
         f"- Kuyruk: {q['hazir']} gönderi hazır, son tarih {q['son_hazir'] or 'YOK'}"
         + (f" · **GECİKEN:** {', '.join(q['geciken'])}" if q["geciken"] else "") + (f" · **BAŞARISIZ:** {', '.join(q['basarisiz'])}" if q["basarisiz"] else ""),
         f"- Reels ortalama izlenme: tutanlar {reels['tutan_medyan_izlenme_sn']} sn, tutmayanlar {reels['tutmayan_medyan_izlenme_sn']} sn", "",
         "## Tutan karuseller (kalıp buradan alınır)", "", "| Tarih | Erişim | Kaydetme | Paylaşım | Takip | İlk satır |", "|---|---|---|---|---|---|"]
    L += [f"| {r['date']} | {r['reach']} | %{r['save_rate']} | %{r['share_rate']} | {r['follows'] or 0} | {r['caption']} |" for r in hit_k[:12]]
    L += ["", "## Yayılmamış ama oranı iyi olanlar (konusu yeniden denenebilir)", "", "| Tarih | Erişim | Kaydetme | Paylaşım | İlk satır |", "|---|---|---|---|---|"]
    L += [f"| {r['date']} | {r['reach']} | %{r['save_rate']} | %{r['share_rate']} | {r['caption']} |" for r in out["umut_veren"]]
    L += ["", "## Biçimlere göre (otomatik gönderiler)", "", "| Biçim | Gönderi | Tutan | Medyan erişim | Kaydetme | Paylaşım | Getirdiği takip |", "|---|---|---|---|---|---|---|"]
    L += [f"| {f} | {v['n']} | {v['tutan']} | {v['medyan_erisim']} | %{v['medyan_kaydetme_%']} | %{v['medyan_paylasim_%']} | {v['takip']} |"
          for f, v in sorted(fmts.items(), key=lambda kv: -kv[1]["takip"])]
    L += ["", "## Son 60 gün", "", "| Tarih | Tür | Erişim | Kaydetme | Paylaşım | İzlenme sn | İlk satır |", "|---|---|---|---|---|---|---|"]
    L += [f"| {r['date']} | {'Reels' if r['reel'] else 'Karusel'} | {r['reach']} | {r['saved']} | {r['shares']} | {r['watch_s'] or ''} | {r['caption']} |" for r in son60]
    open("insights/RAPOR.md", "w", encoding="utf-8").write("\n".join(L) + "\n")
    print("\n".join(L[:7]))


if __name__ == "__main__":
    main()
