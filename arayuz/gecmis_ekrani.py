
import customtkinter as ctk
from tkinter import ttk, messagebox


class GecmisEkrani(ctk.CTkFrame):

    def __init__(self, parent, veritabani):
        super().__init__(parent)

        self.veritabani = veritabani

        self.ekrani_olustur()
        self.gecmis_yukle()
        self.tarifeleri_yukle()

    def ekrani_olustur(self):

        baslik = ctk.CTkLabel(
            self,
            text="GEÇMİŞ KAYITLAR VE TARİFELER",
            font=("Arial", 24, "bold")
        )
        baslik.pack(pady=15)

        # Geçmiş kayıtlar
        ctk.CTkLabel(
            self,
            text="OTOPARK GEÇMİŞİ",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        tablo_frame = ctk.CTkFrame(self)
        tablo_frame.pack(fill="both", expand=True, padx=20, pady=10)

        sutunlar = (
            "plaka",
            "giris",
            "cikis",
            "ucret"
        )

        self.gecmis_tablo = ttk.Treeview(
            tablo_frame,
            columns=sutunlar,
            show="headings",
            height=6
        )

        self.gecmis_tablo.heading("plaka", text="Plaka")
        self.gecmis_tablo.heading("giris", text="Giriş Zamanı")
        self.gecmis_tablo.heading("cikis", text="Çıkış Zamanı")
        self.gecmis_tablo.heading("ucret", text="Ücret")

        self.gecmis_tablo.column("plaka", width=120)
        self.gecmis_tablo.column("giris", width=200)
        self.gecmis_tablo.column("cikis", width=200)
        self.gecmis_tablo.column("ucret", width=100)

        self.gecmis_tablo.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        ctk.CTkButton(
            self,
            text="Geçmişi Yenile",
            command=self.gecmis_yukle
        ).pack(pady=5)

        # Tarifeler
        ctk.CTkLabel(
            self,
            text="ARAÇ TARİFELERİ",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        tarife_frame = ctk.CTkFrame(self)
        tarife_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            tarife_frame,
            text="Araç Türü"
        ).grid(row=0, column=0, padx=10, pady=10)

        self.tur_secim = ctk.CTkOptionMenu(
            tarife_frame,
            values=["otomobil", "motosiklet", "kamyonet"],
            command=self.tarife_sec
        )
        self.tur_secim.grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(
            tarife_frame,
            text="İlk Saat Ücreti"
        ).grid(row=1, column=0, padx=10, pady=10)

        self.ilk_saat_giris = ctk.CTkEntry(
            tarife_frame,
            placeholder_text="İlk saat ücreti"
        )
        self.ilk_saat_giris.grid(row=1, column=1, padx=10, pady=10)

        ctk.CTkLabel(
            tarife_frame,
            text="Saatlik Ücret"
        ).grid(row=1, column=2, padx=10, pady=10)

        self.saatlik_giris = ctk.CTkEntry(
            tarife_frame,
            placeholder_text="Saatlik ücret"
        )
        self.saatlik_giris.grid(row=1, column=3, padx=10, pady=10)

        ctk.CTkButton(
            tarife_frame,
            text="Tarifeyi Güncelle",
            command=self.tarife_guncelle
        ).grid(row=1, column=4, padx=15, pady=10)

    # Geçmiş kayıtları yükleme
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

    # Seçilen araç türünün tarifesini getirme
    def tarife_sec(self, secilen_tur):

        try:
            tarife = self.veritabani.tarife_getir(secilen_tur)

            if tarife:
                self.ilk_saat_giris.delete(0, "end")
                self.ilk_saat_giris.insert(
                    0,
                    str(tarife["ilk_saat_ucreti"])
                )

                self.saatlik_giris.delete(0, "end")
                self.saatlik_giris.insert(
                    0,
                    str(tarife["saatlik_ucret"])
                )

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    # Tarifeyi güncelleme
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

