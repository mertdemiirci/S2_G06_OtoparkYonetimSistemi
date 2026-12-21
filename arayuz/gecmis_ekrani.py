
import customtkinter as ctk
from tkinter import ttk, messagebox


class GecmisEkrani(ctk.CTkFrame):

    def __init__(self, parent, veritabani):
        super().__init__(parent, fg_color="#0B1220")

        self.veritabani = veritabani

        self.ekrani_olustur()
        self.gecmis_yukle()
        self.tarifeleri_yukle()

    def ekrani_olustur(self):

        ctk.CTkLabel(
            self,
            text="GEÇMİŞ KAYITLAR VE TARİFELER",
            font=("Arial", 25, "bold"),
            text_color="#F8FAFC"
        ).pack(pady=(15, 5))

        ctk.CTkLabel(
            self,
            text="OTOPARK GEÇMİŞİ",
            font=("Arial", 17, "bold"),
            text_color="#60A5FA"
        ).pack(pady=5)

        tablo_frame = ctk.CTkFrame(
            self,
            fg_color="#151F30",
            corner_radius=12
        )
        tablo_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=8
        )

        sutunlar = ("plaka", "giris", "cikis", "ucret")

        stil = ttk.Style()
        stil.theme_use("clam")

        stil.configure(
            "Treeview",
            background="#111B2C",
            foreground="#F8FAFC",
            fieldbackground="#111B2C",
            rowheight=32,
            font=("Arial", 10),
            borderwidth=0
        )

        stil.configure(
            "Treeview.Heading",
            background="#1E293B",
            foreground="#60A5FA",
            font=("Arial", 10, "bold"),
            relief="flat"
        )

        stil.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "#FFFFFF")]
        )

        self.gecmis_tablo = ttk.Treeview(
            tablo_frame,
            columns=sutunlar,
            show="headings",
            height=5
        )

        basliklar = {
            "plaka": "PLAKA",
            "giris": "GİRİŞ ZAMANI",
            "cikis": "ÇIKIŞ ZAMANI",
            "ucret": "ÜCRET"
        }

        for sutun, yazi in basliklar.items():
            self.gecmis_tablo.heading(sutun, text=yazi)

        self.gecmis_tablo.column(
            "plaka", width=130, anchor="center"
        )
        self.gecmis_tablo.column(
            "giris", width=220, anchor="center"
        )
        self.gecmis_tablo.column(
            "cikis", width=220, anchor="center"
        )
        self.gecmis_tablo.column(
            "ucret", width=120, anchor="center"
        )

        self.gecmis_tablo.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        ctk.CTkButton(
            self,
            text="GEÇMİŞİ YENİLE",
            width=180,
            height=35,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.gecmis_yukle
        ).pack(pady=5)

        ctk.CTkLabel(
            self,
            text="ARAÇ TARİFELERİ",
            font=("Arial", 17, "bold"),
            text_color="#60A5FA"
        ).pack(pady=(10, 5))

        tarife_frame = ctk.CTkFrame(
            self,
            fg_color="#151F30",
            corner_radius=12
        )
        tarife_frame.pack(
            fill="x",
            padx=25,
            pady=(5, 15)
        )

        etiket_ayari = {
            "font": ("Arial", 12, "bold"),
            "text_color": "#CBD5E1"
        }

        ctk.CTkLabel(
            tarife_frame,
            text="Araç Türü",
            **etiket_ayari
        ).grid(row=0, column=0, padx=15, pady=15)

        self.tur_secim = ctk.CTkOptionMenu(
            tarife_frame,
            values=["otomobil", "motosiklet", "kamyonet"],
            command=self.tarife_sec,
            fg_color="#2563EB",
            button_color="#1D4ED8",
            button_hover_color="#1E40AF"
        )
        self.tur_secim.grid(
            row=0, column=1, padx=10, pady=15
        )

        ctk.CTkLabel(
            tarife_frame,
            text="İlk Saat Ücreti",
            **etiket_ayari
        ).grid(row=1, column=0, padx=15, pady=12)

        self.ilk_saat_giris = ctk.CTkEntry(
            tarife_frame,
            width=150,
            placeholder_text="Ücret (TL)",
            fg_color="#0B1220",
            border_color="#334155",
            text_color="#F8FAFC"
        )
        self.ilk_saat_giris.grid(
            row=1, column=1, padx=10, pady=12
        )

        ctk.CTkLabel(
            tarife_frame,
            text="Saatlik Ücret",
            **etiket_ayari
        ).grid(row=1, column=2, padx=15, pady=12)

        self.saatlik_giris = ctk.CTkEntry(
            tarife_frame,
            width=150,
            placeholder_text="Ücret (TL)",
            fg_color="#0B1220",
            border_color="#334155",
            text_color="#F8FAFC"
        )
        self.saatlik_giris.grid(
            row=1, column=3, padx=10, pady=12
        )

        ctk.CTkButton(
            tarife_frame,
            text="TARİFEYİ GÜNCELLE",
            width=170,
            height=38,
            fg_color="#16A34A",
            hover_color="#15803D",
            command=self.tarife_guncelle
        ).grid(row=1, column=4, padx=15, pady=12)

    def gecmis_yukle(self):

        try:
            for satir in self.gecmis_tablo.get_children():
                self.gecmis_tablo.delete(satir)

            kayitlar = self.veritabani.gecmis_kayitlar()

            for kayit in kayitlar:
                self.gecmis_tablo.insert(
                    "",
                    "end",
                    values=(
                        kayit["plaka"],
                        kayit["giris_zamani"],
                        kayit["cikis_zamani"],
                        f'{kayit["ucret"]} TL'
                    )
                )

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def tarife_sec(self, secilen_tur):

        try:
            tarife = self.veritabani.tarife_getir(secilen_tur)

            if tarife:
                self.ilk_saat_giris.delete(0, "end")
                self.ilk_saat_giris.insert(
                    0, str(tarife["ilk_saat_ucreti"])
                )

                self.saatlik_giris.delete(0, "end")
                self.saatlik_giris.insert(
                    0, str(tarife["saatlik_ucret"])
                )

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def tarife_guncelle(self):

        try:
            tur = self.tur_secim.get()

            ilk_saat = float(self.ilk_saat_giris.get())
            saatlik = float(self.saatlik_giris.get())

            if ilk_saat < 0 or saatlik < 0:
                messagebox.showwarning(
                    "Uyarı",
                    "Ücretler negatif olamaz."
                )
                return

            self.veritabani.tarife_guncelle(
                tur,
                ilk_saat,
                saatlik
            )

            messagebox.showinfo(
                "Başarılı",
                "Tarife başarıyla güncellendi."
            )

        except ValueError:
            messagebox.showerror(
                "Hata",
                "Lütfen geçerli sayısal ücretler girin."
            )

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def tarifeleri_yukle(self):
        self.tarife_sec(self.tur_secim.get())
