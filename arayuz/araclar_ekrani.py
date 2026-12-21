
import customtkinter as ctk
from tkinter import ttk, messagebox


class AraclarEkrani(ctk.CTkFrame):

    def __init__(self, parent, veritabani):
        super().__init__(parent)

        self.veritabani = veritabani
        self.secili_arac_id = None

        self.ekrani_olustur()
        self.araclari_yukle()

    def ekrani_olustur(self):

        baslik = ctk.CTkLabel(
            self,
            text="ARAÇ YÖNETİMİ",
            font=("Arial", 24, "bold")
        )
        baslik.pack(pady=15)

        # Araç bilgileri formu
        form = ctk.CTkFrame(self)
        form.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(form, text="Plaka").grid(row=0, column=0, padx=10, pady=10)
        self.plaka_giris = ctk.CTkEntry(form, placeholder_text="35ABC123")
        self.plaka_giris.grid(row=0, column=1, padx=10, pady=10)

        ctk.CTkLabel(form, text="Araç Türü").grid(row=0, column=2, padx=10, pady=10)
        self.tur_secim = ctk.CTkOptionMenu(
            form,
            values=["otomobil", "motosiklet", "kamyonet"]
        )
        self.tur_secim.grid(row=0, column=3, padx=10, pady=10)

        ctk.CTkLabel(form, text="Sahip Adı").grid(row=1, column=0, padx=10, pady=10)
        self.sahip_giris = ctk.CTkEntry(form, placeholder_text="Ad Soyad")
        self.sahip_giris.grid(row=1, column=1, padx=10, pady=10)

        ctk.CTkLabel(form, text="Telefon").grid(row=1, column=2, padx=10, pady=10)
        self.telefon_giris = ctk.CTkEntry(form, placeholder_text="05XXXXXXXXX")
        self.telefon_giris.grid(row=1, column=3, padx=10, pady=10)

        # Butonlar
        butonlar = ctk.CTkFrame(self)
        butonlar.pack(pady=10)

        ctk.CTkButton(
            butonlar,
            text="Araç Ekle",
            command=self.arac_ekle
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            butonlar,
            text="Güncelle",
            command=self.arac_guncelle
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            butonlar,
            text="Sil",
            fg_color="#C0392B",
            hover_color="#922B21",
            command=self.arac_sil
        ).pack(side="left", padx=8)

        ctk.CTkButton(
            butonlar,
            text="Temizle",
            fg_color="gray",
            command=self.form_temizle
        ).pack(side="left", padx=8)

        # Araç listesi
        tablo_frame = ctk.CTkFrame(self)
        tablo_frame.pack(fill="both", expand=True, padx=20, pady=15)

        sutunlar = ("id", "plaka", "tur", "sahip", "telefon")

        self.tablo = ttk.Treeview(
            tablo_frame,
            columns=sutunlar,
            show="headings"
        )

        self.tablo.heading("id", text="ID")
        self.tablo.heading("plaka", text="Plaka")
        self.tablo.heading("tur", text="Araç Türü")
        self.tablo.heading("sahip", text="Sahip Adı")
        self.tablo.heading("telefon", text="Telefon")

        self.tablo.column("id", width=50, anchor="center")
        self.tablo.column("plaka", width=120, anchor="center")
        self.tablo.column("tur", width=120, anchor="center")
        self.tablo.column("sahip", width=180, anchor="center")
        self.tablo.column("telefon", width=140, anchor="center")

        self.tablo.pack(fill="both", expand=True, padx=10, pady=10)

        self.tablo.bind("<<TreeviewSelect>>", self.arac_sec)

    # Araçları veritabanından listeleme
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

    # Araç ekleme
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

    # Tablodan araç seçme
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

    # Araç güncelleme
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

    # Araç silme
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

