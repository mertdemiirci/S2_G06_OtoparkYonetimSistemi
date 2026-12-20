
from datetime import date


class Arac:
    def __init__(self, plaka, tur, sahip_adi, telefon):
        self.plaka = plaka
        self.tur = tur
        self.sahip_adi = sahip_adi
        self.telefon = telefon

    @property
    def plaka(self):
        return self._plaka

    @plaka.setter
    def plaka(self, deger):
        if not deger or not deger.strip():
            raise ValueError("Plaka boş bırakılamaz!")

        self._plaka = deger.strip().upper()

    def ucret_katsayisi(self):
        return 1


class AboneArac(Arac):
    def __init__(self, plaka, tur, sahip_adi, telefon, abonelik_bitis):
        super().__init__(plaka, tur, sahip_adi, telefon)
        self.abonelik_bitis = abonelik_bitis

    def ucret_katsayisi(self):
        if not self.abonelik_bitis:
            return 1

        bitis_tarihi = date.fromisoformat(self.abonelik_bitis)

        if date.today() <= bitis_tarihi:
            return 0

        return 1

