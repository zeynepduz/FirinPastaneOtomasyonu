from DAL.db import Database

class MusteriManager:
    """
    İş Mantığı Katmanı (Business Layer) - Müşteri Yönetim Sınıfı.
    UI katmanı ile DAL (Veri Erişim Katmanı) arasında köprü görevi görür.
    Arayüzden gelen verileri kontrol eder ve veritabanı prosedürlerini tetikler.
    """

    def __init__(self):
        """DAL katmanındaki Database sınıfından bir nesne başlatır."""
        self.db = Database()

    def musteri_listele(self):
        """
        Sistemdeki tüm müşterileri listelemek için 'frn_MusterilerHepsi' 
        prosedürünü tetikler.
        
        :return: Müşteri verilerini içeren sözlük yapısında bir liste (list of dict)
        """
        try:
            # DAL katmanındaki fetch_procedure metodu ile verileri çekiyoruz
            musteriler = self.db.fetch_procedure("frn_MusterilerHepsi")
            return musteriler
        except Exception as e:
            print(f"[BL Hata] Müşteri listesi çekilirken hata oluştu: {e}")
            return []

    def musteri_ekle(self, ad, soyad, telefon):
        """
        Yeni bir müşteri eklemek için arayüzden gelen verileri doğrular 
        ve 'frn_MusteriEkle' prosedürünü çağırır.
        
        :param ad: Müşterinin adı (str)
        :param soyad: Müşterinin soyadı (str)
        :param telefon: Müşterinin telefon numarası (str)
        :return: İşlem başarılı ise True, başarısız veya eksik veri varsa False
        """
        # İş Mantığı Kontrolü (Validation): Alanlar boş bırakılamaz
        if not ad.strip() or not soyad.strip() or not telefon.strip():
            print("[BL Uyarı] Müşteri ekleme başarısız: Tüm alanların doldurulması zorunludur.")
            return False

        try:
            # Prosedürün beklediği parametreleri tuple olarak hazırlıyoruz
            parametreler = (ad.strip(), soyad.strip(), telefon.strip())
            
            # Veri ekleme işlemi sonuç döndürmediği için execute_procedure kullanıyoruz
            sonuc = self.db.execute_procedure("frn_MusteriEkle", parametreler)
            return sonuc
        except Exception as e:
            print(f"[BL Hata] Müşteri eklenirken hata oluştu: {e}")
            return False

    def musteri_guncelle(self, id, ad, soyad, telefon):
        """
        Mevcut bir müşterinin bilgilerini güncellemek için 'frn_MusteriGuncelle' 
        prosedürünü çağırır.
        
        :param id: Güncellenecek müşterinin benzersiz kimliği (int)
        :param ad: Yeni adı (str)
        :param soyad: Yeni soyadı (str)
        :param telefon: Yeni telefon numarası (str)
        :return: İşlem başarılı ise True, başarısız ise False
        """
        # İş Mantığı Kontrolü (Validation): ID ve alanların doğruluğu
        if not id or not ad.strip() or not soyad.strip() or not telefon.strip():
            print("[BL Uyarı] Müşteri güncelleme başarısız: Geçersiz veri girişi.")
            return False

        try:
            # Güncelleme prosedürü parametre sırası: ID, Ad, Soyad, Telefon
            parametreler = (int(id), ad.strip(), soyad.strip(), telefon.strip())
            sonuc = self.db.execute_procedure("frn_MusteriGuncelle", parametreler)
            return sonuc
        except Exception as e:
            print(f"[BL Hata] Müşteri güncellenirken hata oluştu: {e}")
            return False

    def musteri_sil(self, id):
        """
        Belirtilen ID'ye sahip müşteriyi silmek için 'frn_MusteriSil' 
        prosedürünü çağırır.
        
        :param id: Silinecek müşterinin benzersiz kimliği (int)
        :return: İşlem başarılı ise True, başarısız ise False
        """
        if not id:
            print("[BL Uyarı] Müşteri silme başarısız: Geçersiz ID.")
            return False

        try:
            # Tek elemanlı tuple tanımlarken sonuna virgül koymayı unutmuyoruz
            parametreler = (int(id),)
            sonuc = self.db.execute_procedure("frn_MusteriSil", parametreler)
            return sonuc
        except Exception as e:
            print(f"[BL Hata] Müşteri silinirken hata oluştu: {e}")
            return False