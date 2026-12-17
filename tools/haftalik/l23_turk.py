"""23 Aralık 2026 (Çarşamba) karuseli: dünyanın ödüllendirdiği 5 Türk filmi. Spoiler yok."""
from pro import *

ID = "2026-12-23_liste_turk-sinemasi"
CRM, INK, TER = "#f1e7d4", "#231c15", "#b8432a"
TH = theme(CRM, INK, TER, on_acc="#fff", head="abril", logo_light="black", acc_logo="white")
LOGO = dict(pos="tr", w=92, on_light="yellow", on_dark="yellow", mx=60, my=56)

CAPTION = """Bal (2010), Bir Zamanlar Anadolu'da (2011), Sivas (2014), Mustang (2015) ve Kurak Günler (2022). Berlin'den Cannes'a, Venedik'ten Oscar'a uzanan bu beş film, dünyada konuşulurken bizde çoğu kişinin listesinde hâlâ bekliyor.

Bal, Berlin'de Altın Ayı'yı aldı. Bir Zamanlar Anadolu'da, Cannes'da Jüri Büyük Ödülü'nü kazandı. Sivas, Venedik'te Jüri Özel Ödülü'yle döndü. Mustang, Fransa adına Oscar'a aday gösterildi. Kurak Günler ise Cannes'ın Belirli Bir Bakış seçkisinde gösterildi.

Hepsi yavaş başlar ama bitince aklından çıkmaz. Bu hafta sonu birini seç, telefonu bir kenara bırak.

Sen bunlardan hangisini izledin?

Pazartesi 18:00'de yeni liste geliyor."""

FILMS = [
    ("Bal", "BERLİN 2010", "d23_bal_1", (0, 0.05, 1, 0.95), [
        ("Yönetmen", "Semih Kaplanoğlu", 74), ("Ödül", "Berlin Film Festivali, Altın Ayı", 74),
        ("Konu", "Ormanda arıcılık yapan babası bir gün geri dönmeyince küçük Yusuf, onu bulmak için ağaçların arasına dalar.", 176)]),
    ("Bir Zamanlar<br>Anadolu'da", "CANNES 2011", "d23_anadolu_2", (0, 0, 1, 1), [
        ("Yönetmen", "Nuri Bilge Ceylan", 74), ("Ödül", "Cannes, Jüri Büyük Ödülü", 74),
        ("Konu", "Bir komiser, bir savcı ve bir doktor, bir gece boyunca bozkırda bir suçun izini sürer. Arama, herkesin kendi hayatına baktığı bir yolculuğa dönüşür.", 176)]),
    ("Sivas", "VENEDİK 2014", "d23_sivas_1", (0, 0, 1, 1), [
        ("Yönetmen", "Kaan Müjdeci", 74), ("Ödül", "Venedik, Jüri Özel Ödülü", 74),
        ("Konu", "Okul oyununda istediği rolü alamayan 11 yaşındaki Aslan, yolda bulduğu bir Kangal'ı sahiplenir ve adını Sivas koyar.", 176)]),
    ("Mustang", "OSCAR ADAYI", "d23_mustang_1", (0, 0, 1, 1), [
        ("Yönetmen", "Deniz Gamze Ergüven", 74), ("Ödül", "Oscar adaylığı (Fransa adına)", 74),
        ("Konu", "Karadeniz'de bir köyde yaşayan beş kız kardeş, okul çıkışı masum bir oyun yüzünden eve kapatılır. Her biri kendi kaçış yolunu arar.", 176)]),
    ("Kurak Günler", "CANNES 2022", "d23_kurak_2", (0, 0, 1, 1), [
        ("Yönetmen", "Emin Alper", 74), ("Seçki", "Cannes, Belirli Bir Bakış", 74),
        ("Konu", "Kuraklıkla boğuşan bir kasabaya atanan genç savcı Emre, tek bir gecenin ardından kasabanın kirli dengelerinin ortasında kalır.", 176)]),
]


def build():
    n = len(FILMS) + 2
    cover = cover_hero(TH, "d23_kurak_1", "5 Türk filmi · festival listesi",
                       "DÜNYA ALKIŞLADI<br>BİZ İZLEMEDİK", "Hafta sonu listen hazır.", crop=(0, 0, 1, 1), scrim=0.86)
    slides = [cover]
    for k, (t, badge, ph, crop, rows) in enumerate(FILMS, 1):
        slides.append(info_slide(TH, k + 1, n, ph, t, badge, rows, crop=crop, title_lines=(2 if "<br>" in t else 1)))
    slides.append(cta_slide(TH, "SEN<br>HANGİSİNİ<br>İZLEDİN?",
                            "Yorumlara yaz. İzlemediğini kaydet, hafta sonuna sakla.", "Kaydet · Hafta sonu"))
    return {"id": ID, "caption": CAPTION, "slides": slides}
