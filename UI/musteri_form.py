import tkinter as tk
from tkinter import ttk, messagebox
from BL.musteri_manager import MusteriManager

class MusteriForm:
    """
    Sunum Katmanı (User Interface) - Müşteri Yönetim Formu.
    Kullanıcının müşteriler üzerinde CRUD işlemlerini yapmasını sağlayan modern arayüz ekranı.
    """
    
    def __init__(self, root):
        """Arayüz bileşenlerini, tablo yapısını ve BL bağlantılarını başlatır."""
        self.root = root
        self.root.title("Müşteri Yönetimi - Fırın & Pastane Otomasyonu")
        self.root.geometry("750x500")
        self.root.configure(bg="#f8f9fa")
        
        # İş Mantığı Katmanı (Business Layer) nesnemizi çağırıyoruz
        self.manager = MusteriManager()

        # --- SOL TARAF: FORM ALANLARI VE BUTONLAR (KART YAPISI) ---
        frame_sol = tk.LabelFrame(
            self.root, 
            text=" Müşteri Bilgileri ", 
            font=("Helvetica", 11, "bold"), 
            bg="#f8f9fa", 
            fg="#495057",
            padx=15, 
            pady=15
        )
        frame_sol.place(x=15, y=15, width=280, height=470)

        # Müşteri ID (Salt Okunur / Read-Only)
        tk.Label(frame_sol, text="Müşteri ID:", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=2)
        self.ent_id = tk.Entry(frame_sol, font=("Helvetica", 10), state="readonly", readonlybackground="#e9ecef", bd=1, relief="solid")
        self.ent_id.pack(fill="x", pady=5)

        # Ad
        tk.Label(frame_sol, text="Ad:", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=2)
        self.ent_ad = tk.Entry(frame_sol, font=("Helvetica", 10), bd=1, relief="solid")
        self.ent_ad.pack(fill="x", pady=5)

        # Soyad
        tk.Label(frame_sol, text="Soyad:", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=2)
        self.ent_soyad = tk.Entry(frame_sol, font=("Helvetica", 10), bd=1, relief="solid")
        self.ent_soyad.pack(fill="x", pady=5)

        # Telefon
        tk.Label(frame_sol, text="Telefon:", font=("Helvetica", 9, "bold"), bg="#f8f9fa", fg="#6c757d").pack(anchor="w", pady=2)
        self.ent_telefon = tk.Entry(frame_sol, font=("Helvetica", 10), bd=1, relief="solid")
        self.ent_telefon.pack(fill="x", pady=5)

        # --- AKSİYON BUTONLARI ---
        btn_stil = {"font": ("Helvetica", 9, "bold"), "fg": "white", "cursor": "hand2", "bd": 0, "pady": 6}

        tk.Button(frame_sol, text="Ekle", bg="#28a745", command=self.ekle, **btn_stil).pack(fill="x", pady=4)
        tk.Button(frame_sol, text="Güncelle", bg="#ffc107", fg="#212529", command=self.guncelle, font=("Helvetica", 9, "bold"), cursor="hand2", bd=0, pady=6).pack(fill="x", pady=4)
        tk.Button(frame_sol, text="Sil", bg="#dc3545", command=self.sil, **btn_stil).pack(fill="x", pady=4)
        tk.Button(frame_sol, text="Temizle", bg="#6c757d", command=self.temizle, **btn_stil).pack(fill="x", pady=4)
        
        # Listele Butonu (Alt kısma vurgulu mavi ton)
        tk.Button(frame_sol, text="Yenile / Listele", bg="#007bff", command=self.listele, **btn_stil).pack(fill="x", pady=(15, 0))

        # --- SAĞ TARAF: VERİ TABLOSU (TREEVIEW) ---
        frame_sag = tk.Frame(self.root, bg="#f8f9fa")
        frame_sag.place(x=310, y=23, width=425, height=462)

        # Tablo Tasarımı
        stil_tablo = ttk.Style()
        stil_tablo.theme_use("clam")
        stil_tablo.configure("Treeview", font=("Helvetica", 9), rowheight=25, background="white", fieldbackground="white")
        stil_tablo.configure("Treeview.Heading", font=("Helvetica", 9, "bold"), background="#e9ecef", foreground="#495057")

        # Treeview ve Scrollbar Kurulumu
        scroll_y = ttk.Scrollbar(frame_sag, orient="vertical")
        self.tablo = ttk.Treeview(
            frame_sag, 
            columns=("ID", "Ad", "Soyad", "Telefon"), 
            show="headings", 
            yscrollcommand=scroll_y.set
        )
        scroll_y.config(command=self.tablo.yview)
        scroll_y.pack(side="right", fill="y")
        self.tablo.pack(side="left", fill="both", expand=True)

        # Kolon Başlıkları ve Genişlikleri
        self.tablo.heading("ID", text="ID")
        self.tablo.heading("Ad", text="Ad")
        self.tablo.heading("Soyad", text="Soyad")
        self.tablo.heading("Telefon", text="Telefon")

        self.tablo.column("ID", width=45, anchor="center")
        self.tablo.column("Ad", width=110, anchor="w")
        self.tablo.column("Soyad", width=110, anchor="w")
        self.tablo.column("Telefon", width=120, anchor="center")

        # Tablo Olay Dinleyicileri (Satır Seçildiğinde Formu Doldurma)
        self.tablo.bind("<<TreeviewSelect>>", self.satir_sec)
        self.tablo.bind("<Double-1>", lambda event: self.satir_sec(event))

        # Açılışta verileri otomatik listele
        self.listele()

    def listele(self):
        """BL katmanından tüm müşterileri çeker ve Treeview tablosunu günceller."""
        # Mevcut tablo satırlarını temizle
        for item in self.tablo.get_children():
            self.tablo.delete(item)

        # BL üzerinden veritabanındaki frn_MusterilerHepsi prosedürünü çağırır
        musteriler = self.manager.musteri_listele()
        
        for m in musteriler:
            # Stored Procedure çıktısındaki AS takılarına (ID, Ad, Soyad, Telefon) uygun çekilir
            self.tablo.insert("", "end", values=(m["ID"], m["Ad"], m["Soyad"], m["Telefon"]))

    def ekle(self):
        """Formdaki verileri alarak sisteme yeni müşteri ekler."""
        ad = self.ent_ad.get().strip()
        soyad = self.ent_soyad.get().strip()
        tel = self.ent_telefon.get().strip()

        if not ad or not soyad or not tel:
            messagebox.showwarning("Eksik Alan", "Lütfen Ad, Soyad ve Telefon alanlarını doldurun!")
            return

        # BL Katmanına verileri gönderir
        basarili = self.manager.musteri_ekle(ad, soyad, tel)
        if basarili:
            messagebox.showinfo("Başarılı", "Müşteri sisteme başarıyla eklendi.")
            self.temizle()
            self.listele()
        else:
            messagebox.showerror("Hata", "Müşteri eklenirken veritabanında bir hata oluştu!")

    def guncelle(self):
        """Seçili müşterinin bilgilerini günceller."""
        musteri_id = self.ent_id.get()
        ad = self.ent_ad.get().strip()
        soyad = self.ent_soyad.get().strip()
        tel = self.ent_telefon.get().strip()

        if not musteri_id:
            messagebox.showwarning("Seçim Eksik", "Lütfen güncellemek istediğiniz müşteriyi tablodan seçin!")
            return

        if not ad or not soyad or not tel:
            messagebox.showwarning("Eksik Alan", "Güncellenecek alanlar boş bırakılamaz!")
            return

        basarili = self.manager.musteri_guncelle(musteri_id, ad, soyad, tel)
        if basarili:
            messagebox.showinfo("Başarılı", "Müşteri bilgileri güncellendi.")
            self.temizle()
            self.listele()
        else:
            messagebox.showerror("Hata", "Güncelleme işlemi gerçekleştirilemedi!")

    def sil(self):
        """Seçili müşteriyi sistemden siler."""
        musteri_id = self.ent_id.get