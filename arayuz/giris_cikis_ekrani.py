
import customtkinter as ctk
from tkinter import messagebox


class GirisCikisEkrani(ctk.CTkFrame):

    def __init__(self, parent, veritabani, otopark_yonetici=None):
        super().__init__(parent)

        self.veritabani = veritabani
        self.otopark_yonetici = otopark_yonetici

        self.ekrani_olustur()

    def ekrani_olustur(self):

        baslik = ctk.CTkLabel(
            self,
            text="ARAÇ GİRİŞ - ÇIKIŞ",
            font=("Arial", 25, "bold")
        )
        baslik.pack(pady=30)

        form = ctk.CTkFrame(self)
        form.pack(padx=30, pady=20)

        ctk.CTkLabel(
            form,
            text="Araç Plakası:",
            font=("Arial", 16)
        ).pack(pady=10)

        self.plaka_giris = ctk.CTkEntry(
            form,
            width=300,
            height=40,
            placeholder_text="Örn: 35ABC123"
        )
        self.plaka_giris.pack(padx=20, pady=10)

        butonlar = ctk.CTkFrame(self)
        butonlar.pack(pady=20)

        self.giris_buton = ctk.CTkButton(
            butonlar,
            text="ARAÇ GİRİŞ",
            width=180,
            height=45,
            fg_color="#27AE60",
            hover_color="#1E8449",
            command=self.arac_girisi
        )
        self.giris_buton.pack(side="left", padx=10)

        self.cikis_buton = ctk.CTkButton(
            butonlar,
            text="ARAÇ ÇIKIŞ",
            width=180,
            height=45,
            fg_color="#C0392B",
            hover_color="#922B21",
            command=self.arac_cikisi
        )
        self.cikis_buton.pack(side="left", padx=10)

        self.sonuc_alani = ctk.CTkTextbox(
            self,
            width=600,
            height=180
        )
        self.sonuc_alani.pack(padx=30, pady=20)

        self.sonuc_yaz("Araç giriş veya çıkış işlemi için plaka giriniz.")

    def sonuc_yaz(self, mesaj):

        self.sonuc_alani.configure(state="normal")
        self.sonuc_alani.delete("1.0", "end")
        self.sonuc_alani.insert("1.0", mesaj)
        self.sonuc_alani.configure(state="disabled")

    def arac_girisi(self):

        try:
            plaka = self.plaka_giris.get().strip().upper()

            if not plaka:
                messagebox.showwarning(
                    "Uyarı",
                    "Lütfen araç plakası giriniz."
                )
                return

            if self.otopark_yonetici is None:
                messagebox.showinfo(
                    "Bilgi",
                    "Giriş işlemi Üye 3'ün OtoparkYonetici sınıfı tamamlandığında aktif olacaktır."
                )
                return

            sonuc = self.otopark_yonetici.arac_girisi(plaka)

            self.sonuc_yaz(str(sonuc))

        except Exception as hata:
            messagebox.showerror("Giriş Hatası", str(hata))

    def arac_cikisi(self):

        try:
            plaka = self.plaka_giris.get().strip().upper()

            if not plaka:
                messagebox.showwarning(
                    "Uyarı",
                    "Lütfen araç plakası giriniz."
                )
                return

            if self.otopark_yonetici is None:
                messagebox.showinfo(
                    "Bilgi",
                    "Çıkış işlemi Üye 3'ün OtoparkYonetici sınıfı tamamlandığında aktif olacaktır."
                )
                return

            sonuc = self.otopark_yonetici.arac_cikisi(plaka)

            self.sonuc_yaz(str(sonuc))

        except Exception as hata:
            messagebox.showerror("Çıkış Hatası", str(hata))

