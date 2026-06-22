from DAL.db import Database

class UrunManager:
    """
    İş Mantığı Katmanı (Business Layer) - Ürün Yönetim Sınıfı.
    UI katmanı ile DAL (Veri Erişim Katmanı) arasında köprü görevi görür.
    Arayüzden gelen ürün verilerini kontrol eder ve veritabanı prosedürlerini tetikler.
    """

    def __init__(self):
        """DAL katmanındaki Database sınıfından bir nesne başlatır."""
        self.db = Database()

    def urun_listele(self):
        """
        Sistemdeki tüm ürünleri listelemek için 'frn_UrunlerHepsi' 
        prosedürünü tetikler.
        
        :return: Ürün verilerini içeren sözlük yapısında bir liste (list of dict)
        """
        try:
            # DAL katmanındaki fetch_procedure metodu ile verileri çekiyoruz
            urunler = self.db.fetch_procedure("frn_UrunlerHepsi")
            return urunler
        except Exception as e:
            print(f"[BL Hata] Ürün listesi çekilirken hata oluştu: {e}")
            return []

    def urunleri_getir(self):
        """
        Arayüzün (SatisForm) hem listelemede hem de sepete eklemede 
        hata fırlatmasını önlemek için hem küçük hem büyük harf anahtarlarıyla veri döner.
        """
        ham_urunler = self.urun_listele()
        donusturulmus_urunler = []
        
        for u in ham_urunler:
            # Hem küçük harfli hem büyük harfli anahtarları aynı anda ekliyoruz
            donusturulmus_urunler.append({
                "id": u.get("ID"),
                "ID": u.get("ID"),
                "kategori_id": u.get("KategoriID"),
                "KategoriID": u.get("KategoriID"),
                "urun_adi": u.get("UrunAdi"),
                "UrunAdi": u.get("UrunAdi"),
                "fiyat": u.get("Fiyat"),
                "Fiyat": u.get("Fiyat"),
                "stok_miktari": u.get("Stok"),
                "Stok": u.get("Stok")
            })
        return donusturulmus_urunler

    def urun_ekle(self, *args, **kwargs):
        """
        Gelen parametreleri otomatik ayrıştırır ve 'frn_UrunEkle' prosedürünü çağırır.
        Hem tek tek parametre gönderimini hem de sözlük (dict) gönderimini destekler.
        """
        # Eğer veri tek bir sözlük (dict) olarak geldiyse ayıkla
        if len(args) == 1 and isinstance(args[0], dict):
            veri = args[0]
            kategori_id = veri.get("kategori_id") or veri.get("KategoriID")
            urun_adi = veri.get("urun_adi") or veri.get("UrunAdi")
            fiyat = veri.get("fiyat") or veri.get("Fiyat")
            stok_miktari = veri.get("stok_miktari") or veri.get("Stok")
        else:
            # Parametreler tek tek gönderildiyse sırasıyla eşitle
            kategori_id = args[0] if len(args) > 0 else kwargs.get("kategori_id")
            urun_adi = args[1] if len(args) > 1 else kwargs.get("urun_adi")
            fiyat = args[2] if len(args) > 2 else kwargs.get("fiyat")
            stok_miktari = args[3] if len(args) > 3 else kwargs.get("stok_miktari")

        # İş Mantığı Kontrolü (Validation)
        if kategori_id is None or urun_adi is None or not str(urun_adi).strip() or fiyat is None or stok_miktari is None:
            print("[BL Uyarı] Ürün ekleme başarısız: Tüm alanların doldurulması zorunludur.")
            return False
        
        try:
            if float(fiyat) < 0 or int(stok_miktari) < 0:
                print("[BL Uyarı] Ürün ekleme başarısız: Fiyat veya stok miktarı negatif olamaz.")
                return False

            parametreler = (int(kategori_id), str(urun_adi).strip(), float(fiyat), int(stok_miktari))
            sonuc = self.db.execute_procedure("frn_UrunEkle", parametreler)
            return sonuc
        except Exception as e:
            print(f"[BL Hata] Ürün eklenirken hata oluştu: {e}")
            return False

    def urun_guncelle(self, id, kategori_id, urun_adi, fiyat, stok_miktari):
        """
        Mevcut bir ürünün bilgilerini güncellemek için 'frn_UrunGuncelle' 
        prosedürünü çağırır.
        """
        # İş Mantığı Kontrolü (Validation)
        if not id or kategori_id is None or not urun_adi.strip() or fiyat is None or stok_miktari is None:
            print("[BL Uyarı] Ürün güncelleme başarısız: Geçersiz veya eksik veri girişi.")
            return False

        try:
            if float(fiyat) < 0 or int(stok_miktari) < 0:
                print("[BL Uyarı] Ürün güncelleme başarısız: Fiyat veya stok miktarı negatif olamaz.")
                return False

            # Güncelleme prosedürü parametre sırası: ID, KategoriID, UrunAdi, Fiyat, StokMiktari
            parametreler = (int(id), int(kategori_id), urun_adi.strip(), float(fiyat), int(stok_miktari))
            sonuc = self.db.execute_procedure("frn_UrunGuncelle", parametreler)
            return sonuc
        except Exception as e:
            print(f"[BL Hata] Ürün güncellenirken hata oluştu: {e}")
            return False

    def urun_sil(self, id):
        """
        Belirtilen ID'ye sahip ürünü silmek için 'frn_UrunSil' 
        prosedürünü çağırır.
        """
        if not id:
            print("[BL Uyarı] Ürün silme başarısız: Geçersiz ID.")
            return False

        try:
            # Tek elemanlı tuple tanımlarken sonuna virgül koyarak paketliyoruz
            parametreler = (int(id),)
            sonuc = self.db.execute_procedure("frn_UrunSil", parametreler)
            return sonuc
        except Exception as e:
            print(f"[BL Hata] Ürün silinirken hata oluştu: {e}")
            return False