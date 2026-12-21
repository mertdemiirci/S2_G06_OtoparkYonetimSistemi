
import customtkinter as ctk
from tkinter import ttk, messagebox


class AraclarEkrani(ctk.CTkFrame):

    def __init__(self, parent, veritabani):
        super().__init__(parent, fg_color="#0B1220")

        self.veritabani = veritabani
        self.secili_arac_id = None

        self.ekrani_olustur()
        self.araclari_yukle()

    def ekrani_olustur(self):

        baslik = ctk.CTkLabel(
            self,
            text="ARAÇ YÖNETİMİ",
            font=("Arial", 25, "bold"),
            text_color="#F8FAFC"
        )
        baslik.pack(pady=(20, 10))

        form = ctk.CTkFrame(
            self,
            fg_color="#151F30",
            corner_radius=15
        )
        form.pack(fill="x", padx=25, pady=10)

        etiket_ayari = {
            "font": ("Arial", 13, "bold"),
            "text_color": "#CBD5E1"
        }

        ctk.CTkLabel(
            form, text="Plaka", **etiket_ayari
        ).grid(row=0, column=0, padx=10, pady=15)

        self.plaka_giris = ctk.CTkEntry(
            form,
            width=180,
            placeholder_text="35ABC123",
            fg_color="#0B1220",
            border_color="#334155",
            text_color="#F8FAFC"
        )
        self.plaka_giris.grid(row=0, column=1, padx=10, pady=15)

        ctk.CTkLabel(
            form, text="Araç Türü", **etiket_ayari
        ).grid(row=0, column=2, padx=10, pady=15)

        self.tur_secim = ctk.CTkOptionMenu(
            form,
            width=180,
            values=["otomobil", "motosiklet", "kamyonet"],
            fg_color="#2563EB",
            button_color="#1D4ED8",
            button_hover_color="#1E40AF"
        )
        self.tur_secim.grid(row=0, column=3, padx=10, pady=15)

        ctk.CTkLabel(
            form, text="Sahip Adı", **etiket_ayari
        ).grid(row=1, column=0, padx=10, pady=15)

        self.sahip_giris = ctk.CTkEntry(
            form,
            width=180,
            placeholder_text="Ad Soyad",
            fg_color="#0B1220",
            border_color="#334155",
            text_color="#F8FAFC"
        )
        self.sahip_giris.grid(row=1, column=1, padx=10, pady=15)

        ctk.CTkLabel(
            form, text="Telefon", **etiket_ayari
        ).grid(row=1, column=2, padx=10, pady=15)

        self.telefon_giris = ctk.CTkEntry(
            form,
            width=180,
            placeholder_text="05XXXXXXXXX",
            fg_color="#0B1220",
            border_color="#334155",
            text_color="#F8FAFC"
        )
        self.telefon_giris.grid(row=1, column=3, padx=10, pady=15)

        butonlar = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        butonlar.pack(pady=10)

        ctk.CTkButton(
            butonlar,
            text="ARAÇ EKLE",
            width=130,
            height=40,
            corner_radius=9,
            fg_color="#16A34A",
            hover_color="#15803D",
            command=self.arac_ekle
        ).pack(side="left", padx=7)

        ctk.CTkButton(
            butonlar,
            text="GÜNCELLE",
            width=130,
            height=40,
            corner_radius=9,
            fg_color="#2563EB",
            hover_color="#1D4ED8",
            command=self.arac_guncelle
        ).pack(side="left", padx=7)

        ctk.CTkButton(
            butonlar,
            text="SİL",
            width=130,
            height=40,
            corner_radius=9,
            fg_color="#DC2626",
            hover_color="#B91C1C",
            command=self.arac_sil
        ).pack(side="left", padx=7)

        ctk.CTkButton(
            butonlar,
            text="TEMİZLE",
            width=130,
            height=40,
            corner_radius=9,
            fg_color="#475569",
            hover_color="#334155",
            command=self.form_temizle
        ).pack(side="left", padx=7)

        tablo_frame = ctk.CTkFrame(
            self,
            fg_color="#151F30",
            corner_radius=12
        )
        tablo_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        sutunlar = ("id", "plaka", "tur", "sahip", "telefon")

        stil = ttk.Style()
        stil.theme_use("clam")

        stil.configure(
            "Treeview",
            background="#111B2C",
            foreground="#F8FAFC",
            fieldbackground="#111B2C",
            rowheight=35,
            font=("Arial", 11),
            borderwidth=0
        )

        stil.configure(
            "Treeview.Heading",
            background="#1E293B",
            foreground="#60A5FA",
            font=("Arial", 11, "bold"),
            relief="flat"
        )

        stil.map(
            "Treeview",
            background=[("selected", "#2563EB")],
            foreground=[("selected", "#FFFFFF")]
        )

        self.tablo = ttk.Treeview(
            tablo_frame,
            columns=sutunlar,
            show="headings"
        )

        basliklar = {
            "id": "ID",
            "plaka": "PLAKA",
            "tur": "ARAÇ TÜRÜ",
            "sahip": "SAHİP ADI",
            "telefon": "TELEFON"
        }

        for sutun, yazi in basliklar.items():
            self.tablo.heading(sutun, text=yazi)

        self.tablo.column("id", width=60, anchor="center")
        self.tablo.column("plaka", width=140, anchor="center")
        self.tablo.column("tur", width=140, anchor="center")
        self.tablo.column("sahip", width=200, anchor="center")
        self.tablo.column("telefon", width=160, anchor="center")

        self.tablo.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=12
        )

        self.tablo.bind(
            "<<TreeviewSelect>>",
            self.arac_sec
        )

    def araclari_yukle(self):

        try:
            for satir in self.tablo.get_children():
                self.tablo.delete(satir)

            araclar = self.veritabani.araclari_listele()

            for arac in araclar:
                self.tablo.insert(
                    "",
                    "end",
                    values=(
                        arac["arac_id"],
                        arac["plaka"],
                        arac["tur"],
                        arac["sahip_adi"],
                        arac["telefon"]
                    )
                )

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def arac_ekle(self):

        try:
            plaka = self.plaka_giris.get().strip().upper()
            tur = self.tur_secim.get()
            sahip = self.sahip_giris.get().strip()
            telefon = self.telefon_giris.get().strip()

            if not plaka or not sahip:
                messagebox.showwarning(
                    "Eksik Bilgi",
                    "Plaka ve sahip adı boş bırakılamaz!"
                )
                return

            self.veritabani.arac_ekle(
                plaka, tur, sahip, telefon
            )

            messagebox.showinfo("Başarılı", "Araç eklendi.")
            self.araclari_yukle()
            self.form_temizle()

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def arac_sec(self, event):

        secim = self.tablo.selection()

        if not secim:
            return

        bilgiler = self.tablo.item(secim[0], "values")

        self.secili_arac_id = int(bilgiler[0])

        self.plaka_giris.delete(0, "end")
        self.plaka_giris.insert(0, bilgiler[1])

        self.tur_secim.set(bilgiler[2])

        self.sahip_giris.delete(0, "end")
        self.sahip_giris.insert(0, bilgiler[3])

        self.telefon_giris.delete(0, "end")
        self.telefon_giris.insert(0, bilgiler[4] or "")

    def arac_guncelle(self):

        try:
            if self.secili_arac_id is None:
                messagebox.showwarning(
                    "Uyarı",
                    "Önce listeden bir araç seçmelisiniz."
                )
                return

            plaka = self.plaka_giris.get().strip().upper()
            tur = self.tur_secim.get()
            sahip = self.sahip_giris.get().strip()
            telefon = self.telefon_giris.get().strip()

            if not plaka or not sahip:
                messagebox.showwarning(
                    "Eksik Bilgi",
                    "Plaka ve sahip adı boş bırakılamaz!"
                )
                return

            self.veritabani.arac_guncelle(
                self.secili_arac_id,
                plaka,
                tur,
                sahip,
                telefon
            )

            messagebox.showinfo("Başarılı", "Araç güncellendi.")
            self.araclari_yukle()
            self.form_temizle()

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def arac_sil(self):

        try:
            if self.secili_arac_id is None:
                messagebox.showwarning(
                    "Uyarı",
                    "Önce listeden bir araç seçmelisiniz."
                )
                return

            cevap = messagebox.askyesno(
                "Silme Onayı",
                "Seçili aracı silmek istiyor musunuz?"
            )

            if cevap:
                self.veritabani.arac_sil(self.secili_arac_id)

                messagebox.showinfo("Başarılı", "Araç silindi.")
                self.araclari_yukle()
                self.form_temizle()

        except Exception as hata:
            messagebox.showerror("Hata", str(hata))

    def form_temizle(self):

        self.plaka_giris.delete(0, "end")
        self.sahip_giris.delete(0, "end")
        self.telefon_giris.delete(0, "end")
        self.tur_secim.set("otomobil")

        self.secili_arac_id = None

        for secim in self.tablo.selection():
            self.tablo.selection_remove(secim)
