# S2_G06_OtoparkYonetimSistemi

MBP 207 Görsel Programlama dönem sonu projesi.

Otoparka araç giriş-çıkış işlemlerini kaydeden, boş park yerlerini takip eden ve kalış süresine göre ücret hesaplayan Python tabanlı masaüstü uygulaması.

## Ekip

| Üye | Ad Soyad | GitHub kullanıcı adı |
|---|---|---|
| Üye 1 | Mert Demirci | mertdemiirci|
| Üye 2 | Elifnaz Ellezer | elifnazellzr |
| Üye 3 | Can Ege Bayram  | cegebayram |

Depo: https://github.com/mertdemiirci/S2_G06_OtoparkYonetimSistemi

## Kullanılan teknolojiler

| Katman | Teknoloji |
|---|---|
| Dil | Python 3 |
| Arayüz (GUI) | CustomTkinter |
| Veri tabanı | SQLite |

## Kurulum ve çalıştırma

1. Projeyi PyCharm'da açın (Get from VCS ile depo bağlantısını kullanarak ya da zip'ten çıkan `kod` klasörünü açarak).
2. PyCharm'ın önerdiği **Install requirements** uyarısını kabul edin (ya da Terminal'de `pip install -r requirements.txt`).
3. `main.py` dosyasını çalıştırın.
4. Veri tabanı (`otopark.db`) ilk çalıştırmada otomatik oluşturulur ve örnek verilerle doldurulur.

## Proje yapısı

```
main.py                  Uygulamayı başlatır
veritabani.py            VeriTabani sınıfı (tüm SQL işlemleri)
requirements.txt         Gerekli kütüphaneler
modeller/
    arac.py              Arac ve AboneArac sınıfları
    park_yeri.py         ParkYeri sınıfı
    ucret.py             UcretHesaplayici sınıfı
    otopark.py           OtoparkYonetici sınıfı
arayuz/
    ana_pencere.py       Ana pencere ve sekmeler
    giris_cikis_ekrani.py
    park_yerleri_ekrani.py
    araclar_ekrani.py
    gecmis_ekrani.py
```

## Görev dağılımı

| Üye | Sınıflar | Diğer işler |
|---|---|---|
| Üye 1 | VeriTabani, UcretHesaplayici | Veri tabanı, veritabani.sql, depo kurulumu |
| Üye 2 | Arac, AboneArac | Arayüzün tamamı, ekran görüntüleri |
| Üye 3 | ParkYeri, OtoparkYonetici | Sınıf diyagramı, commit geçmişi, teslim |

README ve sunum ortak hazırlanmıştır.

## Sınıflar

| Sınıf | Dosya | Açıklama | Sahibi |
|---|---|---|---|
| `VeriTabani` | veritabani.py | SQLite bağlantısını kurar, tabloları oluşturur, tüm ekleme/listeleme/güncelleme/silme işlemlerini yapar. | Üye 1 |
| `UcretHesaplayici` | modeller/ucret.py | Aracın türüne ve kalış süresine göre ücreti hesaplar. | Üye 1 |
| `Arac` | modeller/arac.py | Aracın plaka, tür, sahip ve telefon bilgilerini tutar; plaka @property ile doğrulanır. | Üye 2 |
| `AboneArac` | modeller/arac.py | Arac sınıfından türer; aboneliği geçerliyse ücret katsayısı 0 olur. | Üye 2 |
| `ParkYeri` | modeller/park_yeri.py | Park yerinin kodunu, katını ve doluluk durumunu tutar. | Üye 3 |
| `OtoparkYonetici` | modeller/otopark.py | Araç giriş ve çıkış işlemlerini yönetir; diğer sınıfları birlikte kullanır. | Üye 3 |

**Kalıtım:** `AboneArac`, `Arac` sınıfından türer ve `ucret_katsayisi()` metodunu ezer (override).

**Kapsülleme:** Her sınıfta `__init__` vardır. `Arac.plaka` ve `ParkYeri.dolu_mu` @property ile tanımlanmıştır.

---

## Üye 1: Veri tabanı ve ücret hesabı

### Veri tabanı tabloları

