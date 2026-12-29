"""SQLite işlemleri."""
import sqlite3


def baglan(yol="kurlar.db"):
    db = sqlite3.connect(yol)
    db.execute("""
        CREATE TABLE IF NOT EXISTS kurlar (
            tarih TEXT NOT NULL,
            kod TEXT NOT NULL,
            alis REAL NOT NULL,
            satis REAL NOT NULL,
            PRIMARY KEY (tarih, kod)
        )
    """)
    return db


def kaydet(db, kurlar):
    """Kurları kaydeder, yeni eklenen satır sayısını döndürür."""
    onceki = db.total_changes
    # Aynı gün ikinci kez çalıştırılırsa PRIMARY KEY sayesinde kayıt tekrarlanmaz.
    db.executemany("INSERT OR IGNORE INTO kurlar VALUES (?, ?, ?, ?)", kurlar)
    db.commit()
    return db.total_changes - onceki


def gecmis(db, kod):
    """Bir para biriminin (tarih, satis) kayıtlarını eskiden yeniye döndürür."""
    return db.execute(
        "SELECT tarih, satis FROM kurlar WHERE kod = ? ORDER BY tarih", (kod,)
    ).fetchall()
