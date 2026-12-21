
import customtkinter as ctk
from arayuz.araclar_ekrani import AraclarEkrani
from arayuz.park_yerleri_ekrani import ParkYerleriEkrani


class AnaPencere(ctk.CTk):

    def __init__(self, veritabani):
        super().__init__()

        self.veritabani = veritabani

        self.title("Otopark Yönetim Sistemi")
        self.geometry("1100x700")
        self.minsize(900, 600)

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.ana_baslik = ctk.CTkLabel(
            self,
            text="OTOPARK YÖNETİM SİSTEMİ",
            font=("Arial", 25, "bold")
        )
        self.ana_baslik.pack(pady=20)

        self.sekmeler = ctk.CTkTabview(self)
        self.sekmeler.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        self.sekmeler.add("Giriş-Çıkış")
        self.sekmeler.add("Park Yerleri")
        self.sekmeler.add("Araçlar")
        self.sekmeler.add("Geçmiş")

        self.sekmeleri_hazirla()

    def sekmeleri_hazirla(self):

        self.bos_ekran_olustur(
            self.sekmeler.tab("Giriş-Çıkış"),
            "Araç Giriş ve Çıkış İşlemleri"
        )

        self.park_yerleri_ekrani = ParkYerleriEkrani(
            self.sekmeler.tab("Park Yerleri"),
            self.veritabani
        )

        self.park_yerleri_ekrani.pack(
            fill="both",
            expand=True

        )

        # Araçlar ekranını veritabanına bağla
        self.araclar_ekrani = AraclarEkrani(
            self.sekmeler.tab("Araçlar"),
            self.veritabani
        )
        self.araclar_ekrani.pack(
            fill="both",
            expand=True
        )

        self.bos_ekran_olustur(
            self.sekmeler.tab("Geçmiş"),
            "Geçmiş Kayıtlar ve Tarifeler"
        )

    def bos_ekran_olustur(self, sekme, baslik):

        etiket = ctk.CTkLabel(
            sekme,
            text=baslik,
            font=("Arial", 22, "bold")
        )
        etiket.pack(pady=40)
