
import customtkinter as ctk
from tkinter import messagebox


class ParkYerleriEkrani(ctk.CTkFrame):

    def __init__(self, parent, veritabani):
        super().__init__(parent, fg_color="#0B1220")

        self.veritabani = veritabani
        self.park_kutulari = []

        self.ekrani_olustur()

    def ekrani_olustur(self):

        self.baslik = ctk.CTkLabel(
            self,
            text="PARK YERLERİ",
            font=("Arial", 25, "bold"),
            text_color="#F8FAFC"
        )
        self.baslik.pack(pady=(25, 10))

        self.sayac = ctk.CTkLabel(
            self,
            text="Doluluk: 0/0",
            font=("Arial", 18, "bold"),
            text_color="#60A5FA"
        )
        self.sayac.pack(pady=10)

        aciklama_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        aciklama_frame.pack(pady=10)

        ctk.CTkLabel(
            aciklama_frame,
            text="● BOŞ",
            font=("Arial", 14, "bold"),
            text_color="#22C55E"
        ).pack(side="left", padx=15)

        ctk.CTkLabel(
            aciklama_frame,
            text="● DOLU",
            font=("Arial", 14, "bold"),
            text_color="#EF4444"
        ).pack(side="left", padx=15)

        self.kutular_frame = ctk.CTkFrame(
            self,
            fg_color="#151F30",
            corner_radius=15
        )
        self.kutular_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        self.yenile_buton = ctk.CTkButton(
            self,
            text="↻  YERLERİ YENİLE",
            width=200,
            height=40,
            corner_radius=10,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            font=("Arial", 13, "bold"),
            command=self.park_yerlerini_yukle
        )
        self.yenile_buton.pack(pady=(5, 20))

        self.park_yerlerini_yukle()

    def park_yerlerini_yukle(self):

        try:
            for widget in self.kutular_frame.winfo_children():
                widget.destroy()

            self.park_kutulari.clear()

            yerler = self.veritabani.yerleri_listele()

            toplam = len(yerler)
            dolu = 0

            for i, yer in enumerate(yerler):

                durum = yer["durum"]

                if durum == "bos":
                    renk = "#166534"
                    yazi = "BOŞ"
                else:
                    renk = "#991B1B"
                    yazi = "DOLU"
                    dolu += 1

                kutu = ctk.CTkFrame(
                    self.kutular_frame,
                    fg_color=renk,
                    corner_radius=12,
                    border_width=1,
                    border_color="#334155"
                )

                kutu.grid(
                    row=i // 5,
                    column=i % 5,
                    padx=12,
                    pady=12,
                    sticky="nsew"
                )

                ctk.CTkLabel(
                    kutu,
                    text="P",
                    font=("Arial", 13, "bold"),
                    text_color="#FFFFFF"
                ).pack(pady=(10, 0))

                ctk.CTkLabel(
                    kutu,
                    text=yer["yer_kodu"],
                    font=("Arial", 19, "bold"),
                    text_color="#FFFFFF"
                ).pack(pady=(3, 5))

                ctk.CTkLabel(
                    kutu,
                    text=yazi,
                    font=("Arial", 13, "bold"),
                    text_color="#FFFFFF"
                ).pack(pady=(0, 10))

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
