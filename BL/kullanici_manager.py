from DAL.db import Database

class KullaniciManager:
    def __init__(self):
        self.db = Database()

    def giris_kontrol(self, kullanici_adi, sifre):
        try:
            kullanicilar = self.db.fetch_procedure("frn_KullanicilarHepsi")
            
            # DEBUG SATIRI: Veritabanından tam olarak ne geliyor terminalde görelim
            print("[DEBUG - Gelen Veri]:", kullanicilar)
            
            for k in kullanicilar:
                # Hem küçük hem büyük harf ihtimallerine karşı esnek kontrol:
                k_adi = k.get("kullanici_adi") or k.get("KullaniciAdi")
                k_sifre = k.get("sifre") or k.get("Sifre")
                
                if str(k_adi) == kullanici_adi and str(k_sifre) == sifre:
                    return k  
            return None
        except Exception as e:
            print(f"[BL Hata] Giriş kontrolü yapılırken hata oluştu: {e}")
            return None