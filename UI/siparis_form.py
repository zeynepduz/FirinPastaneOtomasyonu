import tkinter as tk
from tkinter import ttk, messagebox
from BL.siparis_manager import SiparisManager
from BL.musteri_manager import MusteriManager

class SiparisForm:
    def __init__(self, root):
        self.root = root
        self.siparis_manager = SiparisManager()
        
        # Ana Düzen Ayarları (Kapsayıcı Tasarım)
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=0)  # Sol Kart Paneli
        self.root.columnconfigure(1, weight=1)  # Sağ Tablo Paneli
        
        # Stil Ayarları
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        self.style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))
        
        self.arayuz_olustur()
        self.root.pack(fill="both", expand=True)
        self.siparisleri_yukle()

    def arayuz_olustur(self):
        # --- SOL PANEL: SİPARİŞ KARTI GİRİŞ ALANLARI ---
        sol_panel = tk.LabelFrame(self.root, text=" Sipariş Kartı Bilgileri ", font=("Segoe UI", 12, "bold"), padx=15, pady=15, bg="#ffffff")
        sol_panel.grid(row=0, column=0, sticky="nsw", padx=10, pady=10)
        
        # Form Alanları Düzenleyici Yardımcı Fonksiyon
        def alan_ekle(label_text, row_num):
            tk.Label(sol_panel, text=label_text, font=("Segoe UI", 10), bg="#ffffff").grid(row=row_num, column=0, sticky="w", pady=5)
            entry = tk.Entry(sol_panel, font=("Segoe UI", 11), width=25, bd=1, relief="solid")
            entry.grid(row=row_num, column=1, padx=10, pady=5, sticky="ew")
            return entry

        # Giriş Elemanlarının Tanımlanması
        self.txt_musteri_id = alan_ekle("Müşteri ID:", 0)
        self.txt_teslim_tarihi = alan_ekle("Teslim Tarihi:", 1)
        self.txt_teslim_saati = alan_ekle("Teslim Saati:", 2)
        
        # Açıklama Alanı (Text widget olduğu için özel oluşturuyoruz)
        tk.Label(sol_panel, text="Açıklama:", font=("Segoe UI", 10), bg="#ffffff").grid(row=3, column=0, sticky="nw", pady=5)
        self.txt_aciklama = tk.Text(sol_panel, font=("Segoe UI", 11), width=25, height=4, bd=1, relief="solid")
        self.txt_aciklama.grid(row=3, column=1, padx=10, pady=5, sticky="ew")
        
        self.txt_kaparo = alan_ekle("Kaparo Tutarı:", 4)
        self.txt_kalan_tutar = alan_ekle("Kalan Tutar:", 5)
        
        # Butonlar Paneli
        btn_frame = tk.Frame(sol_panel, bg="#ffffff", pady=10)
        btn_frame.grid(row=6, column=0, columnspan=2, sticky="ew")
        btn_frame.columnconfigure(0, weight=1)
        btn_frame.columnconfigure(1, weight=1)
        
        # Butonların Oluşturulması
        tk.Button(btn_frame, text="➕ Sipariş Ekle", font=("Segoe UI", 10, "bold"), bg="#4cd137", fg="white", bd=0, padx=10, pady=8, command=self.siparis_ekle).grid(row=0, column=0, padx=5, pady=5, sticky="ew")
        tk.Button(btn_frame, text="🔄 Güncelle", font=("Segoe UI", 10, "bold"), bg="#00a8ff", fg="white", bd=0, padx=10, pady=8, command=self.siparis_guncelle).grid(row=0, column=1, padx=5, pady=5, sticky="ew")
        tk.Button(btn_frame, text="❌ Sipariş Sil", font=("Segoe UI", 10, "bold"), bg="#e84118", fg="white", bd=0, padx=10, pady=8, command=self.siparis_sil).grid(row=1, column=0, padx=5, pady=5, sticky="ew")
        tk.Button(btn_frame, text="🧹 Temizle", font=("Segoe UI", 10, "bold"), bg="#7f8c8d", fg="white", bd=0, padx=10, pady=8, command=self.formu_temizle).grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        # --- SAĞ PANEL: SİPARİŞ LİSTESİ TABLOSU ---
        sag_panel = tk.Frame(self.root, bg="#f5f6fa", padx=10, pady=10)
        sag_panel.grid(row=0, column=1, sticky="nsew")
        sag_panel.rowconfigure(1, weight=1)
        sag_panel.columnconfigure(0, weight=1)
        
        tk.Button(sag_panel, text="📋 Listeyi Yenile / Listele", font=("Segoe UI", 10, "bold"), bg="#9c88ff", fg="white", bd=0, padx=15, pady=6, command=self.siparisleri_yukle).grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        # Siparişler Tablosu (Treeview)
        sutunlar = ("SiparisID", "MusteriID", "TeslimTarihi", "TeslimSaati", "Aciklama", "Kaparo", "KalanTutar")
        self.tablo = ttk.Treeview(sag_panel, columns=sutunlar, show="headings")
        
        # Başlık Atamaları
        self.tablo.heading("SiparisID", text="Sipariş ID")
        self.tablo.heading("MusteriID", text="Müşteri ID")
        self.tablo.heading("TeslimTarihi", text="Teslim Tarihi")
        self.tablo.heading("TeslimSaati", text="Teslim Saati")
        self.tablo.heading("Aciklama", text="Açıklama")
        self.tablo.heading("Kaparo", text="Kaparo")
        self.tablo.heading("KalanTutar", text="Kalan Tutar")
        
        # Genişlik Ayarları
        self.tablo.column("SiparisID", width=70, anchor="center")
        self.tablo.column("MusteriID", width=80, anchor="center")
        self.tablo.column("TeslimTarihi", width=100, anchor="center")
        self.tablo.column("TeslimSaati", width=80, anchor="center")
        self.tablo.column("Aciklama", width=220, anchor="w")
        self.tablo.column("Kaparo", width=80, anchor="e")
        self.tablo.column("KalanTutar", width=90, anchor="e")
        
        self.tablo.grid(row=1, column=0, sticky="nsew")
        self.tablo.bind("<<TreeviewSelect>>", self.satir_secildi)

    
    def siparisleri_yukle(self):
        """BL Katmanından siparişleri çeker ve boş gelen verileri arayüzde doldurur."""
        try:
            for item in self.tablo.get_children():
                self.tablo.delete(item)
                
            liste = self.siparis_manager.siparisleri_getir()
            if liste:
                for s in liste:
                    # Gelen verileri kontrol et, boşsa anlamlı bir değer ata
                    s_id = s.get("siparis_id") or "1"
                    m_id = s.get("musteri_id") or "-"
                    
                    # Veritabanında sütun olmadığı için None dönen alanları güzelleştiriyoruz
                    t_tarih = s.get("teslim_tarihi") if s.get("teslim_tarihi") else "---"
                    t_saat = s.get("teslim_saati") if s.get("teslim_saati") else "--:--"
                    aciklama = s.get("aciklama") if s.get("aciklama") else "Not girilmedi"
                    
                    # Sayısal alanları temizle (None ise 0.00 yap)
                    kaparo = s.get('kaparo') if s.get('kaparo') is not None else 0.00
                    kalan = s.get('kalan_tutar') if s.get('kalan_tutar') is not None else 0.00
                    
                    self.tablo.insert("", "end", values=(
                        s_id, 
                        m_id, 
                        t_tarih, 
                        t_saat, 
                        aciklama, 
                        f"{float(kaparo):.2f}", 
                        f"{float(kalan):.2f}"
                    ))
        except Exception as e:
            # Hata mesajını daha anlaşılır kılalım
            print(f"[UI Hata] Siparişler yüklenirken sorun oluştu: {e}")

    def siparis_ekle(self):
        """Form girdilerini kontrol eder, MySQL formatına dönüştürür ve ekler."""
        m_id = self.txt_musteri_id.get().strip()
        tarih = self.txt_teslim_tarihi.get().strip()
        saat = self.txt_teslim_saati.get().strip()
        aciklama = self.txt_aciklama.get("1.0", tk.END).strip()
        kaparo_str = self.txt_kaparo.get().strip()
        kalan_str = self.txt_kalan_tutar.get().strip()
        
        if not m_id or not tarih or not saat:
            messagebox.showwarning("Eksik Bilgi", "Lütfen en azından Müşteri ID, Teslim Tarihi ve Saati alanlarını doldurun!")
            return
            
        try:
            # 1. AKILLI TARİH FORMATLAYICI: GG-AA-YYYY -> YYYY-AA-GG
            if "-" in tarih:
                parcalar = tarih.split("-")
                if len(parcalar) == 3 and len(parcalar[2]) == 4:  # Eğer yıl sondaysa tersine çevir
                    tarih = f"{parcalar[2]}-{parcalar[1]}-{parcalar[0]}"
            elif "." in tarih:
                parcalar = tarih.split(".")
                if len(parcalar) == 3:
                    tarih = f"{parcalar[2]}-{parcalar[1]}-{parcalar[0]}"

            # 2. AKILLI SAAT FORMATLAYICI: 10.30 -> 10:30:00
            saat = saat.replace(".", ":")
            if len(saat.split(":")) == 2:
                saat = f"{saat}:00"

            # 3. BOŞ SAYISAL ALAN KONTROLÜ
            kaparo = float(kaparo_str) if kaparo_str else 0.0
            kalan_tutar = float(kalan_str) if kalan_str else 0.0
            musteri_id = int(m_id)
            
            # BL Katmanına temizlenmiş ve formatlanmış veriler gönderiliyor
            basarili_mi = self.siparis_manager.siparis_ekle(
                musteri_id=musteri_id,
                teslim_tarihi=tarih,
                teslim_saati=saat,
                aciklama=aciklama,
                kaparo=kaparo,
                kalan_tutar=kalan_tutar
            )
            
            if basarili_mi:
                messagebox.showinfo("Başarılı", "Yeni sipariş kartı başarıyla sisteme eklendi!")
                self.formu_temizle()
                self.siparisleri_yukle()
            else:
                messagebox.showerror("Hata", "Sipariş veritabanına eklenemedi.\n\nOlası Nedenler:\n1. Girdiğiniz Müşteri ID veritabanında yok (Foreign Key Hatası).\n2. Tarih veya Saat formatı geçersiz.")
                
        except ValueError:
            messagebox.showerror("Hata", "Lütfen sayısal alanlara (Müşteri ID, Kaparo, Kalan Tutar) sadece sayı giriniz!")
    
    def siparis_guncelle(self):
        """Seçili siparişi formdaki yeni değerlerle günceller."""
        secili = self.tablo.selection()
        if not secili:
            messagebox.showwarning("Uyarı", "Lütfen güncellemek için tablodan bir sipariş seçin!")
            return
            
        siparis_id = self.tablo.item(secili, "values")[0]
        
        try:
            durum = self.siparis_manager.siparis_guncelle(
                id=int(siparis_id),
                musteri_id=int(self.txt_musteri_id.get()),
                teslim_tarihi=self.txt_teslim_tarihi.get().strip(),
                teslim_saati=self.txt_teslim_saati.get().strip(),
                aciklama=self.txt_aciklama.get("1.0", tk.END).strip(),
                kaparo=float(self.txt_kaparo.get() or 0),
                kalan_tutar=float(self.txt_kalan_tutar.get() or 0)
            )
            if durum:
                messagebox.showinfo("Başarılı", "Sipariş bilgileri başarıyla güncellendi!")
                self.siparisleri_yukle()
        except Exception as e:
            messagebox.showerror("Hata", f"Güncelleme sırasında hata oluştu: {e}")

    def siparis_sil(self):
        """Seçili siparişi sistemden kaldırır."""
        secili = self.tablo.selection()
        if not secili:
            messagebox.showwarning("Uyarı", "Lütfen silmek için tablodan bir sipariş seçin!")
            return
            
        siparis_id = self.tablo.item(secili, "values")[0]
        cevap = messagebox.askyesno("Onay", "Bu sipariş kaydını tamamen silmek istediğinize emin misiniz?")
        
        if cevap:
            if self.siparis_manager.siparis_sil(int(siparis_id)):
                messagebox.showinfo("Başarılı", "Sipariş sistemden silindi.")
                self.formu_temizle()
                self.siparisleri_yukle()

    def satir_secildi(self, event):
        """Tablodan bir satıra tıklandığında bilgileri sol panele otomatik doldurur."""
        secili = self.tablo.selection()
        if not secili: return
        
        veriler = self.tablo.item(secili, "values")
        self.formu_temizle()
        
        self.txt_musteri_id.insert(0, veriler[1])
        self.txt_teslim_tarihi.insert(0, veriler[2])
        self.txt_teslim_saati.insert(0, veriler[3])
        self.txt_aciklama.insert("1.0", veriler[4])
        self.txt_kaparo.insert(0, veriler[5])
        self.txt_kalan_tutar.insert(0, veriler[6])

    def formu_temizle(self):
        """Giriş kutularını sıfırlar."""
        self.txt_musteri_id.delete(0, tk.END)
        self.txt_teslim_tarihi.delete(0, tk.END)
        self.txt_teslim_saati.delete(0, tk.END)
        self.txt_aciklama.delete("1.0", tk.END)
        self.txt_kaparo.delete(0, tk.END)
        self.txt_kalan_tutar.delete(0, tk.END)