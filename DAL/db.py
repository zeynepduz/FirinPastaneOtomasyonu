import mysql.connector
from mysql.connector import Error

class Database:
    """
    Veri Erişim Katmanı (DAL) - Veritabanı Yönetim Sınıfı.
    Bu sınıf, projedeki tüm veritabanı bağlantılarını ve Stored Procedure 
    çalıştırma işlemlerini merkezi olarak yönetir.
    """
    
    def __init__(self):
        """Veritabanı bağlantı bilgilerini başlatır."""
        self.host = "localhost"
        self.database = "FirinPastaneDB"
        self.user = "root"
        self.password = "root"
        self._connection = None  # Bağlantı nesnesini saklamak için private değişken

    def connect(self):
        """
        Veritabanı sunucusuna bağlantı açar.
        Bağlantı başarılı ise connection nesnesini döndürür, başarısız ise None döndürür.
        """
        try:
            # Eğer halihazırda açık bir bağlantı yoksa veya bağlantı koptuysa yeni bağlantı aç
            if self._connection is None or not self._connection.is_connected():
                self._connection = mysql.connector.connect(
                    host=self.host,
                    database=self.database,
                    user=self.user,
                    password=self.password
                )
            return self._connection
        except Error as e:
            print(f"[DAL Hata] Veritabanına bağlanılamadı: {e}")
            self._connection = None
            return None

    def disconnect(self):
        """Açık olan veritabanı bağlantısını ve kaynakları güvenli bir şekilde kapatır."""
        try:
            if self._connection is not None and self._connection.is_connected():
                self._connection.close()
        except Error as e:
            print(f"[DAL Hata] Bağlantı kapatılırken hata oluştu: {e}")
        finally:
            self._connection = None

    def execute_procedure(self, procedure_name, params=()):
        """
        Veritabanında veri değişikliği yapan (INSERT, UPDATE, DELETE) 
        ve geriye sonuç kümesi (satırlar) DÖNDÜRMEYEN Stored Procedure'leri çalıştırır.
        
        :param procedure_name: Çalıştırılacak olan Stored Procedure adı (str)
        :param params: Procedure'e gönderilecek parametreler (tuple)
        :return: İşlem başarılı ise True, hata oluştu ise False döndürür.
        """
        conn = self.connect()
        if conn is None:
            return False

        cursor = conn.cursor()
        success = False
        try:
            # Stored Procedure'ü parametreleri ile birlikte çağırır
            cursor.callproc(procedure_name, params)
            # Değişiklikleri veritabanına kalıcı olarak kaydeder (Commit)
            conn.commit()
            success = True
        except Error as e:
            print(f"[DAL Hata] '{procedure_name}' aksiyon prosedürü çalıştırılamadı: {e}")
            # Hata durumunda yapılan işlemleri geri alır (Rollback)
            conn.rollback()
        finally:
            cursor.close()
            self.disconnect()  # Her işlem sonrasında bağlantıyı güvenli bir şekilde kapatır
            
        return success

    def fetch_procedure(self, procedure_name, params=()):
        """
        Veritabanından veri listeleyen (SELECT) ve geriye sonuç kümesi 
        DÖNDÜREN Stored Procedure'leri çalıştırır.
        
        :param procedure_name: Çalıştırılacak olan Stored Procedure adı (str)
        :param params: Procedure'e gönderilecek parametreler (tuple)
        :return: Gelen satırları sözlük (dictionary) yapısında bir liste olarak döndürür. Hata durumunda [] döner.
        """
        conn = self.connect()
        if conn is None:
            return []

        # Verilerin sütun isimleriyle (Key-Value) gelebilmesi için dictionary=True yapıldı
        cursor = conn.cursor(dictionary=True)
        results = []
        try:
            cursor.callproc(procedure_name, params)
            # Stored Procedure çıktılarından dönen sonuç kümelerini (stored_results) tarar
            for result_set in cursor.stored_results():
                results = result_set.fetchall()
        except Error as e:
            print(f"[DAL Hata] '{procedure_name}' listeleme prosedürü çalıştırılamadı: {e}")
            results = []
        finally:
            cursor.close()
            self.disconnect()  # Her işlem sonrasında bağlantıyı güvenli bir şekilde kapatır
            
        return results