"""TCMB'den günlük döviz kurlarını çeker (Requests + BeautifulSoup)."""
from datetime import datetime

import requests
from bs4 import BeautifulSoup

ADRES = "https://www.tcmb.gov.tr/kurlar"


def adres_olustur(gun=None):
    """gun verilmezse bugünün, verilirse o günün bülten adresini döndürür."""
    if gun is None:
        return f"{ADRES}/today.xml"
    return f"{ADRES}/{gun:%Y%m}/{gun:%d%m%Y}.xml"


def xml_indir(adres):
    """Bülteni indirir. O gün bülten yoksa (hafta sonu, tatil) None döner."""
    cevap = requests.get(adres, timeout=10)
    if cevap.status_code == 404:
        return None
    cevap.raise_for_status()
    return cevap.content


def kurlari_ayikla(xml):
    """XML'den (tarih, kod, alis, satis) listesi çıkarır."""
    soup = BeautifulSoup(xml, "xml")
    kok = soup.find("Tarih_Date")
    if kok is None:
        raise ValueError("Beklenen kur bülteni gelmedi")
    tarih = datetime.strptime(kok["Tarih"], "%d.%m.%Y").strftime("%Y-%m-%d")

    kurlar = []
    for para in kok.find_all("Currency"):
        alis = para.find("ForexBuying")
        satis = para.find("ForexSelling")
        # Bazı para birimlerinde alış veya satış boş gelir, onları atla.
        if not alis or not satis or not alis.text.strip() or not satis.text.strip():
            continue
        # Japon yeni gibi kurlar 100 birim üzerinden verilir, 1 birime çevir.
        birim = int(para.find("Unit").text)
        kurlar.append(
            (tarih, para["Kod"], float(alis.text) / birim, float(satis.text) / birim)
        )
    return kurlar
