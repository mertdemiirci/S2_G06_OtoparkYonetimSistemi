import sqlite3


class VeriTabani:
    def __init__(self, dosya_adi="otopark.db"):
        self.baglanti = sqlite3.connect(dosya_adi)
        self.baglanti.row_factory = sqlite3.Row
        self.imlec = self.baglanti.cursor()
        self.imlec.execute("PRAGMA foreign_keys = ON")
        self.tablolari_olustur()
        self.ornek_veri_ekle()

    def tablolari_olustur(self):
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS tarifeler (
                tarife_id INTEGER PRIMARY KEY,
                arac_turu TEXT NOT NULL UNIQUE,
                ilk_saat_ucreti REAL NOT NULL,
                saatlik_ucret REAL NOT NULL
            )""")
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS araclar (
                arac_id INTEGER PRIMARY KEY,
                plaka TEXT NOT NULL UNIQUE,
                tur TEXT NOT NULL REFERENCES tarifeler(arac_turu),
                sahip_adi TEXT NOT NULL,
                telefon TEXT,
                abone INTEGER DEFAULT 0,
                abonelik_bitis TEXT
            )""")
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS park_yerleri (
                yer_id INTEGER PRIMARY KEY,
                yer_kodu TEXT NOT NULL UNIQUE,
                kat INTEGER NOT NULL,
                durum TEXT DEFAULT 'bos'
            )""")
        self.imlec.execute("""
            CREATE TABLE IF NOT EXISTS park_kayitlari (
                kayit_id INTEGER PRIMARY KEY,
                arac_id INTEGER NOT NULL REFERENCES araclar(arac_id),
                yer_id INTEGER NOT NULL REFERENCES park_yerleri(yer_id),
                giris_zamani TEXT NOT NULL,
                cikis_zamani TEXT,
                ucret REAL
            )""")
        self.baglanti.commit()

    def ornek_veri_ekle(self):
        self.imlec.execute("SELECT COUNT(*) FROM tarifeler")
        if self.imlec.fetchone()[0] > 0:
            return

        self.imlec.execute("INSERT INTO tarifeler (arac_turu, ilk_saat_ucreti, saatlik_ucret) VALUES ('otomobil', 50, 30)")
        self.imlec.execute("INSERT INTO tarifeler (arac_turu, ilk_saat_ucreti, saatlik_ucret) VALUES ('motosiklet', 25, 15)")
        self.imlec.execute("INSERT INTO tarifeler (arac_turu, ilk_saat_ucreti, saatlik_ucret) VALUES ('kamyonet', 80, 45)")

        for i in range(1, 11):
            self.imlec.execute("INSERT INTO park_yerleri (yer_kodu, kat) VALUES (?, ?)", ("A-" + str(i), 0))
            self.imlec.execute("INSERT INTO park_yerleri (yer_kodu, kat) VALUES (?, ?)", ("B-" + str(i), 1))

        self.arac_ekle("35ABC123", "otomobil", "Ayşe Yılmaz", "05321112233")
        self.arac_ekle("35KLM456", "otomobil", "Mehmet Demir", "05334445566", 1, "2027-06-30")
        self.arac_ekle("34XYZ789", "motosiklet", "Can Kaya", "05357778899")
        self.arac_ekle("35DEF321", "kamyonet", "Zeynep Arslan", "05441234567")
        self.arac_ekle("06GHJ654", "otomobil", "Ali Çelik", "05059876543", 1, "2027-01-31")
        self.baglanti.commit()

    # ---------- Araçlar ----------
    def arac_ekle(self, plaka, tur, sahip_adi, telefon, abone=0, abonelik_bitis=None):
        self.imlec.execute(
            "INSERT INTO araclar (plaka, tur, sahip_adi, telefon, abone, abonelik_bitis) VALUES (?, ?, ?, ?, ?, ?)",
            (plaka, tur, sahip_adi, telefon, abone, abonelik_bitis))
        self.baglanti.commit()

    def araclari_listele(self):
        self.imlec.execute("SELECT * FROM araclar")
        return self.imlec.fetchall()

    def plaka_ile_bul(self, plaka):
        self.imlec.execute("SELECT * FROM araclar WHERE plaka = ?", (plaka,))
        return self.imlec.fetchone()

    def arac_guncelle(self, arac_id, plaka, tur, sahip_adi, telefon):
        self.imlec.execute(
            "UPDATE araclar SET plaka = ?, tur = ?, sahip_adi = ?, telefon = ? WHERE arac_id = ?",
            (plaka, tur, sahip_adi, telefon, arac_id))
        self.baglanti.commit()

    def arac_sil(self, arac_id):
        self.imlec.execute("DELETE FROM araclar WHERE arac_id = ?", (arac_id,))
        self.baglanti.commit()

    # ---------- Park yerleri ----------
    def yerleri_listele(self):
        self.imlec.execute("SELECT * FROM park_yerleri")
        return self.imlec.fetchall()

    def bos_yer_bul(self):
        self.imlec.execute("SELECT * FROM park_yerleri WHERE durum = 'bos' LIMIT 1")
        return self.imlec.fetchone()

    def yer_durum_guncelle(self, yer_id, durum):
        self.imlec.execute("UPDATE park_yerleri SET durum = ? WHERE yer_id = ?", (durum, yer_id))
        self.baglanti.commit()

    # ---------- Park kayıtları ----------
    def kayit_ac(self, arac_id, yer_id, giris_zamani):
        self.imlec.execute(
            "INSERT INTO park_kayitlari (arac_id, yer_id, giris_zamani) VALUES (?, ?, ?)",
            (arac_id, yer_id, giris_zamani))
        self.baglanti.commit()

    def aktif_kayit_bul(self, arac_id):
        self.imlec.execute("SELECT * FROM park_kayitlari WHERE arac_id = ? AND cikis_zamani IS NULL", (arac_id,))
        return self.imlec.fetchone()

    def kayit_kapat(self, kayit_id, cikis_zamani, ucret):
        self.imlec.execute(
            "UPDATE park_kayitlari SET cikis_zamani = ?, ucret = ? WHERE kayit_id = ?",
            (cikis_zamani, ucret, kayit_id))
        self.baglanti.commit()

    def gecmis_kayitlar(self):
        self.imlec.execute("""
            SELECT araclar.plaka, park_kayitlari.giris_zamani, park_kayitlari.cikis_zamani, park_kayitlari.ucret
            FROM park_kayitlari
            JOIN araclar ON araclar.arac_id = park_kayitlari.arac_id
            WHERE park_kayitlari.cikis_zamani IS NOT NULL""")
        return self.imlec.fetchall()

    # ---------- Tarifeler ----------
    def tarife_getir(self, arac_turu):
        self.imlec.execute("SELECT * FROM tarifeler WHERE arac_turu = ?", (arac_turu,))
        return self.imlec.fetchone()

    def tarife_guncelle(self, arac_turu, ilk_saat_ucreti, saatlik_ucret):
        self.imlec.execute(
            "UPDATE tarifeler SET ilk_saat_ucreti = ?, saatlik_ucret = ? WHERE arac_turu = ?",
            (ilk_saat_ucreti, saatlik_ucret, arac_turu))
        self.baglanti.commit()

