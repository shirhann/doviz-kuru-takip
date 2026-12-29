"""Kayıtlı kurlardan özet çıkarır."""


def ozet(kayitlar):
    """(tarih, satis) listesinden özet üretir. Liste boşsa None döner."""
    if not kayitlar:
        return None
    ilk = kayitlar[0]
    son = kayitlar[-1]
    en_dusuk = en_yuksek = ilk
    toplam = 0
    for kayit in kayitlar:
        toplam += kayit[1]
        if kayit[1] < en_dusuk[1]:
            en_dusuk = kayit
        if kayit[1] > en_yuksek[1]:
            en_yuksek = kayit
    return {
        "gun": len(kayitlar),
        "ilk": ilk,
        "son": son,
        "en_dusuk": en_dusuk,
        "en_yuksek": en_yuksek,
        "ortalama": toplam / len(kayitlar),
        "degisim": (son[1] - ilk[1]) / ilk[1] * 100,
    }
