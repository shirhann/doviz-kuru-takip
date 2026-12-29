# Döviz Kuru Takip

TCMB'nin yayımladığı günlük döviz kurlarını çeken, SQLite'a kaydeden ve değişimi raporlayan Python uygulaması.

## Kurulum (Ubuntu)

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Kullanım

    python3 main.py guncelle       # bugünün kurlarını kaydet
    python3 main.py gecmis 30      # son 30 günün kurlarını kaydet
    python3 main.py rapor USD      # özet göster

Testler: `python3 -m unittest`

## Nasıl çalışıyor?

1. `kur_cek.py` XML bültenini Requests ile indirir, BeautifulSoup ile ayıklar.
2. `veritabani.py` kurları SQLite'a yazar.
3. `rapor.py` en düşük, en yüksek, ortalama ve yüzde değişimi hesaplar.

## Tasarım kararları

- **Tekrar kayıt yok:** `(tarih, kod)` birincil anahtar, program aynı gün iki kez çalışsa da veri tekrarlanmaz.
- **Birim dönüşümü:** Japon yeni gibi kurlar 100 birim üzerinden yayımlanır, hepsi 1 birime çevrilir.
- **Testler internetsiz çalışır:** `ornek_kur.xml` dosyası kullanılır.

Veri kaynağı: [TCMB günlük kurlar](https://www.tcmb.gov.tr/kurlar/today.xml). İlk sürüm yapay zekâ desteğiyle hazırlandı.

## Yapılacaklar

- [ ] Raporu CSV olarak kaydetme
- [ ] Kur belirli bir değeri geçince uyarı
- [ ] Pandas ile grafik
