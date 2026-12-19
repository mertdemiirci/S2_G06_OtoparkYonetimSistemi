import math


class UcretHesaplayici:
    def __init__(self, veritabani):
        self.veritabani = veritabani

    def hesapla(self, arac, sure_saat):
        tarife = self.veritabani.tarife_getir(arac.tur)
        if tarife is None:
            raise ValueError("Bu araç türü için tarife bulunamadı.")

        if sure_saat <= 1:
            ucret = tarife["ilk_saat_ucreti"]
        else:
            ek_saat = math.ceil(sure_saat - 1)
            ucret = tarife["ilk_saat_ucreti"] + ek_saat * tarife["saatlik_ucret"]

        return ucret * arac.ucret_katsayisi()
