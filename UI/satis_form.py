import tkinter as tk
from tkinter import ttk, messagebox
# Katmanlı mimari gereği business (iş) katmanından gerekli menajerleri çağırıyoruz
from BL.urun_manager import UrunManager
from BL.satis_manager import SatisManager

class SatisForm:
    def __init__(self, root):
        self.root = root
        
        # Business Katmanı Bağlantıları
        self.urun_manager = UrunManager()
        self.satis_manager = SatisManager()
        
        # Sepet Veri Yapısı (Arka planda sepeti sözlük listesi olarak tutacağız)
        self.sepet_listesi = []
        
        # Arayüz Stilleri
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        self.style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))
        
        # Ana Düzen
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)  # Sol panel (Ürünler)
        self.root.columnconfigure(1, weight=1)  # Sağ panel (Sepet)
        
        self.arayuz_olustur()
        
        # Kapsayıcı frame'i Main.py içerik alanına tam yayıyoruz
        self.root.pack(fill="both", expand=True)
        
        self.urunleri_yukle()

    def arayuz_olustur(self):
        # --- SOL PANEL: ÜRÜN LİSTESİ ---
        sol_panel = tk.Frame(self.root, bg="#f5f6fa", padx=15, pady=15)
        sol_panel.grid(row=0, column=0, sticky="nsew")
        sol_panel.rowconfigure(1, weight=1)
        sol_panel.columnconfigure(0, weight=1)
        
        tk.Label(sol_panel, text="Mevcut Ürünler", font=("Segoe UI", 14, "bold"), bg="#f5f6fa", fg="#2f3640").grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        # Ürünler Tablosu
        self.urun_tablo = ttk.Treeview(sol_panel, columns=("ID", "Ad", "Fiyat", "Stok"), show="headings")
        self.urun_tablo.heading("ID", text="Ürün ID")
        self.urun_tablo.heading("Ad", text="Ürün Adı")
        self.urun_tablo.heading("Fiyat", text="Birim Fiyat")
        self.urun_tablo.heading("Stok", text="Stok Miktarı")
        
        self.urun_tablo.column("ID", width=70, anchor="center")
        self.urun_tablo.column("Ad", width=200, anchor="w")
        self.urun_tablo.column("Fiyat", width=100, anchor="e")
        self.urun_tablo.column("Stok", width=90, anchor="center")
        self.urun_tablo.grid(row=1, column=0, sticky="nsew")
        
        # Sol Panel Alt Kontroller (Miktar ve Sepete Ekle)
        sol_alt_kontrol = tk.Frame(sol_panel, bg="#f5f6fa", pady=10)
        sol_alt_kontrol.grid(row=2, column=0, sticky="ew")
        
        tk.Label(sol_alt_kontrol, text="Miktar:", font=("Segoe UI", 11), bg="#f5f6fa").grid(row=0, column=0, padx=5)
        self.txt_miktar = tk.Entry(sol_alt_kontrol, font=("Segoe UI", 11), width=8, justify="center")
        self.txt_miktar.insert(0, "1")  # Varsayılan miktar 1
        self.txt_miktar.grid(row=0, column=1, padx=5)
        
        btn_ekle = tk.Button(sol_alt_kontrol, text="📥 Sepete Ekle", font=("Segoe UI", 11, "bold"), bg="#4cd137", fg="white", bd=0, padx=15, pady=5, command=self.sepete_ekle)
        btn_ekle.grid(row=0, column=2, padx=15)
        
        # --- SAĞ PANEL: SATIŞ SEPETİ ---
        sag_panel = tk.Frame(self.root, bg="#ffffff", padx=15, pady=15, bd=1, relief="solid")
        sag_panel.grid(row=0, column=1, sticky="nsew")
        sag_panel.rowconfigure(1, weight=1)
        sag_panel.columnconfigure(0, weight=1)
        
        tk.Label(sag_panel, text="Satış Sepeti", font=("Segoe UI", 14, "bold"), bg="#ffffff", fg="#2f3640").grid(row=0, column=0, sticky="w", pady=(0, 10))
        
        # Sepet Tablosu
        self.sepet_tablo = ttk.Treeview(sag_panel, columns=("Ad", "Fiyat", "Miktar", "AraToplam"), show="headings")
        self.sepet_tablo.heading("Ad", text="Ürün Adı")
        self.sepet_tablo.heading("Fiyat", text="Birim Fiyat")
        self.sepet_tablo.heading("Miktar", text="Miktar")
        self.sepet_tablo.heading("AraToplam", text="Ara Toplam")
        
        self.sepet_tablo.column("Ad", width=180, anchor="w")
        self.sepet_tablo.column("Fiyat", width=90, anchor="e")
        self.sepet_tablo.column("Miktar", width=70, anchor="center")
        self.sepet_tablo.column("AraToplam", width=100, anchor="e")
        self.sepet_tablo.grid(row=1, column=0, sticky="nsew")
        
        # Sağ Panel Alt Kontroller
        sag_alt_kontrol = tk.Frame(sag_panel, bg="#ffffff", pady=15)
        sag_alt_kontrol.grid(row=2, column=0, sticky="ew")
        sag_alt_kontrol.columnconfigure(1, weight=1)
        
        self.lbl_toplam = tk.Label(sag_alt_kontrol, text="Toplam Tutar: 0.00 TL", font=("Segoe UI", 15, "bold"), bg="#ffffff", fg="#e84118")
        self.lbl_toplam.grid(row=0, column=0, columnspan=2, sticky="e", pady=(0, 15))
        
        btn_temizle = tk.Button(sag_alt_kontrol, text="🗑️ Sepeti Temizle", font=("Segoe UI", 11), bg="#7f8c8d", fg="white", bd=0, padx=15, pady=8, command=self.sepet_temizle)
        btn_temizle.grid(row=1, column=0, sticky="w")
        
        btn_onayla = tk.Button(sag_alt_kontrol, text="✅ Satışı Onayla", font=("Segoe UI", 12, "bold"), bg="#0097e6", fg="white", bd=0, padx=25, pady=8, command=self.satisi_onayla)
        btn_onayla.grid(row=1, column=1, sticky="e")

    def urunleri_yukle(self):
        """UrunManager'dan gelen ürünleri temiz bir şekilde tabloya doldurur."""
        try:
            # Tabloyu temizle
            for item in self.urun_tablo.get_children():
                self.urun_tablo.delete(item)
                
            # Ürün listesini menajerden al
            urunler = self.urun_manager.urun_listele() # ya da urunleri_getir()
            
            if urunler:
                for u in urunler:
                    # SİHİRLİ DOKUNUŞ: MySQL prosedüründen dönebilecek tüm olası kolon isimlerini kontrol ediyoruz
                    urun_id = u.get("id") or u.get("UrunID") or u.get("urun_id") or list(u.values())[0]
                    urun_adi = u.get("urun_adi") or u.get("UrunAdi") or u.get("adi")
                    fiyat = u.get("fiyat") or u.get("Fiyat") or u.get("BirimFiyat") or 0.0
                    stok = u.get("stok_miktari") or u.get("StokMiktari") or u.get("stok") or 0
                    
                    self.urun_tablo.insert("", "end", values=(
                        urun_id,
                        urun_adi,
                        f"{float(fiyat):.2f}",
                        stok
                    ))
        except Exception as e:
            print(f"[UI Hata] Ürünler listelenirken eşleşme hatası: {e}")


    def sepete_ekle(self):
        """Sol tablodan seçilen ürünü belirtilen miktarda sağdaki sepete ekler."""
        secili_satir = self.urun_tablo.selection()
        if not secili_satir:
            messagebox.showwarning("Uyarı", "Lütfen sepete eklemek için sol tablodan bir ürün seçin!")
            return
            
        miktar_str = self.txt_miktar.get().strip()
        if not miktar_str.isdigit() or int(miktar_str) <= 0:
            messagebox.showwarning("Uyarı", "Lütfen geçerli (pozitif bir tam sayı) bir miktar girin!")
            return
            
        miktar = int(miktar_str)
        urun_verileri = self.urun_tablo.item(secili_satir, "values")
        
        # GÜVENLİK KONTROLÜ: Tablodan okunan ID 'None' metni mi kontrolü
        raw_id = str(urun_verileri[0]).strip()
        if not raw_id or raw_id == "None":
            messagebox.showerror("Hata", "Seçilen ürünün geçerli bir kimliği (ID) okunamadı! Lütfen sayfayı yenileyin.")
            return

        try:
            urun_id = int(raw_id)
            urun_adi = urun_verileri[1]
            birim_fiyat = float(urun_verileri[2])
            stok_miktari = int(urun_verileri[3])
            
            if miktar > stok_miktari:
                messagebox.showerror("Stok Yetersiz", f"Dükkanda sadece {stok_miktari} adet {urun_adi} mevcut!")
                return
                
            ara_toplam = birim_fiyat * miktar
            
            for sepet_urunu in self.sepet_listesi:
                if sepet_urunu["urun_id"] == urun_id:
                    if sepet_urunu["miktar"] + miktar > stok_miktari:
                        messagebox.showerror("Stok Yetersiz", "Sepetteki miktar dükkan stok limitini aşıyor!")
                        return
                    sepet_urunu["miktar"] += miktar
                    sepet_urunu["ara_toplam"] = sepet_urunu["miktar"] * birim_fiyat
                    self.sepeti_guncelle_ekran()
                    return

            self.sepet_listesi.append({
                "urun_id": urun_id,
                "urun_adi": urun_adi,
                "birim_fiyat": birim_fiyat,
                "miktar": miktar,
                "ara_toplam": ara_toplam
            })
            
            self.sepeti_guncelle_ekran()
        except ValueError:
            messagebox.showerror("Hata", "Veri dönüştürme hatası! Tablo verileri geçersiz.")

    def sepeti_guncelle_ekran(self):
        """Arka plandaki sepet listesini görsel Treeview tablosuna yansıtır ve toplam tutarı hesaplar."""
        for item in self.sepet_tablo.get_children():
            self.sepet_tablo.delete(item)
            
        genel_toplam = 0.0
        for eleman in self.sepet_listesi:
            self.sepet_tablo.insert("", "end", values=(
                eleman["urun_adi"],
                f"{eleman['birim_fiyat']:.2f}",
                eleman["miktar"],
                f"{eleman['ara_toplam']:.2f}"
            ))
            genel_toplam += eleman["ara_toplam"]
            
        self.lbl_toplam.config(text=f"Toplam Tutar: {genel_toplam:.2f} TL")

    def satisi_onayla(self):
        """Sepetteki ürünleri BL katmanındaki SatisManager'a göndererek satışı veritabanına işler."""
        if not self.sepet_listesi:
            messagebox.showwarning("Uyarı", "Sepetiniz boş! Boş sepetle satış onaylanamaz.")
            return
            
        cevap = messagebox.askyesno("Satış Onayı", "Satış işlemini tamamlamak istediğinize emin misiniz?")
        if cevap:
            try:
                basarili_mi = self.satis_manager.satis_yap(self.sepet_listesi)
                
                if basarili_mi:
                    messagebox.showinfo("Başarılı", "Satış işlemi başarıyla kaydedildi, stoklar güncellendi!")
                    self.sepet_temizle()
                    self.urunleri_yukle()
                else:
                    messagebox.showerror("Hata", "Satış gerçekleştirilirken iş mantığı katmanda bir sorun oluştu.")
            except Exception as e:
                messagebox.showerror("Hata", f"Satış onaylanırken bir hata meydana geldi: {e}")

    def sepet_temizle(self):
        """Sepet listesini ve ekrandaki sepet tablosunu sıfırlar."""
        self.sepet_listesi.clear()
        self.sepeti_guncelle_ekran()
        self.txt_miktar.delete(0, tk.END)
        self.txt_miktar.insert(0, "1")