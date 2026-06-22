# Katmanlı mimari gereği Veri Erişim Katmanı'ndan (DAL) Database sınıfını projemize dahil ediyoruz
from DAL.db import Database

class SiparisManager:
    def __init__(self):
        """İş Mantığı Katmanı (BL) Sipariş Yönetim nesnesini ve veritabanı bağlantısını başlatır."""
        self.db = Database()

    def siparisleri_listele(self):
        """
        Sistemde kayıtlı olan tüm ileri tarihli veya mevcut siparişleri listeler.
        SQL sorgusu barındırmaz, 'frn_SiparislerHepsi' Stored Procedure'ünü tetikler.
        Returns:
            list: Sipariş kayıtlarını içeren sözlük (dict) listesi veya hata durumunda None.
        """
        try:
            # DAL katmanı üzerinden ilgili prosedür çağrılıyor
            siparisler = self.db.fetch_procedure("frn_SiparislerHepsi")
            return siparisler
        except Exception as e:
            print(f"[BL - SiparisManager Hata] Siparişler listelenirken hata oluştu: {e}")
            return None

    def siparisleri_getir(self):
        """
        SİHİRLİ DOKUNUŞ: UI katmanındaki (SiparisForm) isimlendirme uyuşmazlığını çözer.
        Arayüzün beklediği 'siparisleri_getir' çağrısını 'siparisleri_listele' metoduna yönlendirir.
        """
        return self.siparisleri_listele()

    def siparis_ekle(self, musteri_id, teslim_tarihi, teslim_saati, aciklama, kaparo, kalan_tutar):
        try:
            parametreler = (musteri_id, teslim_tarihi, teslim_saati, aciklama, kaparo, kalan_tutar)
            sonuc = self.db.execute_procedure("frn_SiparisEkle", parametreler)
            return sonuc
        except Exception as e:
            # Burası gerçek hatayı konsola yazdıracak:
            print("\n" + "="*50)
            print(f"[VERİTABANI HATASI DETAYI]: {e}")
            print("="*50 + "\n")
            return False

    def siparis_guncelle(self, id, musteri_id, teslim_tarihi, teslim_saati, aciklama, kaparo, kalan_tutar):
        """
        Mevcut bir siparişin teslim bilgilerini, açıklamasını veya ödeme durumunu günceller.
        'frn_SiparisGuncelle' Stored Procedure'ünü çalıştırır.
        """
        try:
            parametreler = (id, musteri_id, teslim_tarihi, teslim_saati, aciklama, kaparo, kalan_tutar)
            self.db.execute_procedure("frn_SiparisGuncelle", parametreler)
            return True
        except Exception as e:
            print(f"[BL - SiparisManager Hata] Sipariş güncellenirken hata oluştu: {e}")
            return False

    def siparis_sil(self, id):
        """
        Belirtilen benzersiz ID'ye sahip sipariş kaydını sistemden kaldırır.
        'frn_SiparisSil' Stored Procedure'ünü çalıştırır.
        """
        try:
            parametreler = (id,)
            self.db.execute_procedure("frn_SiparisSil", parametreler)
            return True
        except Exception as e:
            print(f"[BL - SiparisManager Hata] Sipariş silinirken hata oluştu: {e}")
            return False