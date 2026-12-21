# Otopark Yonetim Sistemi - Sinif Diyagrami

```mermaid
classDiagram
    class Arac {
        +plaka
        +tur
        +sahip_adi
        +telefon
        +ucret_katsayisi()
    }
    class AboneArac {
        +abonelik_bitis
        +ucret_katsayisi()
    }
    class ParkYeri {
        +yer_kodu
        +kat
        +durum
        +dolu_mu
        +doldur()
        +bosalt()
    }
    class VeriTabani {
        +arac_ekle()
        +araclari_listele()
        +arac_guncelle()
        +arac_sil()
        +bos_yer_bul()
        +kayit_ac()
        +aktif_kayit_bul()
        +kayit_kapat()
        +gecmis_kayitlar()
        +tarife_getir()
    }
    class UcretHesaplayici {
        -veritabani
        +hesapla(arac, sure_saat)
    }
    class OtoparkYonetici {
        -veritabani
        -ucret_hesaplayici
        +arac_girisi(plaka)
        +arac_cikisi(plaka)
    }
    class AnaPencere
    class GirisCikisEkrani
    class ParkYerleriEkrani
    class AraclarEkrani
    class GecmisEkrani

    Arac <|-- AboneArac
    OtoparkYonetici --> VeriTabani
    OtoparkYonetici --> UcretHesaplayici
    OtoparkYonetici ..> ParkYeri : park yeri kaydini yonetir
    UcretHesaplayici --> VeriTabani
    AnaPencere --> OtoparkYonetici
    AnaPencere --> GirisCikisEkrani
    AnaPencere --> ParkYerleriEkrani
    AnaPencere --> AraclarEkrani
    AnaPencere --> GecmisEkrani
    GirisCikisEkrani --> OtoparkYonetici
    AraclarEkrani --> VeriTabani
    ParkYerleriEkrani --> VeriTabani
    GecmisEkrani --> VeriTabani
```
