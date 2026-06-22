import tkinter as tk
from tkinter import messagebox
from BL.kullanici_manager import KullaniciManager
from UI.urun_form import UrunForm  # Giriş yapınca açılacak olan sayfa

class LoginForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Fırın & Pastane Otomasyonu - Giriş")
        
        # Pencereyi ortalama işlemleri
        pencere_genislik = 500
        pencere_yukseklik = 300
        ekran_genislik = self.root.winfo_screenwidth()
        ekran_yukseklik = self.root.winfo_screenheight()
        x_konum = int((ekran_genislik / 2) - (pencere_genislik / 2))
        y_konum = int((ekran_yukseklik / 2) - (pencere_yukseklik / 2))
        self.root.geometry(f"{pencere_genislik}x{pencere_yukseklik}+{x_konum}+{y_konum}")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5f5f5")

        # İş Mantığı Katmanı Bağlantısı
        self.kullanici_manager = KullaniciManager()

        # UI Elemanları
        lbl_baslik = tk.Label(self.root, text="Fırın & Pastane Otomasyonu", font=("Helvetica", 16, "bold"), bg="#f5f5f5", fg="#333333")
        lbl_baslik.pack(pady=25)

        frame_giris = tk.Frame(self.root, bg="#f5f5f5")
        frame_giris.pack(pady=10)

        tk.Label(frame_giris, text="Kullanıcı Adı:", font=("Helvetica", 10, "bold"), bg="#f5f5f5", fg="#555555").grid(row=0, column=0, padx=10, pady=8, sticky="e")
        self.ent_kullanici = tk.Entry(frame_giris, font=("Helvetica", 10), width=25, bd=2, relief="groove")
        self.ent_kullanici.grid(row=0, column=1, padx=10, pady=8)
        self.ent_kullanici.focus()

        tk.Label(frame_giris, text="Şifre:", font=("Helvetica", 10, "bold"), bg="#f5f5f5", fg="#555555").grid(row=1, column=0, padx=10, pady=8, sticky="e")
        self.ent_sifre = tk.Entry(frame_giris, font=("Helvetica", 10), width=25, bd=2, relief="groove", show="*")
        self.ent_sifre.grid(row=1, column=1, padx=10, pady=8)

        frame_butonlar = tk.Frame(self.root, bg="#f5f5f5")
        frame_butonlar.pack(pady=20)

        btn_giris = tk.Button(frame_butonlar, text="Giriş Yap", font=("Helvetica", 10, "bold"), bg="#4CAF50", fg="white", width=12, cursor="hand2", command=self.giris_yap)
        btn_giris.grid(row=0, column=0, padx=10)

        btn_cikis = tk.Button(frame_butonlar, text="Çıkış", font=("Helvetica", 10, "bold"), bg="#f44336", fg="white", width=12, cursor="hand2", command=self.cikis)
        btn_cikis.grid(row=0, column=1, padx=10)

    def giris_yap(self):
        kullanici_adi = self.ent_kullanici.get().strip()
        sifre = self.ent_sifre.get().strip()

        if not kullanici_adi or not sifre:
            messagebox.showwarning("Eksik Bilgi", "Lütfen tüm alanları doldurun!")
            return

        # GERÇEK KONTROL: BL katmanına soruyoruz
        kullanici = self.kullanici_manager.giris_kontrol(kullanici_adi, sifre)
        
        if kullanici:
            try:
                # Gelen debug verisindeki büyük harfli sütun isimlerine tam uyum sağlıyoruz:
                k_adi = kullanici.get('KullaniciAdi', 'Kullanıcı')
                u_rol = kullanici.get('Rol', 'Personel')
                
                messagebox.showinfo("Başarılı", f"Hoş geldiniz, {k_adi}!\nRolünüz: {u_rol}")
                self.root.destroy()  # Login ekranını kapat, Main.py'a devret
            except Exception as e:
                messagebox.showerror("Hata", f"Giriş işlenirken bir hata oluştu: {e}")
        else:
            messagebox.showerror("Hata", "Kullanıcı adı veya şifre hatalı!")


    def cikis(self):
        cevap = messagebox.askyesno("Çıkış Onayı", "Uygulamadan çıkmak istediğinize emin misiniz?")
        if cevap:
            self.root.quit()