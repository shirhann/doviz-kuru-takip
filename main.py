"""Döviz Kuru Takip

python3 main.py guncelle       bugünün kurlarını kaydet
python3 main.py gecmis 30      son 30 günün kurlarını kaydet
python3 main.py rapor USD      para biriminin özetini göster
"""
import sys
import time
from datetime import date, timedelta

import requests

from kur_cek import adres_olustur, kurlari_ayikla, xml_indir
from rapor import ozet
from veritabani import baglan, gecmis, kaydet


def gunu_kaydet(db, gun=None):
    xml = xml_indir(adres_olustur(gun))
    if xml is None:
        print(f"{gun or 'Bugün'}: bülten yok")
        return
    kurlar = kurlari_ayikla(xml)
    if not kurlar:
        print("Bültende kur bulunamadı")
        return
    print(f"{kurlar[0][0]}: {kaydet(db, kurlar)} yeni kayıt")


def gecmisi_kaydet(db, gun_sayisi):
    for i in range(gun_sayisi, 0, -1):
        gun = date.today() - timedelta(days=i)
        try:
            gunu_kaydet(db, gun)
        except (requests.RequestException, ValueError) as hata:
            print(f"{gun}: alınamadı ({hata})")  # Bir gün hata verirse diğerlerine devam et.
        time.sleep(1)  # Sunucuyu yormamak için bekle.


def rapor_yaz(db, kod):
    sonuc = ozet(gecmis(db, kod))
    if sonuc is None:
        print(f"{kod} için kayıt yok. Önce: python3 main.py guncelle")
        return
    print(f"{kod}: {sonuc['gun']} günlük kayıt")
    for ad, anahtar in (("Son", "son"), ("En düşük", "en_dusuk"), ("En yüksek", "en_yuksek")):
        tarih, satis = sonuc[anahtar]
        print(f"  {ad:10} {satis:10.4f} TL  ({tarih})")
    print(f"  {'Ortalama':10} {sonuc['ortalama']:10.4f} TL")
    print(f"  {'Değişim':10} {sonuc['degisim']:+10.2f} %")


def main():
    komut = sys.argv[1:]
    db = baglan()
    try:
        if komut == ["guncelle"]:
            gunu_kaydet(db)
        elif len(komut) == 2 and komut[0] == "gecmis" and komut[1].isdigit():
            gecmisi_kaydet(db, int(komut[1]))
        elif len(komut) == 2 and komut[0] == "rapor":
            rapor_yaz(db, komut[1].upper())
        else:
            print(__doc__)
    except requests.RequestException as hata:
        print("Bağlantı hatası:", hata)
    except ValueError as hata:
        print("Veri hatası:", hata)
    finally:
        db.close()


if __name__ == "__main__":
    main()
