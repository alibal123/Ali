#!/usr/bin/env python3
"""YouTube yükleme izni için bir kerelik yenileme anahtarı (refresh token) alır. Mac'te çalıştır.
Kullanım: python3 tools/youtube_yetki.py ~/Downloads/client_secret_XXXX.json
Tarayıcı açılır, Derece Film'in YouTube kanalını seçip izin verirsin; ekranda üç değer yazar.
Bu değerleri GitHub'da Ali deposu > Settings > Secrets and variables > Actions'a eklersin.
Ek paket gerekmez."""
import http.server, json, sys, threading, urllib.parse, urllib.request, webbrowser

cfg = json.load(open(sys.argv[1]))
c = cfg.get("installed") or cfg.get("web")
PORT = 8765
REDIRECT = f"http://127.0.0.1:{PORT}/"
auth = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
    "client_id": c["client_id"], "redirect_uri": REDIRECT, "response_type": "code",
    "scope": "https://www.googleapis.com/auth/youtube.upload", "access_type": "offline", "prompt": "consent"})
got = {}


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        got["code"] = q.get("code", [""])[0]
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write("Tamam, bu sekmeyi kapatabilirsin.".encode())

    def log_message(self, *a):
        pass


srv = http.server.HTTPServer(("127.0.0.1", PORT), H)
threading.Thread(target=srv.handle_request, daemon=True).start()
print("Tarayıcıda izin sayfası açılıyor…")
webbrowser.open(auth)
while "code" not in got:
    pass
data = urllib.parse.urlencode({"code": got["code"], "client_id": c["client_id"], "client_secret": c["client_secret"],
                               "redirect_uri": REDIRECT, "grant_type": "authorization_code"}).encode()
tok = json.load(urllib.request.urlopen("https://oauth2.googleapis.com/token", data=data))
print("\nGitHub'a eklenecek üç gizli değer:\n")
print("YT_CLIENT_ID      =", c["client_id"])
print("YT_CLIENT_SECRET  =", c["client_secret"])
print("YT_REFRESH_TOKEN  =", tok.get("refresh_token", "(gelmedi: izin sayfasında hesabı seçip tekrar dene)"))
