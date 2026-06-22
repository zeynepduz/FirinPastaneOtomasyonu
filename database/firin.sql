-- MySQL dump 10.13  Distrib 8.0.44, for Win64 (x86_64)
--
-- Host: localhost    Database: firinpastanedb
-- ------------------------------------------------------
-- Server version	8.0.44

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `frn_kategoriler`
--

DROP TABLE IF EXISTS `frn_kategoriler`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_kategoriler` (
  `kategori_id` int NOT NULL AUTO_INCREMENT,
  `kategori_adi` varchar(64) NOT NULL,
  PRIMARY KEY (`kategori_id`),
  UNIQUE KEY `kategori_adi` (`kategori_adi`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_kategoriler`
--

LOCK TABLES `frn_kategoriler` WRITE;
/*!40000 ALTER TABLE `frn_kategoriler` DISABLE KEYS */;
INSERT INTO `frn_kategoriler` VALUES (3,'İçecekler'),(1,'Pastalar'),(2,'Poğaçalar');
/*!40000 ALTER TABLE `frn_kategoriler` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_kullanicilar`
--

DROP TABLE IF EXISTS `frn_kullanicilar`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_kullanicilar` (
  `kullanici_id` int NOT NULL AUTO_INCREMENT,
  `kullanici_adi` varchar(64) NOT NULL,
  `sifre` varchar(100) NOT NULL,
  `rol` varchar(32) NOT NULL,
  PRIMARY KEY (`kullanici_id`),
  UNIQUE KEY `kullanici_adi` (`kullanici_adi`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_kullanicilar`
--

LOCK TABLES `frn_kullanicilar` WRITE;
/*!40000 ALTER TABLE `frn_kullanicilar` DISABLE KEYS */;
INSERT INTO `frn_kullanicilar` VALUES (1,'admin','1234','Yönetici');
/*!40000 ALTER TABLE `frn_kullanicilar` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_malzemeler`
--

DROP TABLE IF EXISTS `frn_malzemeler`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_malzemeler` (
  `malzeme_id` int NOT NULL AUTO_INCREMENT,
  `tedarikci_id` int NOT NULL,
  `malzeme_adi` varchar(128) NOT NULL,
  `stok_miktari` int NOT NULL DEFAULT '0',
  `birim` varchar(25) NOT NULL,
  PRIMARY KEY (`malzeme_id`),
  UNIQUE KEY `malzeme_adi` (`malzeme_adi`),
  KEY `tedarikci_id` (`tedarikci_id`),
  CONSTRAINT `frn_malzemeler_ibfk_1` FOREIGN KEY (`tedarikci_id`) REFERENCES `frn_tedarikciler` (`tedarikci_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_malzemeler`
--

LOCK TABLES `frn_malzemeler` WRITE;
/*!40000 ALTER TABLE `frn_malzemeler` DISABLE KEYS */;
/*!40000 ALTER TABLE `frn_malzemeler` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_musteriler`
--

DROP TABLE IF EXISTS `frn_musteriler`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_musteriler` (
  `musteri_id` int NOT NULL AUTO_INCREMENT,
  `musteri_ad` varchar(64) NOT NULL,
  `musteri_soyad` varchar(64) NOT NULL,
  `musteri_tel` varchar(25) NOT NULL,
  PRIMARY KEY (`musteri_id`),
  UNIQUE KEY `musteri_tel` (`musteri_tel`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_musteriler`
--

LOCK TABLES `frn_musteriler` WRITE;
/*!40000 ALTER TABLE `frn_musteriler` DISABLE KEYS */;
INSERT INTO `frn_musteriler` VALUES (1,'hasan','kaya','5006007080');
/*!40000 ALTER TABLE `frn_musteriler` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_odemeler`
--

DROP TABLE IF EXISTS `frn_odemeler`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_odemeler` (
  `odeme_id` int NOT NULL AUTO_INCREMENT,
  `siparis_id` int NOT NULL,
  `odeme_tarihi` datetime DEFAULT CURRENT_TIMESTAMP,
  `odeme_tutari` decimal(10,2) NOT NULL,
  `odeme_turu` varchar(32) NOT NULL,
  PRIMARY KEY (`odeme_id`),
  UNIQUE KEY `siparis_id` (`siparis_id`),
  CONSTRAINT `frn_odemeler_ibfk_1` FOREIGN KEY (`siparis_id`) REFERENCES `frn_siparisler` (`siparis_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_odemeler`
--

LOCK TABLES `frn_odemeler` WRITE;
/*!40000 ALTER TABLE `frn_odemeler` DISABLE KEYS */;
/*!40000 ALTER TABLE `frn_odemeler` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_siparis_detay`
--

DROP TABLE IF EXISTS `frn_siparis_detay`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_siparis_detay` (
  `siparis_detay_id` int NOT NULL AUTO_INCREMENT,
  `siparis_id` int NOT NULL,
  `urun_id` int NOT NULL,
  `miktar` int NOT NULL,
  `birim_fiyat` decimal(10,2) NOT NULL,
  PRIMARY KEY (`siparis_detay_id`),
  KEY `siparis_id` (`siparis_id`),
  KEY `urun_id` (`urun_id`),
  CONSTRAINT `frn_siparis_detay_ibfk_1` FOREIGN KEY (`siparis_id`) REFERENCES `frn_siparisler` (`siparis_id`),
  CONSTRAINT `frn_siparis_detay_ibfk_2` FOREIGN KEY (`urun_id`) REFERENCES `frn_urunler` (`urun_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_siparis_detay`
--

LOCK TABLES `frn_siparis_detay` WRITE;
/*!40000 ALTER TABLE `frn_siparis_detay` DISABLE KEYS */;
/*!40000 ALTER TABLE `frn_siparis_detay` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_siparisler`
--

DROP TABLE IF EXISTS `frn_siparisler`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_siparisler` (
  `siparis_id` int NOT NULL AUTO_INCREMENT,
  `musteri_id` int NOT NULL,
  `siparis_tarihi` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `toplam_tutar` decimal(10,2) NOT NULL,
  PRIMARY KEY (`siparis_id`),
  KEY `musteri_id` (`musteri_id`),
  CONSTRAINT `frn_siparisler_ibfk_1` FOREIGN KEY (`musteri_id`) REFERENCES `frn_musteriler` (`musteri_id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_siparisler`
--

LOCK TABLES `frn_siparisler` WRITE;
/*!40000 ALTER TABLE `frn_siparisler` DISABLE KEYS */;
INSERT INTO `frn_siparisler` VALUES (4,1,'2026-06-22 04:20:05',0.00);
/*!40000 ALTER TABLE `frn_siparisler` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_tedarikciler`
--

DROP TABLE IF EXISTS `frn_tedarikciler`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_tedarikciler` (
  `tedarikci_id` int NOT NULL AUTO_INCREMENT,
  `firma_adi` varchar(128) NOT NULL,
  `telefon` varchar(25) DEFAULT NULL,
  PRIMARY KEY (`tedarikci_id`),
  UNIQUE KEY `telefon` (`telefon`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_tedarikciler`
--

LOCK TABLES `frn_tedarikciler` WRITE;
/*!40000 ALTER TABLE `frn_tedarikciler` DISABLE KEYS */;
/*!40000 ALTER TABLE `frn_tedarikciler` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_uretimler`
--

DROP TABLE IF EXISTS `frn_uretimler`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_uretimler` (
  `uretim_id` int NOT NULL AUTO_INCREMENT,
  `urun_id` int NOT NULL,
  `uretim_tarihi` datetime DEFAULT CURRENT_TIMESTAMP,
  `uretimilen_miktar` int NOT NULL,
  PRIMARY KEY (`uretim_id`),
  KEY `urun_id` (`urun_id`),
  CONSTRAINT `frn_uretimler_ibfk_1` FOREIGN KEY (`urun_id`) REFERENCES `frn_urunler` (`urun_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_uretimler`
--

LOCK TABLES `frn_uretimler` WRITE;
/*!40000 ALTER TABLE `frn_uretimler` DISABLE KEYS */;
/*!40000 ALTER TABLE `frn_uretimler` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `frn_urunler`
--

DROP TABLE IF EXISTS `frn_urunler`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `frn_urunler` (
  `urun_id` int NOT NULL AUTO_INCREMENT,
  `kategori_id` int NOT NULL,
  `urun_adi` varchar(128) NOT NULL,
  `fiyat` decimal(10,2) NOT NULL,
  `stok_miktari` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`urun_id`),
  UNIQUE KEY `urun_adi` (`urun_adi`),
  KEY `kategori_id` (`kategori_id`),
  CONSTRAINT `frn_urunler_ibfk_1` FOREIGN KEY (`kategori_id`) REFERENCES `frn_kategoriler` (`kategori_id`),
  CONSTRAINT `frn_urunler_chk_1` CHECK ((`fiyat` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `frn_urunler`
--

LOCK TABLES `frn_urunler` WRITE;
/*!40000 ALTER TABLE `frn_urunler` DISABLE KEYS */;
INSERT INTO `frn_urunler` VALUES (4,1,'pasta',200.00,10),(5,2,'börek',50.00,30),(6,3,'simit',30.00,50);
/*!40000 ALTER TABLE `frn_urunler` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-06-22  4:27:46
