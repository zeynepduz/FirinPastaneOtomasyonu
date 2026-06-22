import tkinter as tk
from tkinter import ttk, messagebox
from BL.urun_manager import UrunManager

class UrunForm:
    """
    Sunum Katmanı (User Interface) - Ürün Yönetim Formu.
    Main.py Ana Penceresi ile tam uyumlu, esnek (Responsive) tasarım sürümü.
    """
    
    def __init__(self, root):
        """Arayüz bileşenlerini, tablo yapısını ve BL bağlantılarını başlatır."""
        self.root = root
        
        # İş Mantığı Katmanı (Business Layer) nesnemizi çağırıyoruz
        self.manager = UrunManager()

        frame_sol = tk.LabelFrame(
            self.root, 
            text=" Ürün Bilgileri ", 
            font=("Helvetica", 11, "bold"), 
            bg="#f8f9fa", 
            fg="#495057",
            padx=15, 
            pady=10,
            width=300 
        )
        frame_sol.pack_propagate(False) 
        frame_sol.pack(side="left", fill="both", padx=15, pady=15)

        # Ürün ID (Salt Okunur / Read-Only)
        tk.Label(frame_sol, text="Ürün ID:", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=1)
        self.ent_id = tk.Entry(frame_sol, font=("Helvetica", 10), state="readonly", readonlybackground="#e9ecef", bd=1, relief="solid")
        self.ent_id.pack(fill="x", pady=4)

        # Kategori ID
        tk.Label(frame_sol, text="Kategori ID:", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=1)
        self.ent_kategori_id = tk.Entry(frame_sol, font=("Helvetica", 10), bd=1, relief="solid")
        self.ent_kategori_id.pack(fill="x", pady=4)

        # Ürün Adı
        tk.Label(frame_sol, text="Ürün Adı:", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=1)
        self.ent_urun_adi = tk.Entry(frame_sol, font=("Helvetica", 10), bd=1, relief="solid")
        self.ent_urun_adi.pack(fill="x", pady=4)

        # Fiyat
        tk.Label(frame_sol, text="Fiyat (TL):", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=1)
        self.ent_fiyat = tk.Entry(frame_sol, font=("Helvetica", 10), bd=1, relief="solid")
        self.ent_fiyat.pack(fill="x", pady=4)

        # Stok Miktarı
        tk.Label(frame_sol, text="Stok Miktarı:", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=1)
        self.ent_stok_miktari = tk.Entry(frame_sol, font=("Helvetica", 10), bd=1, relief="solid")
        self.ent_stok_miktari.pack(fill="x", pady=4)

        # --- AKSİYON BUTONLARI ---
        btn_stil = {"font": ("Helvetica", 9, "bold"), "fg": "white", "cursor": "hand2", "bd": 0, "pady": 5}

        tk.Button(frame_sol, text="Ekle", bg="#28a745", command=self.ekle, **btn_stil).pack(fill="x", pady=3)
        tk.Button(frame_sol, text="Güncelle", bg="#ffc107", fg="#212529", command=self.guncelle, font=("Helvetica", 9, "bold"), cursor="hand2", bd=0, pady=5).pack(fill="x", pady=3)
        tk.Button(frame_sol, text="Sil", bg="#dc3545", command=self.sil, **btn_stil).pack(fill="x", pady=3)
        tk.Button(frame_sol, text="Temizle", bg="#6c757d", command=self.temizle, **btn_stil).pack(fill="x", pady=3)
        
        # Listele Butonu
        tk.Button(frame_sol, text="Yenile / Listele", bg="#007bff", command=self.listele, **btn_stil).pack(fill="x", pady=(10, 0))

        # --- SAĞ TARAF: VERİ TABLOSU (TREEVIEW) ---
        frame_sag = tk.Frame(self.root, bg="#f8f9fa")
        frame_sag.pack(side="right", fill="both", expand=True, padx=15, pady=15)

        # Tablo Tasarımı
        stil_tablo = ttk.Style()
        stil_tablo.theme_use("clam")
        stil_tablo.configure("Treeview", font=("Helvetica", 9), rowheight=25, background="white", fieldbackground="white")
        stil_tablo.configure("Treeview.Heading", font=("Helvetica", 9, "bold"), background="#e9ecef", foreground="#495057")

        # Treeview ve Scrollbar Kurulumu
        scroll_y = ttk.Scrollbar(frame_sag, orient="vertical")
        self.tablo = ttk.Treeview(
            frame_sag, 
            columns=("ID", "KategoriID", "UrunAdi", "Fiyat", "Stok"), 
            show="headings", 
            yscrollcommand=scroll_y.set
        )
        scroll_y.config(command=self.tablo.yview)
        scroll_y.pack(side="right", fill="y")
        self.tablo.pack(side="left", fill="both", expand=True)

        # Kolon Başlıkları ve Genişlikleri
        self.tablo.heading("ID", text="ID")
        self.tablo.heading("KategoriID", text="Kategori ID")
        self.tablo.heading("UrunAdi", text="Ürün Adı")
        self.tablo.heading("Fiyat", text="Fiyat")
        self.tablo.heading("Stok", text="Stok")

        self.tablo.column("ID", width=45, anchor="center")
        self.tablo.column("KategoriID", width=80, anchor="center")
        self.tablo.column("UrunAdi", width=150, anchor="w")
        self.tablo.column("Fiyat", width=70, anchor="e")
        self.tablo.column("Stok", width=70, anchor="center")

        # Tablo Olay Dinleyicileri
        self.tablo.bind("<<TreeviewSelect>>", self.satir_sec)
        self.tablo.bind("<Double-1>", lambda event: self.satir_sec(event))

        self.root.pack(fill="both", expand=True)

        # Açılışta verileri otomatik listele
        self.listele()

    def listele(self):
        """BL katmanından tüm ürünleri çeker ve Treeview tablosunu günceller."""
        for item in self.tablo.get_children():
            self.tablo.delete(item)

        urunler = self.manager.urun_listele()
        for u in urunler:
            # Sihirli Dokunuş: Veritabanındaki procedure çıktısının Büyük Harf alias yapısıyla eşleştirildi.
            self.tablo.insert("", "end", values=(u["ID"], u["KategoriID"], u["UrunAdi"], u["Fiyat"], u["Stok"]))

    def ekle(self):
        """Formdaki verileri alarak sisteme yeni ürün ekler."""
        kat_id = self.ent_kategori_id.get().strip()
        ad = self.ent_urun_adi.get().strip()
        fiyat = self.ent_fiyat.get().strip()
        stok = self.ent_stok_miktari.get().strip()

        if not kat_id or not ad or not fiyat or not stok:
            messagebox.showwarning("Eksik Alan", "Lütfen tüm alanları doldurun!")
            return

        # UrunManager'ın esnek veri kabul eden yapısına parametreleri gönderiyoruz
        basarili = self.manager.urun_ekle(kat_id, ad, fiyat, stok)
        if basarili:
            messagebox.showinfo("Başarılı", "Ürün sisteme başarıyla eklendi.")
            self.temizle()
            self.listele()
        else:
            messagebox.showerror("Hata", "Ürün eklenirken bir hata oluştu! Girdileri kontrol edin.")

    def guncelle(self):
        """Seçili ürünün bilgilerini günceller."""
        urun_id = self.ent_id.get()
        kat_id = self.ent_kategori_id.get().strip()
        ad = self.ent_urun_adi.get().strip()
        fiyat = self.ent_fiyat.get().strip()
        stok = self.ent_stok_miktari.get().strip()

        if not urun_id:
            messagebox.showwarning("Seçim Eksik", "Lütfen güncellemek istediğiniz ürünü tablodan seçin!")
            return

        if not kat_id or not ad or not fiyat or not stok:
            messagebox.showwarning("Eksik Alan", "Güncellenecek alanlar boş bırakılamaz!")
            return

        basarili = self.manager.urun_guncelle(urun_id, kat_id, ad, fiyat, stok)
        if basarili:
            messagebox.showinfo("Başarılı", "Ürün bilgileri güncellendi.")
            self.temizle()
            self.listele()
        else:
            messagebox.showerror("Hata", "Güncelleme işlemi gerçekleştirilemedi!")

    def sil(self):
        """Seçili ürünü sistemden siler."""
        urun_id = self.ent_id.get()

        if not urun_id:
            messagebox.showwarning("Seçim Eksik", "Lütfen silmek istediğiniz ürünü tablodan seçin!")
            return

        onay = messagebox.askyesno("Silme Onayı", "Seçili ürünü silmek istediğinize emin misiniz?")
        if onay:
            basarili = self.manager.urun_sil(urun_id)
            if basarili:
                messagebox.showinfo("Başarılı", "Ürün kaydı silindi.")
                self.temizle()
                self.listele()
            else:
                messagebox.showerror("Hata", "Silme işlemi başarısız oldu!")

    def temizle(self):
        """Form üzerindeki tüm metin giriş alanlarını temizler."""
        self.ent_id.config(state="normal")
        self.ent_id.delete(0, tk.END)
        self.ent_id.config(state="readonly")
        
        self.ent_kategori_id.delete(0, tk.END)
        self.ent_urun_adi.delete(0, tk.END)
        self.ent_fiyat.delete(0, tk.END)
        self.ent_stok_miktari.delete(0, tk.END)
        
        if self.tablo.selection():
            self.tablo.selection_remove(self.tablo.selection())

    def satir_sec(self, event):
        """Tablodan seçilen satırdaki bilgileri otomatik olarak sol taraftaki form alanlarına doldurur."""
        secili_satir = self.tablo.selection()
        if not secili_satir:
            return

        veri = self.tablo.item(secili_satir, "values")
        if veri:
            self.ent_id.config(state="normal")
            self.ent_id.delete(0, tk.END)
            self.ent_id.insert(0, veri[0])
            self.ent_id.config(state="readonly")

            self.ent_kategori_id.delete(0, tk.END)
            self.ent_kategori_id.insert(0, veri[1])

            self.ent_urun_adi.delete(0, tk.END)
            self.ent_urun_adi.insert(0, veri[2])

            self.ent_fiyat.delete(0, tk.END)
            self.ent_fiyat.insert(0, veri[3])

            self.ent_stok_miktari.delete(0, tk.END)
            self.ent_stok_miktari.insert(0, veri[4])