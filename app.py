from datetime import datetime
import json
import os
from flask import Flask, abort, render_template, request

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MESAJ_DOSYASI = os.path.join(BASE_DIR, "mesajlar.json")

kategoriler = ["Sıcak Kahveler", "Soğuk İçecekler", "Tatlılar"]

menu_listesi = [
    {
        "id": 1,
        "ad": "Çilekli Latte",
        "fiyat": 115,
        "kategori": "Sıcak Kahveler",
        "resim": "cilekli_latte.png",
        "aciklama": "Ev yapımı çilek püresi, espresso ve kadifemsi süt",
        "detay": "Günlük hazırlanan taze çilek püresi üzerine tek köken espresso ve buharda ısıtılmış yumuşak içimli süt ile hazırlanır.",
        "boyut": "250 ml",
        "etiket": "Favori",
        "onecikan": True,
    },
    {
        "id": 2,
        "ad": "Pembe Mocha",
        "fiyat": 125,
        "kategori": "Sıcak Kahveler",
        "resim": "pembe_mocha.png",
        "aciklama": "Beyaz çikolata, pembe pitaya özü, espresso ve krema",
        "detay": "Eritilmiş Belçika beyaz çikolatası ve doğal pembe pitaya tozuyla renklenen bu içecek, üzerinde taze çırpılmış krema ile servis edilir.",
        "boyut": "300 ml",
        "etiket": "Yeni",
        "onecikan": False,
    },
    {
        "id": 3,
        "ad": "Americano",
        "fiyat": 85,
        "kategori": "Sıcak Kahveler",
        "resim": "americano.png",
        "aciklama": "Double shot espresso ve sıcak su ile klasik lezzet",
        "detay": "Orta kavrulmuş çekirdeklerden çekilen çift shot espresso, dengeli gövde ve temiz bitiş için sıcak suyla tamamlanır.",
        "boyut": "250 ml",
        "etiket": "",
        "onecikan": False,
    },
    {
        "id": 4,
        "ad": "Iced Strawberry Matcha",
        "fiyat": 135,
        "kategori": "Soğuk İçecekler",
        "resim": "strawberry_matcha.png",
        "aciklama": "Taze çilek katmanı, soğuk süt ve törensel Japon matcha",
        "detay": "Bardağın tabanında çilek parçacıkları, ortada soğuk süt ve buz, üstte özenle çırpılmış Japon matcha katmanı bir araya gelir.",
        "boyut": "350 ml",
        "etiket": "Favori",
        "onecikan": True,
    },
    {
        "id": 5,
        "ad": "Hibiscus Cool Lime",
        "fiyat": 105,
        "kategori": "Soğuk İçecekler",
        "resim": "cool_lime.png",
        "aciklama": "Taze lime, nane, buz ve ferahlatıcı ebegümeci demi",
        "detay": "Soğuk demlenmiş hibiskus çayı, taze sıkılmış lime suyu ve nane yapraklarıyla gün ortası için hafif ve ferah bir seçenek.",
        "boyut": "350 ml",
        "etiket": "",
        "onecikan": False,
    },
    {
        "id": 9,
        "ad": "Pembe Limonata",
        "fiyat": 95,
        "kategori": "Soğuk İçecekler",
        "resim": "pembe_limonata.png",
        "aciklama": "Ev yapımı limonata, ahududu özü ve taze limon dilimleri",
        "detay": "Şeker oranı dengeli ev yapımı limonatamız doğal ahududu özüyle renklendirilir ve bol buzla soğuk servis edilir.",
        "boyut": "350 ml",
        "etiket": "",
        "onecikan": False,
    },
    {
        "id": 6,
        "ad": "San Sebastian",
        "fiyat": 160,
        "kategori": "Tatlılar",
        "resim": "san_sebastian.png",
        "aciklama": "İçi akışkan, hafif yanık üst kabuklu özel Bask cheesecake'i",
        "detay": "Yüksek ısıda kısa sürede pişirilen klasik Bask cheesecake, yanında sıcak bitter çikolata sosuyla masaya gelir.",
        "boyut": "1 Dilim",
        "etiket": "Favori",
        "onecikan": True,
    },
    {
        "id": 7,
        "ad": "Çilekli Magnolia",
        "fiyat": 130,
        "kategori": "Tatlılar",
        "resim": "cilekli_magnolia.png",
        "aciklama": "İpeksi krema, bebek bisküvisi ve taze çilek dilimleri",
        "detay": "Her sabah taze hazırlanan hafif vanilyalı krema, ufalanmış bisküvi katmanları ve mevsim çilekleriyle kupta sunulur.",
        "boyut": "1 Kase",
        "etiket": "",
        "onecikan": False,
    },
    {
        "id": 8,
        "ad": "Lotus Cheesecake",
        "fiyat": 155,
        "kategori": "Tatlılar",
        "resim": "lotus_cheesecake.png",
        "aciklama": "Orijinal Lotus bisküvi tabanı ve karamelize Lotus kreması",
        "detay": "Kıtır Lotus tabanı üzerinde pürüzsüz peynir kreması ve yoğun karamelize bisküvi kaplamasıyla kahve yanına çok yakışır.",
        "boyut": "1 Dilim",
        "etiket": "",
        "onecikan": False,
    },
]


