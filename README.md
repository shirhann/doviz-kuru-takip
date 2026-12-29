# Döviz Kuru Takip

TCMB'nin günlük döviz kuru bültenlerini (XML) çeken, SQLite'a kaydeden ve seçilen para birimi için en düşük, en yüksek, ortalama ve yüzde değişimi raporlayan Python uygulaması. Terminalden çalışır.

**Teknolojiler:** Python, Requests, BeautifulSoup, SQLite, unittest, Git

## Teknik detaylar

- **Tekrar kayıt yok:** Tarih ve para birimi kodundan oluşan birleşik birincil anahtar, aynı kurun iki kez kaydedilmesini önler.
- **Birim dönüşümü:** 100 birim üzerinden yayımlanan kurlar (örneğin Japon yeni) 1 birime çevrilir.
- **Hataya dayanıklı:** Geçmiş günler çekilirken bir günde hata olursa program durmaz, sonraki günle devam eder.
- **Testler:** İnternet gerektirmeyen 7 birim testi vardır, `ornek_kur.xml` dosyası kullanılır.

## Kurulum (Ubuntu)

    git clone https://github.com/shirhann/doviz-kuru-takip.git
    cd doviz-kuru-takip
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Kullanım

    python3 main.py guncelle       # bugünün kurlarını kaydet
    python3 main.py gecmis 30      # son 30 günün kurlarını kaydet
    python3 main.py rapor USD      # özet göster
    python3 -m unittest            # testleri çalıştır

## Dosyalar

- `kur_cek.py`: bülteni indirir ve ayıklar
- `veritabani.py`: SQLite işlemleri
- `rapor.py`: özet hesapları
- `main.py`: terminal komutları

## Yapılacaklar

- [ ] Raporu CSV olarak kaydetme
- [ ] Kur belirli bir değeri geçince uyarı
- [ ] Pandas ile grafik

Veri kaynağı: [TCMB günlük kurlar](https://www.tcmb.gov.tr/kurlar/today.xml). İlk sürüm yapay zekâ desteğiyle hazırlandı.
