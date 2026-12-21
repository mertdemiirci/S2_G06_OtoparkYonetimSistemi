
import customtkinter as ctk
from tkinter import messagebox


class ParkYerleriEkrani(ctk.CTkFrame):

    def __init__(self, parent, veritabani):
        super().__init__(parent)

        self.veritabani = veritabani
        self.park_kutulari = []

        self.baslik = ctk.CTkLabel(
            self,
            text="PARK YERLERİ",
            font=("Arial", 24, "bold")
        )
        self.baslik.pack(pady=15)

        self.sayac = ctk.CTkLabel(
            self,
            text="Doluluk: 0/0",
            font=("Arial", 18, "bold")
        )
        self.sayac.pack(pady=10)

        self.aciklama = ctk.CTkLabel(
            self,
            text="Yeşil: Boş       Kırmızı: Dolu",
            font=("Arial", 14)
        )
        self.aciklama.pack(pady=5)

        self.kutular_frame = ctk.CTkFrame(self)
        self.kutular_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        self.yenile_buton = ctk.CTkButton(
            self,
            text="Yenile",
            command=self.park_yerlerini_yukle
        )
        self.yenile_buton.pack(pady=10)

        self.park_yerlerini_yukle()

    def park_yerlerini_yukle(self):

        try:
            for widget in self.kutular_frame.winfo_children():
                widget.destroy()

            yerler = self.veritabani.yerleri_listele()

            toplam = len(yerler)
            dolu = 0

            for i, yer in enumerate(yerler):

                durum = yer["durum"]

                if durum == "bos":
                    renk = "#27AE60"
                    yazi = "BOŞ"
                else:
                    renk = "#C0392B"
                    yazi = "DOLU"
                    dolu += 1

                kutu = ctk.CTkFrame(
                    self.kutular_frame,
                    fg_color=renk,
                    corner_radius=10
                )

                kutu.grid(
                    row=i // 5,
                    column=i % 5,
                    padx=15,
                    pady=15,
                    sticky="nsew"
                )

                ctk.CTkLabel(
                    kutu,
                    text=yer["yer_kodu"],
                    font=("Arial", 18, "bold"),
                    text_color="white"
                ).pack(pady=(15, 5))

                ctk.CTkLabel(
                    kutu,
                    text=yazi,
                    font=("Arial", 14, "bold"),
                    text_color="white"
                ).pack(pady=(5, 15))

                self.park_kutulari.append(kutu)

            for sutun in range(5):
                self.kutular_frame.grid_columnconfigure(
                    sutun,
                    weight=1
                )

            self.sayac.configure(
                text=f"Doluluk: {dolu}/{toplam} dolu"
            )

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

