
import customtkinter as ctk

from arayuz.araclar_ekrani import AraclarEkrani
from arayuz.park_yerleri_ekrani import ParkYerleriEkrani
from arayuz.giris_cikis_ekrani import GirisCikisEkrani
from arayuz.gecmis_ekrani import GecmisEkrani


class AnaPencere(ctk.CTk):

    def __init__(self, veritabani, otopark_yonetici):
        super().__init__()

        self.veritabani = veritabani
        self.otopark_yonetici = otopark_yonetici

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("ParkMaster | Otopark Yönetim Sistemi")
        self.geometry("1250x780")
        self.minsize(1050, 650)
        self.configure(fg_color="#0B1220")

        self.arayuz_olustur()

    def arayuz_olustur(self):

        self.ana_frame = ctk.CTkFrame(
            self, fg_color="transparent"
        )
        self.ana_frame.pack(fill="both", expand=True)

        self.sol_menu = ctk.CTkFrame(
            self.ana_frame,
            width=220,
            fg_color="#111B2C",
            corner_radius=0
        )
        self.sol_menu.pack(side="left", fill="y")
        self.sol_menu.pack_propagate(False)

        ctk.CTkLabel(
            self.sol_menu,
            text="PARKMASTER",
            font=("Arial", 23, "bold"),
            text_color="#60A5FA"
        ).pack(pady=(35, 5))

        ctk.CTkLabel(
            self.sol_menu,
            text="PARK YÖNETİM SİSTEMİ",
            font=("Arial", 10),
            text_color="#94A3B8"
        ).pack(pady=(0, 35))

        self.menu_buton("▦   Giriş - Çıkış", "giris")
        self.menu_buton("▣   Park Yerleri", "park")
        self.menu_buton("▤   Araç Yönetimi", "arac")
        self.menu_buton("◷   Geçmiş & Tarifeler", "gecmis")

        ctk.CTkButton(
            self.sol_menu,
            text="⏻   ÇIKIŞ",
            height=48,
            anchor="w",
            corner_radius=9,
            fg_color="#991B1B",
            hover_color="#B91C1C",
            text_color="#FFFFFF",
            font=("Arial", 14, "bold"),
            command=self.destroy
        ).pack(side="bottom", fill="x", padx=12, pady=(6, 20))

        ctk.CTkLabel(
            self.sol_menu,
            text="MBP 207 PROJESİ\nOtopark Yönetim Sistemi",
            font=("Arial", 10),
            text_color="#64748B"
        ).pack(side="bottom", pady=25)

        self.icerik_frame = ctk.CTkFrame(
            self.ana_frame,
            fg_color="#0B1220",
            corner_radius=0
        )
        self.icerik_frame.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.ust_frame = ctk.CTkFrame(
            self.icerik_frame,
            fg_color="#151F30",
            height=85,
            corner_radius=12
        )
        self.ust_frame.pack(
            fill="x",
            padx=20,
            pady=(20, 10)
        )
        self.ust_frame.pack_propagate(False)

        ctk.CTkLabel(
            self.ust_frame,
            text="OTOPARK YÖNETİM PANELİ",
            font=("Arial", 23, "bold"),
            text_color="#F8FAFC"
        ).pack(side="left", padx=25, pady=20)

        ctk.CTkLabel(
            self.ust_frame,
            text="Yönetici Paneli",
            font=("Arial", 13),
            text_color="#94A3B8"
        ).pack(side="right", padx=25)

        self.ekran_frame = ctk.CTkFrame(
            self.icerik_frame,
            fg_color="#0B1220",
            corner_radius=12
        )
        self.ekran_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(10, 20)
        )

        self.giris_cikis_ekrani = GirisCikisEkrani(
            self.ekran_frame,
            self.veritabani,
            self.otopark_yonetici
        )

        self.park_yerleri_ekrani = ParkYerleriEkrani(
            self.ekran_frame,
            self.veritabani
        )

        self.araclar_ekrani = AraclarEkrani(
            self.ekran_frame,
            self.veritabani
        )

        self.gecmis_ekrani = GecmisEkrani(
            self.ekran_frame,
            self.veritabani
        )

        self.otopark_yonetici.on_change = self.ekranlari_yenile

        self.ekran_goster(self.giris_cikis_ekrani)

    def menu_buton(self, yazi, ekran):

        buton = ctk.CTkButton(
            self.sol_menu,
            text=yazi,
            height=48,
            anchor="w",
            corner_radius=9,
            fg_color="transparent",
            hover_color="#24344D",
            text_color="#CBD5E1",
            font=("Arial", 14),
            command=lambda: self.menu_sec(ekran)
        )
        buton.pack(fill="x", padx=12, pady=6)

    def menu_sec(self, ekran):

        ekranlar = {
            "giris": self.giris_cikis_ekrani,
            "park": self.park_yerleri_ekrani,
            "arac": self.araclar_ekrani,
            "gecmis": self.gecmis_ekrani
        }

        self.ekran_goster(ekranlar[ekran])

    def ekran_goster(self, secilen_ekran):

        for ekran in (
            self.giris_cikis_ekrani,
            self.park_yerleri_ekrani,
            self.araclar_ekrani,
            self.gecmis_ekrani
        ):
            ekran.pack_forget()

        secilen_ekran.pack(fill="both", expand=True)

    def ekranlari_yenile(self):
        self.park_yerleri_ekrani.park_yerlerini_yukle()
        self.gecmis_ekrani.gecmis_yukle()
