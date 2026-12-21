class ParkYeri:
    """Otoparktaki tek bir park yerini temsil eder."""

    def __init__(self, yer_kodu, kat, durum="bos"):
        self.yer_kodu = yer_kodu
        self.kat = int(kat)
        self.durum = durum

    @property
    def dolu_mu(self):
        return self.durum == "dolu"

    def doldur(self):
        if self.dolu_mu:
            raise ValueError("Park yeri zaten dolu.")
        self.durum = "dolu"

    def bosalt(self):
        if not self.dolu_mu:
            raise ValueError("Park yeri zaten boş.")
        self.durum = "bos"

    def __str__(self):
        return f"{self.yer_kodu} - {'DOLU' if self.dolu_mu else 'BOŞ'}"
