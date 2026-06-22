import tkinter as tk
from tkinter import messagebox
from UI.login import LoginForm
from UI.urun_form import UrunForm
from UI.satis_form import SatisForm
from UI.siparis_form import SiparisForm
from BL.musteri_manager import MusteriManager  # Müşteri işlemlerini yürüten katman

class AnaPencere:
    def __init__(self, root):
        self.root = root
        self.root.title("Fırın & Pastane Otomasyonu - Ana Yönetim Merkezi")
        self.root.geometry("1250x700")
        self.root.configure(bg="#f5f6fa")
        
        # Ekranları içine gömeceğimiz ana içerik çerçevesi (Frame)
        self.icerik_alani = tk.Frame(self.root, bg="#f5f6fa")
        self.icerik_alani.pack(fill="both", expand=True)
        
        # Hoş geldiniz mesajı (Açılışta boş ekranda durur)
        self.lbl_karasılama = tk.Label(
            self.icerik_alani, 
            text="🍞 Fırın & Pastane Otomasyonuna Hoş Geldiniz 🍰\n\nLütfen işlem yapmak için yukarıdaki menüyü kullanın.", 
            font=("Segoe UI", 16, "bold"), 
            bg="#f5f6fa", 
            fg="#7f8c8d"
        )
        self.lbl_karasılama.pack(expand=True)
        
        # Menü çubuğunu oluşturuyoruz
        self.menu_olustur()

    def menu_olustur(self):
        # Ana menü çubuğu nesnesi
        menu_cubugu = tk.Menu(self.root)
        
        # 1. Menü Grubu: İşlemler Modülü
        islemler_menusu = tk.Menu(menu_cubugu, tearoff=0)
        islemler_menusu.add_command(label="📦 Ürün Yönetimi", command=self.urun_ekranini_ac)
        islemler_menusu.add_command(label="🛒 Satış Ekranı (Kasa)", command=self.satis_ekranini_ac)
        islemler_menusu.add_command(label="📋 Sipariş Takibi", command=self.siparis_ekranini_ac)
        islemler_menusu.add_command(label="👥 Müşteri Yönetimi", command=self.musteri_ekranini_ac) # Yeni Eklenen Sayfa
        islemler_menusu.add_separator() # Araya ince çizgi çeker
        islemler_menusu.add_command(label="❌ Programdan Çıkış", command=self.root.quit)
        
        # 2. Menü Grubu: Yardım / Bilgi
        yardim_menusu = tk.Menu(menu_cubugu, tearoff=0)
        yardim_menusu.add_command(label="Hakkında", command=self.hakkinda_bilgisi)
        
        # Oluşturduğumuz alt grupları ana menü çubuğuna başlık olarak ekliyoruz
        menu_cubugu.add_cascade(label="☰ Modüller / Sayfalar", menu=islemler_menusu)
        menu_cubugu.add_cascade(label="❓ Yardım", menu=yardim_menusu)
        
        # Pencereye bu menüyü kullanmasını söylüyoruz
        self.root.config(menu=menu_cubugu)

    def icerik_temizle(self):
        """Yeni bir ekrana geçerken eski ekrandan kalan tüm görsel ögeleri temizler."""
        if hasattr(self, 'lbl_karasılama') and self.lbl_karasılama:
            self.lbl_karasılama.destroy()
            
        for widget in self.icerik_alani.winfo_children():
            widget.destroy()

    def urun_ekranini_ac(self):
        """Ürün Yönetim Formunu ana pencerenin içine yükler."""
        self.icerik_temizle()
        UrunForm(self.icerik_alani)

    def satis_ekranini_ac(self):
        """Satış (Kasa) Formunu ana pencerenin içine yükler."""
        self.icerik_temizle()
        SatisForm(self.icerik_alani)

    def siparis_ekranini_ac(self):
        """Sipariş Takip Formunu ana pencerenin içine yükler."""
        self.icerik_temizle()
        SiparisForm(self.icerik_alani)

    def musteri_ekranini_ac(self):
        """Müşteri Yönetim Ekranını ana pencerenin içine yükler ve listeler."""
        self.icerik_temizle()
        from tkinter import ttk
        
        # Başlık Bölümü
        lbl_baslik = tk.Label(self.icerik_alani, text="👥 MÜŞTERİ YÖNETİM MERKEZİ", font=("Segoe UI", 14, "bold"), bg="#f5f6fa", fg="#2c3e50")
        lbl_baslik.pack(pady=10)

        # Form Giriş Çerçevesi
        form_frame = tk.Frame(self.icerik_alani, bg="#f5f6fa")
        form_frame.pack(pady=5)

        tk.Label(form_frame, text="Müşteri Adı:", font=("Segoe UI", 10), bg="#f5f6fa").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        ent_ad = tk.Entry(form_frame, font=("Segoe UI", 10), width=25)
        ent_ad.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Müşteri Soyadı:", font=("Segoe UI", 10), bg="#f5f6fa").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        ent_soyad = tk.Entry(form_frame, font=("Segoe UI", 10), width=25)
        ent_soyad.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Telefon Numarası:", font=("Segoe UI", 10), bg="#f5f6fa").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        ent_tel = tk.Entry(form_frame, font=("Segoe UI", 10), width=25)
        ent_tel.grid(row=2, column=1, padx=5, pady=5)

        # TABLO (Müşteri Listesi)
        tablo_frame = tk.Frame(self.icerik_alani)
        tablo_frame.pack(pady=10, fill="both", expand=True, padx=20)
        
        columns = ('id', 'ad', 'soyad', 'telefon')
        tablo = ttk.Treeview(tablo_frame, columns=columns, show='headings')
        tablo.heading('id', text='Müşteri ID')
        tablo.heading('ad', text='Adı')
        tablo.heading('soyad', text='Soyadı')
        tablo.heading('telefon', text='Telefon')
        
        tablo.column('id', width=100, anchor="center")
        tablo.pack(fill="both", expand=True)

        # Listeyi Yenileme Fonksiyonu
        def listeyi_yenile():
            for row in tablo.get_children():
                tablo.delete(row)
            manager = MusteriManager()
            liste = manager.musteri_listele()
            for m in liste:
                # Veritabanından gelen sözlük (dict) anahtarlarını hem büyük hem küçük harf ihtimaline karşı güvenli alıyoruz
                m_id = m.get('ID') or m.get('id') or m.get('musteri_id')
                m_ad = m.get('Ad') or m.get('ad') or m.get('musteri_ad')
                m_soyad = m.get('Soyad') or m.get('soyad') or m.get('musteri_soyad')
                m_tel = m.get('Telefon') or m.get('telefon') or m.get('musteri_tel')
                tablo.insert('', 'end', values=(m_id, m_ad, m_soyad, m_tel))

        # İlk açılışta mevcut müşterileri çek
        listeyi_yenile()

        # Kaydetme Buton Fonksiyonu
        def kaydet_butonu_tetiklendi():
            ad = ent_ad.get()
            soyad = ent_soyad.get()
            tel = ent_tel.get()
            
            manager = MusteriManager()
            sonuc = manager.musteri_ekle(ad, soyad, tel)
            
            if sonuc:
                messagebox.showinfo("Başarılı", f"{ad.strip()} {soyad.strip()} kaydedildi!")
                ent_ad.delete(0, 'end')
                ent_soyad.delete(0, 'end')
                ent_tel.delete(0, 'end')
                listeyi_yenile() # Listeyi anlık güncelle
            else:
                messagebox.showerror("Hata", "Müşteri eklenemedi!")

        # Kaydetme Butonu
        btn_kaydet = tk.Button(self.icerik_alani, text="➕ Müşteriyi Veritabanına Kaydet", command=kaydet_butonu_tetiklendi, font=("Segoe UI", 10, "bold"), bg="#2ecc71", fg="white", padx=10, pady=5)
        btn_kaydet.pack(pady=5)

        # Buton tetiklendiğinde çalışan iç fonksiyon (Manager çağrısı)
        def kaydet_butonu_tetiklendi():
            ad = ent_ad.get()
            soyad = ent_soyad.get()
            tel = ent_tel.get()
            
            # İş mantığı katmanını çağırarak veritabanı prosedürünü (frn_MusteriEkle) güvenle tetikliyoruz
            manager = MusteriManager()
            sonuc = manager.musteri_ekle(ad, soyad, tel)
            
            if sonuc:
                messagebox.showinfo("Başarılı", f"{ad.strip()} {soyad.strip()} sisteme kaydedildi!\nSipariş ekranında bu müşteriyi doğrudan kullanabilirsiniz.")
                ent_ad.delete(0, 'end')
                ent_soyad.delete(0, 'end')
                ent_tel.delete(0, 'end')
            else:
                messagebox.showerror("Hata", "Müşteri eklenemedi! Lütfen tüm alanları doldurduğunuzdan emin olun.")

        # Kaydetme Butonu
        btn_kaydet = tk.Button(
            self.icerik_alani, 
            text="➕ Müşteriyi Veritabanına Kaydet", 
            command=kaydet_butonu_tetiklendi, 
            font=("Segoe UI", 10, "bold"), 
            bg="#2ecc71", 
            fg="white", 
            padx=10, 
            pady=5
        )
        btn_kaydet.pack(pady=20)

    def hakkinda_bilgisi(self):
        messagebox.showinfo("Otomasyon Hakkında", "Fırın & Pastane Otomasyonu v1.0\nKatmanlı Mimari (N-Tier) ile geliştirilmiştir.")

# --- PROGRAMI BAŞLATAN ANA MOTOR ---
if __name__ == "__main__":
    # Önce Giriş (Login) ekranını başlatıyoruz
    login_root = tk.Tk()
    login_ekrani = LoginForm(login_root)
    login_root.mainloop()
    
    # EĞER GİRİŞ BAŞARILIYSA
    try:
        ana_root = tk.Tk()
        uygulama = AnaPencere(ana_root)
        ana_root.mainloop()
    except Exception as e:
        print(f"Program kapatıldı veya hata oluştu: {e}")