import unittest
from datetime import date
from pathlib import Path

from kur_cek import adres_olustur, kurlari_ayikla
from rapor import ozet
from veritabani import baglan, gecmis, kaydet

XML = Path(__file__).with_name("ornek_kur.xml").read_bytes()


class KurTest(unittest.TestCase):
    def test_ayiklama(self):
        kurlar = kurlari_ayikla(XML)
        self.assertEqual(kurlar[0], ("2026-12-28", "USD", 51.5575, 51.6504))

    def test_100_birimlik_kur_1_birime_cevrilir(self):
        jpy = kurlari_ayikla(XML)[1]
        self.assertAlmostEqual(jpy[3], 0.318156)

    def test_eksik_kur_atlanir(self):
        kodlar = [kur[1] for kur in kurlari_ayikla(XML)]
        self.assertNotIn("XXX", kodlar)

    def test_yanlis_icerik(self):
        with self.assertRaises(ValueError):
            kurlari_ayikla(b"<html></html>")

    def test_ayni_gun_iki_kez_kaydedilmez(self):
        db = baglan(":memory:")
        kurlar = kurlari_ayikla(XML)
        self.assertEqual(kaydet(db, kurlar), 2)
        self.assertEqual(kaydet(db, kurlar), 0)
        self.assertEqual(gecmis(db, "USD"), [("2026-12-28", 51.6504)])
        db.close()

    def test_ozet(self):
        sonuc = ozet([("g1", 50.0), ("g2", 40.0), ("g3", 60.0)])
        self.assertEqual(sonuc["en_dusuk"], ("g2", 40.0))
        self.assertEqual(sonuc["en_yuksek"], ("g3", 60.0))
        self.assertAlmostEqual(sonuc["ortalama"], 50.0)
        self.assertAlmostEqual(sonuc["degisim"], 20.0)
        self.assertIsNone(ozet([]))

    def test_gecmis_gun_adresi(self):
        self.assertTrue(adres_olustur(date(2026, 12, 8)).endswith("/202612/08122026.xml"))


if __name__ == "__main__":
    unittest.main()
