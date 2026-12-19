-- Otopark Yönetim Sistemi - SQLite veri tabanı

-- TABLOLAR

CREATE TABLE IF NOT EXISTS tarifeler (
    tarife_id INTEGER PRIMARY KEY,
    arac_turu TEXT NOT NULL UNIQUE,
    ilk_saat_ucreti REAL NOT NULL,
    saatlik_ucret REAL NOT NULL
);

CREATE TABLE IF NOT EXISTS araclar (
    arac_id INTEGER PRIMARY KEY,
    plaka TEXT NOT NULL UNIQUE,
    tur TEXT NOT NULL REFERENCES tarifeler(arac_turu),
    sahip_adi TEXT NOT NULL,
    telefon TEXT,
    abone INTEGER DEFAULT 0,
    abonelik_bitis TEXT
);

CREATE TABLE IF NOT EXISTS park_yerleri (
    yer_id INTEGER PRIMARY KEY,
    yer_kodu TEXT NOT NULL UNIQUE,
    kat INTEGER NOT NULL,
    durum TEXT DEFAULT 'bos'
);

CREATE TABLE IF NOT EXISTS park_kayitlari (
    kayit_id INTEGER PRIMARY KEY,
    arac_id INTEGER NOT NULL REFERENCES araclar(arac_id),
    yer_id INTEGER NOT NULL REFERENCES park_yerleri(yer_id),
    giris_zamani TEXT NOT NULL,
    cikis_zamani TEXT,
    ucret REAL
);

-- ÖRNEK VERİLER

INSERT INTO tarifeler (arac_turu, ilk_saat_ucreti, saatlik_ucret) VALUES ('otomobil', 50, 30);
INSERT INTO tarifeler (arac_turu, ilk_saat_ucreti, saatlik_ucret) VALUES ('motosiklet', 25, 15);
INSERT INTO tarifeler (arac_turu, ilk_saat_ucreti, saatlik_ucret) VALUES ('kamyonet', 80, 45);

INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-1', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-1', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-2', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-2', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-3', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-3', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-4', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-4', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-5', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-5', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-6', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-6', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-7', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-7', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-8', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-8', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-9', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-9', 1);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('A-10', 0);
INSERT INTO park_yerleri (yer_kodu, kat) VALUES ('B-10', 1);

INSERT INTO araclar (plaka, tur, sahip_adi, telefon, abone, abonelik_bitis) VALUES ('35ABC123', 'otomobil', 'Ayşe Yılmaz', '05321112233', 0, NULL);
INSERT INTO araclar (plaka, tur, sahip_adi, telefon, abone, abonelik_bitis) VALUES ('35KLM456', 'otomobil', 'Mehmet Demir', '05334445566', 1, '2027-06-30');
INSERT INTO araclar (plaka, tur, sahip_adi, telefon, abone, abonelik_bitis) VALUES ('34XYZ789', 'motosiklet', 'Can Kaya', '05357778899', 0, NULL);
INSERT INTO araclar (plaka, tur, sahip_adi, telefon, abone, abonelik_bitis) VALUES ('35DEF321', 'kamyonet', 'Zeynep Arslan', '05441234567', 0, NULL);
INSERT INTO araclar (plaka, tur, sahip_adi, telefon, abone, abonelik_bitis) VALUES ('06GHJ654', 'otomobil', 'Ali Çelik', '05059876543', 1, '2027-01-31');



-- Araçlar
INSERT INTO araclar (plaka, tur, sahip_adi, telefon, abone, abonelik_bitis) VALUES (?, ?, ?, ?, ?, ?);
SELECT * FROM araclar;
SELECT * FROM araclar WHERE plaka = ?;
UPDATE araclar SET plaka = ?, tur = ?, sahip_adi = ?, telefon = ? WHERE arac_id = ?;
DELETE FROM araclar WHERE arac_id = ?;

-- Park yerleri
SELECT * FROM park_yerleri;
SELECT * FROM park_yerleri WHERE durum = 'bos' LIMIT 1;
UPDATE park_yerleri SET durum = ? WHERE yer_id = ?;

-- Park kayıtları
INSERT INTO park_kayitlari (arac_id, yer_id, giris_zamani) VALUES (?, ?, ?);
SELECT * FROM park_kayitlari WHERE arac_id = ? AND cikis_zamani IS NULL;
UPDATE park_kayitlari SET cikis_zamani = ?, ucret = ? WHERE kayit_id = ?;
SELECT araclar.plaka, park_kayitlari.giris_zamani, park_kayitlari.cikis_zamani, park_kayitlari.ucret
FROM park_kayitlari
JOIN araclar ON araclar.arac_id = park_kayitlari.arac_id
WHERE park_kayitlari.cikis_zamani IS NOT NULL;

-- Tarifeler
SELECT * FROM tarifeler WHERE arac_turu = ?;
UPDATE tarifeler SET ilk_saat_ucreti = ?, saatlik_ucret = ? WHERE arac_turu = ?;