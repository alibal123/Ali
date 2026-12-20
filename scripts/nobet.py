"""Akşam (veya öğlen) gönderisi için nöbet.

GitHub zamanlayıcısı öğleden sonra saatlerce susabiliyor; 18:00 tetiği veren bulut görevi de
çalışamazsa gönderi geç çıkıyor (12-13 Aralık'ta 2-6 saat gecikti). Bu betik, sabahki sık çalışmalardan
birinde sıradaki planlı gönderiye 5,5-11 saat kaldığını görürse, gönderiden ~5 saat 15 dakika öncesine
kadar uyumak için kaç saniye beklenmesi gerektiğini yazar. İş akışı bu süre kadar uyur, sonra
publish.yml'i workflow_dispatch ile yeniden başlatır; yeni çalışma kalan süreyi WAIT_AHEAD ile bekleyip
gönderiyi tam saatinde paylaşır. Uygun gönderi yoksa 0 yazar.
"""
import json
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

MIN_AHEAD = timedelta(hours=5, minutes=30)   # bundan yakınsa normal çalışma zaten bekler
MAX_AHEAD = timedelta(hours=11)
LEAD = timedelta(hours=5, minutes=15)        # yeniden başlatılan çalışma gönderiden bu kadar önce başlasın
MAX_SLEEP = timedelta(minutes=340)           # iş zaman sınırının (355 dk) altında kal

sched = json.load(open("schedule.json", encoding="utf-8"))
tz = ZoneInfo(sched.get("timezone", "Europe/Istanbul"))
now = datetime.now(tz)
upcoming = sorted(datetime.fromisoformat(p["publish_at"]).replace(tzinfo=tz)
                  for p in sched["posts"] if p.get("status") == "planned")
upcoming = [t for t in upcoming if t > now]
sleep = 0
if upcoming:
    delta = upcoming[0] - now
    if MIN_AHEAD < delta <= MAX_AHEAD:
        sleep = int(min(delta - LEAD, MAX_SLEEP).total_seconds())
        print(f"# sıradaki gönderi {upcoming[0]:%d.%m %H:%M}, {int(delta.total_seconds()//60)} dk sonra; {sleep//60} dk uyunacak", flush=True)
print(sleep)