| Tablo | Sütunlar | İlişki |
|---|---|---|
| `tarifeler` | tarife_id (PK), arac_turu (UNIQUE), ilk_saat_ucreti, saatlik_ucret | — |
| `araclar` | arac_id (PK), plaka (UNIQUE), tur, sahip_adi, telefon, abone, abonelik_bitis | tur → tarifeler.arac_turu |
| `park_yerleri` | yer_id (PK), yer_kodu (UNIQUE), kat, durum | — |
| `park_kayitlari` | kayit_id (PK), arac_id, yer_id, giris_zamani, cikis_zamani, ucret | arac_id → araclar, yer_id → park_yerleri |

4 tablo ve 3 yabancı anahtar (foreign key) vardır. Yabancı anahtarların çalışması için bağlantıdan sonra `PRAGMA foreign_keys = ON` çalıştırılır. Tüm sorgularda değerler `?` ile verilir (parametreli sorgu).

### VeriTabani metotları

| Metot | Açıklama |
|---|---|
| `arac_ekle`, `araclari_listele`, `plaka_ile_bul`, `arac_guncelle`, `arac_sil` | Araç ekleme, listeleme, arama, güncelleme, silme |
| `yerleri_listele`, `bos_yer_bul`, `yer_durum_guncelle` | Park yerlerini listeleme, boş yer bulma, dolu/boş yapma |
| `kayit_ac`, `aktif_kayit_bul`, `kayit_kapat`, `gecmis_kayitlar` | Giriş kaydı açma, içerideki aracın kaydını bulma, çıkışta kaydı kapatma, geçmişi listeleme |
| `tarife_getir`, `tarife_guncelle` | Araç türüne göre tarifeyi getirme ve güncelleme |

### Ücret hesabı (UcretHesaplayici)

- İlk saat için sabit ücret alınır.
- Sonraki her başlayan saat için saatlik ücret eklenir (ör. 2 saat 12 dakika = ilk saat + 2 saat).
- Sonuç aracın `ucret_katsayisi()` değeriyle çarpılır; abone araçlar ücret ödemez.

| Araç türü | İlk saat | Sonraki her saat |
|---|---|---|
| Otomobil | 50 TL | 30 TL |
| Motosiklet | 25 TL | 15 TL |
| Kamyonet | 80 TL | 45 TL |

---

## Üye 2: Araç sınıfları ve arayüz

### Araç sınıfları

| Sınıf | Özellikler | Metotlar |
|---|---|---|
| `Arac` | plaka, tur, sahip_adi, telefon | `plaka` (@property + setter), `ucret_katsayisi()` → 1 |
| `AboneArac(Arac)` | + abonelik_bitis | `ucret_katsayisi()` → abonelik geçerliyse 0 |

### Ekranlar

| Sekme | Ne yapılır |
|---|---|
| Giriş-Çıkış | Plaka girilerek araç girişi ve çıkışı yapılır; çıkışta süre ve ücret gösterilir. |
| Park Yerleri | Park yerleri boş (yeşil) ve dolu (kırmızı) olarak gösterilir. |
| Araçlar | Araç ekleme, listeleme, güncelleme ve silme (CRUD). |
| Geçmiş ve Tarifeler | Tamamlanan park kayıtları listelenir, tarifeler güncellenir. |

Kullanıcı girişleri doğrulanır, hatalar `try/except` ile yakalanıp mesaj kutusunda gösterilir.

---

## Üye 3: Park yerleri ve giriş-çıkış akışı

### ParkYeri

| Özellikler | Metotlar |
|---|---|
| yer_kodu, kat, durum | `dolu_mu` (@property), `doldur()`, `bosalt()` |

### OtoparkYonetici

| Metot | Ne yapar |
|---|---|
| `arac_girisi(plaka)` | Aracın kayıtlı olup olmadığını ve zaten içeride olup olmadığını kontrol eder, boş yer bulur, kayıt açar, yeri dolu yapar. |
| `arac_cikisi(plaka)` | Aracın kaydını bulur, süreyi ve ücreti hesaplar, kaydı kapatır, yeri boşaltır. |

Hatalı durumlarda (kayıtlı olmayan plaka, dolu otopark, içeride olmayan araç vb.) anlaşılır bir hata mesajı verilir.

---

## Kullanılan yapay zekâ araçları

| Araç | Ne için kullanıldı | Kullanan |
|---|---|---|
| Claude (Anthropic) | Veri tabanı sınıfı, veritabani.sql ve README taslağı | Üye 1 |
| | | Üye 2 |
| | | Üye 3 |
