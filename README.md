Fırın & Pastane Otomasyonu
Proje Hakkında

Bu proje, Veritabanı Yönetim Sistemleri II dersi final ödevi kapsamında geliştirilmiş bir Fırın ve Pastane Otomasyonu uygulamasıdır.

Sistem; müşteri, ürün, sipariş, ödeme, stok ve üretim süreçlerini merkezi bir veritabanı üzerinden yönetmek amacıyla geliştirilmiştir.

Projede MySQL veritabanı kullanılmış olup tüm veritabanı işlemleri Stored Procedure yapısı üzerinden gerçekleştirilmektedir.

Kullanılan Teknolojiler
Python
Tkinter
MySQL
MySQL Workbench
N-Katmanlı Mimari (N-Tier Architecture)
Mimari Yapı

Proje 3 katmanlı mimari kullanılarak geliştirilmiştir.

UI (Presentation Layer)

Kullanıcı arayüzünün bulunduğu katmandır.

Dosyalar:

UI/
├── login.py
├── musteri_form.py
├── urun_form.py
├── satis_form.py
└── siparis_form.py
BL (Business Layer)

İş kurallarının bulunduğu katmandır.

Dosyalar:

BL/
├── musteri_manager.py
├── urun_manager.py
├── satis_manager.py
├── siparis_manager.py
└── kullamıcı_manager.py
DAL (Data Access Layer)

Veritabanı bağlantılarının ve Stored Procedure çağrılarının bulunduğu katmandır.

Dosya:

DAL/
└── db.py
Veritabanı Yapısı

Veritabanı Adı:

FirinPastaneDB

Kullanılan Tablolar:

frn_kullanicilar
frn_musteriler
frn_kategoriler
frn_urunler
frn_siparisler
frn_siparis_detay
frn_odemeler
frn_tedarikciler
frn_malzemeler
frn_uretimler
Proje Modülleri
Kullanıcı Giriş Sistemi
Kullanıcı doğrulama
Yetki kontrolü
Güvenli giriş
Müşteri Yönetimi
Müşteri ekleme
Güncelleme
Silme
Listeleme
Ürün Yönetimi
Ürün ekleme
Güncelleme
Silme
Listeleme
Stok görüntüleme
Satış Yönetimi
Ürün seçme
Sepete ekleme
Toplam tutar hesaplama
Satış oluşturma
Sipariş Takip Sistemi
Özel sipariş oluşturma
Teslim tarihi belirleme
Kaparo bilgisi
Sipariş durumu takibi
Stored Procedure Kullanımı

Projede doğrudan SQL sorgusu kullanılmamaktadır.

Tüm işlemler Stored Procedure üzerinden gerçekleştirilmektedir.

Örnek Procedureler:

frn_MusterilerHepsi
frn_MusteriEkle
frn_MusteriGuncelle
frn_MusteriSil

frn_UrunlerHepsi
frn_UrunEkle
frn_UrunGuncelle
frn_UrunSil

frn_SiparislerHepsi
frn_SiparisEkle
frn_SiparisSil
Functionlar

Projede aşağıdaki kullanıcı tanımlı fonksiyonlar kullanılmıştır:

fn_StokDegeri

Bir ürünün toplam stok değerini hesaplar.

fn_GunlukSatisTutari

Belirli bir tarihte yapılan satışların toplamını hesaplar.

Triggerlar
trg_StokKontrol

Stok miktarı yetersizse satış yapılmasını engeller.

trg_SatisSonrasiStokDus

Satış gerçekleştirildiğinde ürün stoklarını otomatik azaltır.

Kurulum
1. Veritabanını Oluştur

MySQL Workbench üzerinden:

CREATE DATABASE FirinPastaneDB;
USE FirinPastaneDB;

Tabloları oluştur.

Stored Procedure, Function ve Trigger kodlarını çalıştır.

2. Gerekli Kütüphaneleri Kur
pip install mysql-connector-python
3. Veritabanı Bağlantısını Düzenle

DAL/db.py dosyasında:

host="localhost"
user="root"
password="şifreniz"
database="FirinPastaneDB"

bilgilerini kendi sistemine göre güncelle.

4. Uygulamayı Başlat
python main.py
Test Verileri

Örnek Kategoriler:

Ekmekler
Poğaçalar
Simitler
Kurabiyeler
Yaş Pastalar
Şerbetli Tatlılar
Sütlü Tatlılar
İçecekler
Proje Amacı

Bu proje;

Veritabanı tasarımı
İlişkisel veritabanı kullanımı
Stored Procedure kullanımı
Trigger ve Function geliştirme
Katmanlı mimari uygulama

konularını uygulamalı olarak göstermek amacıyla geliştirilmiştir.

Geliştirici
FATMA ZEYNEP DÜZ

Veritabanı Yönetim Sistemleri II Final Projesi

Fırın & Pastane Otomasyonu 🍞🎂☕