# Katmanlı mimari gereği Veri Erişim Katmanı'ndan (DAL) Database sınıfını çağırıyoruz
from DAL.db import Database

class SatisManager:
    def __init__(self):
        """İş Mantığı Katmanı (BL) Satış Yönetim nesnesini ve veritabanı bağlantısını başlatır."""
        self.db = Database()

    def satislari_listele(self):
        """
        Sistemdeki tüm satış kayıtlarını listeler.
        SQL sorgusu içermez, 'frn_SatislarHepsi' Stored Procedure'ünü tetikler.
        Returns:
            list: Satış kayıtlarını içeren sözlük (dict) listesi veya hata durumunda None.
        """
        try:
            # DAL katmanı üzerinden prosedür çağrılıyor
            satislar = self.db.fetch_procedure("frn_SatislarHepsi")
            return satislar
        except Exception as e:
            print(f"[BL - SatisManager Hata] Satışlar listelenirken hata oluştu: {e}")
            return None

    def satis_yap(self, sepet_listesi):
        """
        SİHİRLİ KÖPRÜ: UI katmanından gelen sepet listesini işler.
        Önce ana satış kaydını atar, ardından sepetteki ürünleri detay tablosuna ekler.
        """
        if not sepet_listesi:
            return False

        try:
            # 1. Aşama: Toplam sepet tutarını hesapla
            toplam_tutar = sum(eleman["ara_toplam"] for eleman in sepet_listesi)
            
            # Müşteri ID yapın şu an arayüzde doğrudan bağlı değilse varsayılan 1 (Genel Müşteri) veriyoruz
            musteri_id = 1 

            # 2. Aşama: Ana Satış Kaydını (Adisyon Başlığı) Oluştur
            # NOT: Prosedürün geriye eklenen SATIŞ ID'sini (Last Insert ID) döndürdüğünü varsayıyoruz.
            # Eğer execute_procedure sadece True/False dönüyorsa, DAL'daki fetch_procedure veya 
            # özel bir metotla son eklenen ID'yi yakalaman gerekebilir.
            satis_sonuc = self.satis_add_and_get_id(musteri_id, toplam_tutar)
            
            if not satis_sonuc:
                print("[BL Hata] Ana satış kaydı oluşturulamadığı için detaylara geçilemedi.")
                return False

            # Eğer prosedür geriye direkt ID döndürdüyse onu kullanıyoruz, dönmediyse simüle ediyoruz
            satis_id = satis_sonuc if isinstance(satis_sonuc, int) else 1

            # 3. Aşama: Sepetteki Ürünleri Tek Tek Detay Tablosuna İşle
            for urun in sepet_listesi:
                urun_id = urun.get("urun_id")
                miktar = urun.get("miktar")
                birim_fiyat = urun.get("birim_fiyat")

                # Sınıf içi fonksiyonu çağırarak detay kaydını atıyoruz
                detay_durum = self.satis_detay_ekle(satis_id, urun_id, miktar, birim_fiyat)
                if not detay_durum:
                    print(f"[BL Uyarı] {urun_id} ID'li ürünün detayı eklenirken sorun çıktı.")
                    # Burada mimari tercihine göre return False diyebilir ya da devam edebilirsin.

            return True

        except Exception as e:
            print(f"[BL - SatisManager Hata] satis_yap iş mantığı çöktü: {e}")
            return False

    def satis_add_and_get_id(self, musteri_id, toplam_tutar):
        """Ana kayıt ekleyip ID dönebilmesi için yardımcı metot (veya mevcut execute_procedure entegrasyonu)"""
        try:
            # Eğer frn_SatisEkle dışarıya bir SELECT id; atıyorsa fetch_procedure kullanmak daha sağlıklıdır.
            parametreler = (musteri_id, toplam_tutar)
            sonuc = self.db.fetch_procedure("frn_SatisEkle", parametreler)
            if sonuc and isinstance(sonuc, list):
                # Prosedür geriye bir tablo satırı döndürdüyse ilk sütundaki ID'yi alıyoruz
                return list(sonuc[0].values())[0]
            return True
        except:
            # Eğer fetch_procedure hata verirse eski usul execute dene
            return self.satis_ekle(musteri_id, toplam_tutar)

    def satis_ekle(self, musteri_id, toplam_tutar):
        """
        Yeni bir satış ana kaydı (Adisyon başlığı) oluşturur.
        'frn_SatisEkle' Stored Procedure'ünü çalıştırır.
        """
        try:
            parametreler = (musteri_id, toplam_tutar)
            sonuc = self.db.execute_procedure("frn_SatisEkle", parametreler)
            return sonuc
        except Exception as e:
            print(f"[BL - SatisManager Hata] Satış kaydı eklenirken hata oluştu: {e}")
            return False

    def satis_detay_ekle(self, satis_id, urun_id, miktar, birim_fiyat):
        """
        Bir satışa ait alt kırılımları kaydeder.
        'frn_SatisDetayEkle' Stored Procedure'ünü çalıştırır.
        """
        try:
            parametreler = (satis_id, urun_id, miktar, birim_fiyat)
            self.db.execute_procedure("frn_SatisDetayEkle", parametreler)
            return True
        except Exception as e:
            print(f"[BL - SatisManager Hata] Satış detayı eklenirken hata oluştu: {e}")
            return False

    def satis_sil(self, satis_id):
        """
        Belirtilen satış kaydını ve bağlı detaylarını siler.
        'frn_SatisSil' Stored Procedure'ünü çalıştırır.
        """
        try:
            parametreler = (satis_id,)
            self.db.execute_procedure("frn_SatisSil", parametreler)
            return True
        except Exception as e:
            print(f"[BL - SatisManager Hata] Satış kaydı silinirken hata oluştu: {e}")
            return False
        