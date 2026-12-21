from datetime import datetime
from modeller.arac import Arac, AboneArac
from modeller.ucret import UcretHesaplayici


class OtoparkYonetici:
    """Araçların otoparka giriş ve çıkış süreçlerini yönetir."""

    def __init__(self, veritabani):
        self.veritabani = veritabani
        self.ucret_hesaplayici = UcretHesaplayici(veritabani)
        self.on_change = None

    @staticmethod
    def _arac_nesnesi(kayit):
        if kayit["abone"]:
            return AboneArac(
                kayit["plaka"], kayit["tur"], kayit["sahip_adi"],
                kayit["telefon"], kayit["abonelik_bitis"]
            )
        return Arac(kayit["plaka"], kayit["tur"], kayit["sahip_adi"], kayit["telefon"])

    def arac_girisi(self, plaka):
        plaka = (plaka or "").strip().upper()
        if not plaka:
            raise ValueError("Lütfen araç plakası giriniz.")

        arac = self.veritabani.plaka_ile_bul(plaka)
        if arac is None:
            raise ValueError("Bu plakaya kayıtlı araç bulunamadı. Önce Araçlar sekmesinden ekleyiniz.")
        if self.veritabani.aktif_kayit_bul(arac["arac_id"]):
            raise ValueError("Bu araç zaten otoparkta görünüyor.")

        yer = self.veritabani.bos_yer_bul()
        if yer is None:
            raise ValueError("Otoparkta boş yer bulunmuyor.")

        zaman = datetime.now().isoformat(timespec="seconds")
        self.veritabani.kayit_ac(arac["arac_id"], yer["yer_id"], zaman)
        self.veritabani.yer_durum_guncelle(yer["yer_id"], "dolu")
        if self.on_change:
            self.on_change()
        return f"{plaka} plakalı araç giriş yaptı.\nPark yeri: {yer['yer_kodu']}\nGiriş zamanı: {zaman}"

    def arac_cikisi(self, plaka):
        plaka = (plaka or "").strip().upper()
        if not plaka:
            raise ValueError("Lütfen araç plakası giriniz.")

        arac = self.veritabani.plaka_ile_bul(plaka)
        if arac is None:
            raise ValueError("Bu plakaya kayıtlı araç bulunamadı.")

        aktif = self.veritabani.aktif_kayit_bul(arac["arac_id"])
        if aktif is None:
            raise ValueError("Bu araç otoparkta görünmüyor.")

        cikis = datetime.now()
        giris = datetime.fromisoformat(aktif["giris_zamani"])
        sure_saat = max((cikis - giris).total_seconds() / 3600, 0)
        arac_nesnesi = self._arac_nesnesi(arac)
        ucret = self.ucret_hesaplayici.hesapla(arac_nesnesi, sure_saat)

        cikis_metni = cikis.isoformat(timespec="seconds")
        self.veritabani.kayit_kapat(aktif["kayit_id"], cikis_metni, ucret)
        self.veritabani.yer_durum_guncelle(aktif["yer_id"], "bos")
        if self.on_change:
            self.on_change()
        dakika = int((cikis - giris).total_seconds() // 60)
        return (
            f"{plaka} plakalı araç çıkış yaptı.\n"
            f"Park süresi: {dakika} dakika\n"
            f"Ödenecek ücret: {ucret:.2f} TL"
        )
