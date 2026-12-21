
from veritabani import VeriTabani
from arayuz.ana_pencere import AnaPencere


if __name__ == "__main__":

    veritabani = VeriTabani()

    uygulama = AnaPencere(veritabani)

    uygulama.mainloop()
