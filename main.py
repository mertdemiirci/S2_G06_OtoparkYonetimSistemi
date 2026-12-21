
from veritabani import VeriTabani
from modeller.otopark import OtoparkYonetici
from arayuz.ana_pencere import AnaPencere


if __name__ == "__main__":

    veritabani = VeriTabani()

    otopark_yonetici = OtoparkYonetici(veritabani)

    uygulama = AnaPencere(veritabani, otopark_yonetici)

    uygulama.mainloop()