def mesaji_kaydet(kayit):
    mesajlar = []
    if os.path.exists(MESAJ_DOSYASI):
        try:
            with open(MESAJ_DOSYASI, "r", encoding="utf-8") as f:
                mesajlar = json.load(f)
        except (json.JSONDecodeError, OSError):
            mesajlar = []
    mesajlar.append(kayit)
    with open(MESAJ_DOSYASI, "w", encoding="utf-8") as f:
        json.dump(mesajlar, f, ensure_ascii=False, indent=2)


@app.route("/")
def anasayfa():
    onecikanlar = [u for u in menu_listesi if u["onecikan"]]
    return render_template("index.html", onecikanlar=onecikanlar)


@app.route("/menu")
def menu():
    secilen_kategori = request.args.get("kategori", "").strip()
    arama = request.args.get("ara", "").strip()

    filtreli = menu_listesi
    if secilen_kategori:
        filtreli = [u for u in filtreli if u["kategori"] == secilen_kategori]

    if arama:
        aranan = arama.replace("İ", "i").lower()
        filtreli = [
            u
            for u in filtreli
            if aranan in u["ad"].replace("İ", "i").lower()
            or aranan in u["aciklama"].replace("İ", "i").lower()
            or aranan in u["kategori"].replace("İ", "i").lower()
        ]

    return render_template(
        "menu.html",
        urunler=filtreli,
        kategoriler=kategoriler,
        aktif_kategori=secilen_kategori,
        arama=arama,
    )


@app.route("/urun/<int:urun_id>")
def urun_detay(urun_id):
    urun = next((u for u in menu_listesi if u["id"] == urun_id), None)
    if urun is None:
        abort(404)

    benzerler = [
        u
        for u in menu_listesi
        if u["kategori"] == urun["kategori"] and u["id"] != urun["id"]
    ]
    return render_template("urun_detay.html", urun=urun, benzerler=benzerler)


@app.route("/hakkimizda")
def hakkimizda():
    return render_template("hakkimizda.html")


@app.route("/iletisim", methods=["GET", "POST"])
def iletisim():
    gonderildi = False
    hata = ""
    form_veri = {"isim": "", "eposta": "", "konu": "Genel Soru", "mesaj": ""}

    if request.method == "POST":
        isim = request.form.get("isim", "").strip()
        eposta = request.form.get("eposta", "").strip()
        konu = request.form.get("konu", "Genel Soru").strip()
        mesaj = request.form.get("mesaj", "").strip()

        form_veri = {"isim": isim, "eposta": eposta, "konu": konu, "mesaj": mesaj}

        if not isim or not eposta or not mesaj:
            hata = "Lütfen ad, e-posta ve mesaj alanlarını doldurun."
        elif "@" not in eposta or "." not in eposta:
            hata = "Geçerli bir e-posta adresi girin."
        else:
            mesaji_kaydet(
                {
                    "isim": isim,
                    "eposta": eposta,
                    "konu": konu,
                    "mesaj": mesaj,
                    "tarih": datetime.now().strftime("%d.%m.%Y %H:%M"),
                }
            )
            gonderildi = True

    return render_template(
        "iletisim.html",
        gonderildi=gonderildi,
        hata=hata,
        isim=form_veri["isim"],
        form_veri=form_veri,
    )


@app.errorhandler(404)
def sayfa_bulunamadi(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
