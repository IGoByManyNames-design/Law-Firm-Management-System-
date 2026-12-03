-- MySQL dump 10.13  Distrib 5.1.33, for Win64 (unknown)
--
-- Host: localhost    Database: project
-- ------------------------------------------------------
-- Server version	5.1.33-community

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `cases`
--

DROP TABLE IF EXISTS `cases`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `cases` (
  `case_no` varchar(16) NOT NULL,
  `client_name` varchar(50) DEFAULT NULL,
  `status` varchar(20) DEFAULT NULL,
  `lead_lawyer_id` varchar(16) DEFAULT NULL,
  `lawyer_2` varchar(16) DEFAULT NULL,
  `lawyer_3` varchar(16) DEFAULT NULL,
  `lawyer_4` varchar(16) DEFAULT NULL,
  PRIMARY KEY (`case_no`),
  KEY `lead_lawyer_id` (`lead_lawyer_id`),
  KEY `fk_lawyer_2` (`lawyer_2`),
  KEY `fk_lawyer_3` (`lawyer_3`),
  KEY `fk_lawyer_4` (`lawyer_4`),
  CONSTRAINT `cases_ibfk_1` FOREIGN KEY (`lead_lawyer_id`) REFERENCES `lawyers` (`emp_id`) ON DELETE SET NULL,
  CONSTRAINT `fk_lawyer_2` FOREIGN KEY (`lawyer_2`) REFERENCES `lawyers` (`emp_id`),
  CONSTRAINT `fk_lawyer_3` FOREIGN KEY (`lawyer_3`) REFERENCES `lawyers` (`emp_id`),
  CONSTRAINT `fk_lawyer_4` FOREIGN KEY (`lawyer_4`) REFERENCES `lawyers` (`emp_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cases`
--

LOCK TABLES `cases` WRITE;
/*!40000 ALTER TABLE `cases` DISABLE KEYS */;
INSERT INTO `cases` VALUES ('C-101','Acme Corporation','Open','L010','L001',NULL,NULL),('C-102','Wayne Enterprises','Open','L017',NULL,NULL,NULL),('C-103','Stark Industries','Open','L008','L003',NULL,NULL),('C-104','Globex Corporation','Open','L009','L004','L024',NULL),('C-105','Soylent Corp','Open','L008','L002','L013','L025'),('C-106','Initech','Open','L001',NULL,NULL,NULL),('C-107','Umbrella Corporation','Open','L022',NULL,NULL,NULL),('C-108','Wonka Industries','Open','L003','L018','L022',NULL),('C-109','Cyberdyne Systems','Open','L012',NULL,NULL,NULL),('C-110','Oscorp','Open','L006','L004','L002','L015'),('C-111','LexCorp','Open','L023',NULL,NULL,NULL),('C-112','Massive Dynamic','Open','L005','L014',NULL,NULL),('C-113','Hooli','Open','L019',NULL,NULL,NULL),('C-114','Pied Piper','Open','L008',NULL,NULL,NULL),('C-115','Aviato','Open','L018',NULL,NULL,NULL),('C-116','Raviga Capital','Open','L001','L024',NULL,NULL),('C-117','Endframe','Open','L007','L017','L012',NULL),('C-118','Bachmanity','Open','L007',NULL,NULL,NULL),('C-119','Tres Comas','Open','L016','L005','L021',NULL),('C-120','Vandelay Industries','Open','L011','L014',NULL,NULL),('C-121','Kramerica','Open','L010','L020','L015',NULL),('C-122','Dunder Mifflin','Open','L015','L020',NULL,NULL),('C-123','Sabre','Open','L018',NULL,NULL,NULL),('C-124','Michael Scott Paper Co','Open','L007',NULL,NULL,NULL),('C-125','Serenity','Open','L009',NULL,NULL,NULL),('C-126','Blue Sun','Open','L016','L020','L005',NULL),('C-127','Tyrell Corporation','Open','L017',NULL,NULL,NULL),('C-128','Weyland-Yutani','Open','L007','L002',NULL,NULL),('C-129','Omni Consumer Products','Open','L010','L008','L011','L005'),('C-130','Virtucon','Open','L004','L025','L013','L011'),('C-131','Gringotts','Open','L013',NULL,NULL,NULL),('C-132','Daily Planet','Open','L012',NULL,NULL,NULL),('C-133','Central Perk','Open','L009',NULL,NULL,NULL),('C-134','Cheers','Open','L019',NULL,NULL,NULL),('C-135','MacLarens','Open','L010','L002',NULL,NULL),('C-136','Los Pollos Hermanos','Open','L014',NULL,NULL,NULL),('C-137','Madrigal Electromotive','Open','L019',NULL,NULL,NULL),('C-138','A1A Car Wash','Open','L024',NULL,NULL,NULL),('C-139','Wolfram & Hart','Open','L023',NULL,NULL,NULL),('C-140','Buy More','Open','L001','L004','L022',NULL),('C-141','Sterling Cooper','Open','L017',NULL,NULL,NULL),('C-142','SCDP','Open','L009','L024',NULL,NULL),('C-143','Oceanic Airlines','Open','L019',NULL,NULL,NULL),('C-144','Dharma Initiative','Open','L011',NULL,NULL,NULL),('C-145','Starkington','Open','L023',NULL,NULL,NULL),('C-146','Pearson Specter','Open','L021',NULL,NULL,NULL),('C-147','Rand Enterprises','Open','L021',NULL,NULL,NULL),('C-148','Kord Industries','Open','L015',NULL,NULL,NULL),('C-149','Queen Consolidated','Open','L025',NULL,NULL,NULL),('C-150','S.T.A.R. Labs','Open','L014',NULL,NULL,NULL),('C-151','Palmer Tech','Open','L020',NULL,NULL,NULL),('C-152','Ferris Aircraft','Open','L003','L025','L012','L022'),('C-153','Goliath National Bank','Open','L023',NULL,NULL,NULL),('C-154','Duff Corporation','Open','L018',NULL,NULL,NULL),('C-155','Slurm Factory','Open','L003','L013',NULL,NULL),('C-156','Planet Express','Unassiged',NULL,NULL,NULL,NULL),('C-157','MomCorp','Unassigned',NULL,NULL,NULL,NULL),('C-158','Krusty Krab','Unassigned',NULL,NULL,NULL,NULL),('C-159','Chum Bucket','Unassigned',NULL,NULL,NULL,NULL),('C-160','Wernham Hogg','Unassigned',NULL,NULL,NULL,NULL),('C-161','Reynholm Industries','Unassigned',NULL,NULL,NULL,NULL),('C-162','Bowers & Burghardt','Unassigned',NULL,NULL,NULL,NULL),('C-163','Test','Unassigned',NULL,NULL,NULL,NULL);
/*!40000 ALTER TABLE `cases` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `hearings`
--

DROP TABLE IF EXISTS `hearings`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `hearings` (
  `hearing_id` int(11) NOT NULL AUTO_INCREMENT,
  `case_no` varchar(16) DEFAULT NULL,
  `hearing_date` date DEFAULT NULL,
  `hearing_number` int(11) DEFAULT NULL,
  `verdict` varchar(255) DEFAULT NULL,
  `venue` varchar(30) DEFAULT NULL,
  `level_of_court` varchar(30) DEFAULT NULL,
  `is_done` varchar(4) DEFAULT NULL,
  PRIMARY KEY (`hearing_id`),
  KEY `case_no` (`case_no`),
  CONSTRAINT `hearings_ibfk_1` FOREIGN KEY (`case_no`) REFERENCES `cases` (`case_no`) ON DELETE CASCADE
) ENGINE=InnoDB AUTO_INCREMENT=152 DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `hearings`
--

LOCK TABLES `hearings` WRITE;
/*!40000 ALTER TABLE `hearings` DISABLE KEYS */;
INSERT INTO `hearings` VALUES (1,'C-101','2026-06-18',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(2,'C-101','2026-07-18',2,'Further Hearings','New Delhi','Supreme Court','Yes'),(3,'C-102','2026-06-19',1,'Further Hearings','Jaipur','District Court','Yes'),(4,'C-102','2026-07-19',2,'Further Hearings','Jaipur','District Court','Yes'),(5,'C-103','2026-06-20',1,'Further Hearings','Bengaluru','High Court','Yes'),(6,'C-103','2026-07-20',2,'Further Hearings','Bengaluru','High Court','Yes'),(7,'C-104','2026-06-21',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(8,'C-104','2026-07-21',2,'Further Hearings','New Delhi','Supreme Court','Yes'),(9,'C-105','2026-06-22',1,'Further Hearings','Pune','District Court','Yes'),(10,'C-105','2026-07-22',2,'Further Hearings','Pune','District Court','Yes'),(11,'C-106','2026-06-23',1,'Further Hearings','Chennai','High Court','Yes'),(12,'C-106','2026-07-23',2,'Further Hearings','Chennai','High Court','Yes'),(13,'C-107','2026-06-24',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(14,'C-107','2026-07-24',2,'Further Hearings','New Delhi','Supreme Court','Yes'),(15,'C-108','2026-06-25',1,'Further Hearings','Lucknow','District Court','Yes'),(16,'C-108','2026-07-25',2,'Further Hearings','Lucknow','District Court','Yes'),(17,'C-109','2026-06-26',1,'Further Hearings','Hyderabad','High Court','Yes'),(18,'C-109','2026-07-26',2,'Further Hearings','Hyderabad','High Court','Yes'),(19,'C-110','2026-06-27',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(20,'C-110','2026-07-27',2,'Further Hearings','New Delhi','Supreme Court','Yes'),(21,'C-111','2026-07-28',1,'Further Hearings','Ahmedabad','District Court','Yes'),(22,'C-112','2026-07-01',1,'Further Hearings','Kolkata','High Court','Yes'),(23,'C-113','2026-07-02',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(24,'C-114','2026-07-03',1,'Further Hearings','Chandigarh','District Court','Yes'),(25,'C-115','2026-07-04',1,'Further Hearings','Mumbai','High Court','Yes'),(26,'C-116','2026-07-05',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(27,'C-117','2026-07-06',1,'Further Hearings','Jaipur','District Court','Yes'),(28,'C-118','2026-07-07',1,'Further Hearings','Bengaluru','High Court','Yes'),(29,'C-119','2026-07-08',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(30,'C-120','2026-07-09',1,'Further Hearings','Pune','District Court','Yes'),(31,'C-121','2026-07-10',1,'Further Hearings','Chennai','High Court','Yes'),(32,'C-122','2026-07-11',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(33,'C-123','2026-07-12',1,'Further Hearings','Lucknow','District Court','Yes'),(34,'C-124','2026-07-13',1,'Further Hearings','Hyderabad','High Court','Yes'),(35,'C-125','2026-07-14',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(36,'C-126','2026-07-15',1,'Further Hearings','Ahmedabad','District Court','Yes'),(37,'C-127','2026-07-16',1,'Further Hearings','Kolkata','High Court','Yes'),(38,'C-128','2026-07-17',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(39,'C-129','2026-07-18',1,'Further Hearings','Chandigarh','District Court','Yes'),(40,'C-130','2026-07-19',1,'Further Hearings','Mumbai','High Court','Yes'),(41,'C-131','2026-05-20',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(42,'C-131','2026-06-20',2,'Further Hearings','New Delhi','Supreme Court','Yes'),(43,'C-131','2026-07-20',3,'Further Hearings','New Delhi','Supreme Court','Yes'),(44,'C-132','2026-05-21',1,'Further Hearings','Jaipur','District Court','Yes'),(45,'C-132','2026-06-21',2,'Further Hearings','Jaipur','District Court','Yes'),(46,'C-132','2026-07-21',3,'Further Hearings','Jaipur','District Court','Yes'),(47,'C-133','2026-05-22',1,'Further Hearings','Bengaluru','High Court','Yes'),(48,'C-133','2026-06-22',2,'Further Hearings','Bengaluru','High Court','Yes'),(49,'C-133','2026-07-22',3,'Further Hearings','Bengaluru','High Court','Yes'),(50,'C-134','2026-05-23',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(51,'C-134','2026-06-23',2,'Further Hearings','New Delhi','Supreme Court','Yes'),(52,'C-134','2026-07-23',3,'Further Hearings','New Delhi','Supreme Court','Yes'),(53,'C-135','2026-05-24',1,'Further Hearings','Pune','District Court','Yes'),(54,'C-135','2026-06-24',2,'Further Hearings','Pune','District Court','Yes'),(55,'C-135','2026-07-24',3,'Further Hearings','Pune','District Court','Yes'),(56,'C-136','2026-05-25',1,'Further Hearings','Chennai','High Court','Yes'),(57,'C-136','2026-06-25',2,'Further Hearings','Chennai','High Court','Yes'),(58,'C-136','2026-07-25',3,'Further Hearings','Chennai','High Court','Yes'),(59,'C-137','2026-05-26',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(60,'C-137','2026-06-26',2,'Further Hearings','New Delhi','Supreme Court','Yes'),(61,'C-137','2026-07-26',3,'Further Hearings','New Delhi','Supreme Court','Yes'),(62,'C-138','2026-05-27',1,'Further Hearings','Lucknow','District Court','Yes'),(63,'C-138','2026-06-27',2,'Further Hearings','Lucknow','District Court','Yes'),(64,'C-138','2026-07-27',3,'Further Hearings','Lucknow','District Court','Yes'),(65,'C-139','2026-05-28',1,'Further Hearings','Hyderabad','High Court','Yes'),(66,'C-139','2026-06-28',2,'Further Hearings','Hyderabad','High Court','Yes'),(67,'C-139','2026-07-28',3,'Further Hearings','Hyderabad','High Court','Yes'),(68,'C-140','2026-05-01',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(69,'C-140','2026-06-01',2,'Further Hearings','New Delhi','Supreme Court','Yes'),(70,'C-140','2026-07-01',3,'Further Hearings','New Delhi','Supreme Court','Yes'),(71,'C-141','2026-07-02',1,'Further Hearings','Ahmedabad','District Court','Yes'),(72,'C-142','2026-07-03',1,'Further Hearings','Kolkata','High Court','Yes'),(73,'C-143','2026-07-04',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(74,'C-144','2026-07-05',1,'Further Hearings','Chandigarh','District Court','Yes'),(75,'C-145','2026-07-06',1,'Further Hearings','Mumbai','High Court','Yes'),(76,'C-146','2026-07-07',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(77,'C-147','2026-07-08',1,'Further Hearings','Jaipur','District Court','Yes'),(78,'C-148','2026-07-09',1,'Further Hearings','Bengaluru','High Court','Yes'),(79,'C-149','2026-07-10',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(80,'C-150','2026-07-11',1,'Further Hearings','Pune','District Court','Yes'),(81,'C-151','2026-07-12',1,'Further Hearings','Chennai','High Court','Yes'),(82,'C-152','2026-07-13',1,'Further Hearings','New Delhi','Supreme Court','Yes'),(83,'C-101','2026-08-01',3,'Pending','New Delhi','Supreme Court','No'),(84,'C-102','2026-08-02',3,'Pending','Jaipur','District Court','No'),(85,'C-103','2026-08-03',3,'Pending','Bengaluru','High Court','No'),(86,'C-104','2026-08-04',3,'Pending','New Delhi','Supreme Court','No'),(87,'C-105','2026-08-05',3,'Pending','Pune','District Court','No'),(88,'C-106','2026-08-06',3,'Pending','Chennai','High Court','No'),(89,'C-107','2026-08-07',3,'Pending','New Delhi','Supreme Court','No'),(90,'C-108','2026-08-08',3,'Pending','Lucknow','District Court','No'),(91,'C-109','2026-08-09',3,'Pending','Hyderabad','High Court','No'),(92,'C-110','2026-08-10',3,'Pending','New Delhi','Supreme Court','No'),(93,'C-111','2026-08-11',2,'Pending','Ahmedabad','District Court','No'),(94,'C-112','2026-08-12',2,'Pending','Kolkata','High Court','No'),(95,'C-113','2026-08-13',2,'Pending','New Delhi','Supreme Court','No'),(96,'C-114','2026-08-14',2,'Pending','Chandigarh','District Court','No'),(97,'C-115','2026-08-15',2,'Pending','Mumbai','High Court','No'),(98,'C-116','2026-08-16',2,'Pending','New Delhi','Supreme Court','No'),(99,'C-117','2026-08-17',2,'Pending','Jaipur','District Court','No'),(100,'C-118','2026-08-18',2,'Pending','Bengaluru','High Court','No'),(101,'C-119','2026-08-19',2,'Pending','New Delhi','Supreme Court','No'),(102,'C-120','2026-08-20',2,'Pending','Pune','District Court','No'),(103,'C-121','2026-08-21',2,'Pending','Chennai','High Court','No'),(104,'C-122','2026-08-22',2,'Pending','New Delhi','Supreme Court','No'),(105,'C-123','2026-08-23',2,'Pending','Lucknow','District Court','No'),(106,'C-124','2026-08-24',2,'Pending','Hyderabad','High Court','No'),(107,'C-125','2026-08-25',2,'Pending','New Delhi','Supreme Court','No'),(108,'C-126','2026-08-26',2,'Pending','Ahmedabad','District Court','No'),(109,'C-127','2026-08-27',2,'Pending','Kolkata','High Court','No'),(110,'C-128','2026-08-28',2,'Pending','New Delhi','Supreme Court','No'),(111,'C-129','2026-08-29',2,'Pending','Chandigarh','District Court','No'),(112,'C-130','2026-08-30',2,'Pending','Mumbai','High Court','No'),(113,'C-131','2026-08-31',4,'Pending','New Delhi','Supreme Court','No'),(114,'C-132','2026-09-01',4,'Pending','Jaipur','District Court','No'),(115,'C-133','2026-09-02',4,'Pending','Bengaluru','High Court','No'),(116,'C-134','2026-09-03',4,'Pending','New Delhi','Supreme Court','No'),(117,'C-135','2026-09-04',4,'Pending','Pune','District Court','No'),(118,'C-136','2026-09-05',4,'Pending','Chennai','High Court','No'),(119,'C-137','2026-09-06',4,'Pending','New Delhi','Supreme Court','No'),(120,'C-138','2026-09-07',4,'Pending','Lucknow','District Court','No'),(121,'C-139','2026-09-08',4,'Pending','Hyderabad','High Court','No'),(122,'C-140','2026-09-09',4,'Pending','New Delhi','Supreme Court','No'),(123,'C-141','2026-09-10',2,'Pending','Ahmedabad','District Court','No'),(124,'C-142','2026-09-11',2,'Pending','Kolkata','High Court','No'),(125,'C-143','2026-09-12',2,'Pending','New Delhi','Supreme Court','No'),(126,'C-144','2026-09-13',2,'Pending','Chandigarh','District Court','No'),(127,'C-145','2026-09-14',2,'Pending','Mumbai','High Court','No'),(128,'C-146','2026-09-15',2,'Pending','New Delhi','Supreme Court','No'),(129,'C-147','2026-09-16',2,'Pending','Jaipur','District Court','No'),(130,'C-148','2026-09-17',2,'Pending','Bengaluru','High Court','No'),(131,'C-149','2026-09-18',2,'Pending','New Delhi','Supreme Court','No'),(132,'C-150','2026-09-19',2,'Pending','Pune','District Court','No'),(133,'C-151','2026-09-20',2,'Pending','Chennai','High Court','No'),(134,'C-152','2026-09-21',2,'Pending','New Delhi','Supreme Court','No'),(136,'C-153','2026-08-01',1,'Pending','Chennai','District Court','No'),(137,'C-154','2026-08-02',1,'Pending','Ahmedabad','High Court','No'),(138,'C-155','2026-08-03',1,'Pending','Pune','Supreme Court','No'),(139,'C-156','2026-08-04',1,'Pending','Mumbai','District Court','No'),(140,'C-157','2026-08-05',1,'Pending','New Delhi','High Court','No'),(141,'C-158','2026-08-06',1,'Pending','Chennai','Supreme Court','No'),(142,'C-159','2026-08-07',1,'Pending','Ahmedabad','District Court','No'),(143,'C-160','2026-08-08',1,'Pending','Pune','High Court','No'),(144,'C-161','2026-08-09',1,'Pending','Mumbai','Supreme Court','No'),(145,'C-162','2026-08-10',1,'Pending','New Delhi','District Court','No'),(151,'C-163','2026-07-10',1,'Pending','Ahmedabad','District Court','No');
/*!40000 ALTER TABLE `hearings` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `lawyers`
--

DROP TABLE IF EXISTS `lawyers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8 */;
CREATE TABLE `lawyers` (
  `emp_id` varchar(16) NOT NULL,
  `first_name` varchar(16) NOT NULL,
  `last_name` varchar(16) NOT NULL,
  `date_of_joining` date DEFAULT NULL,
  `position` varchar(32) NOT NULL,
  `salary` int(11) NOT NULL,
  `case_bonus` int(11) DEFAULT '0',
  `is_available` varchar(3) NOT NULL,
  `won` int(11) DEFAULT '0',
  `lost` int(11) DEFAULT '0',
  PRIMARY KEY (`emp_id`)
) ENGINE=InnoDB DEFAULT CHARSET=latin1;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `lawyers`
--

LOCK TABLES `lawyers` WRITE;
/*!40000 ALTER TABLE `lawyers` DISABLE KEYS */;
INSERT INTO `lawyers` VALUES ('L001','James','Smith','2023-01-15','Junior Partner',1000000,10500,'no',0,0),('L002','Mary','Johnson','2023-02-10','Paralegal',500000,2000,'no',0,0),('L003','Robert','Williams','2022-05-14','Associate',750000,6000,'no',0,0),('L004','Patricia','Brown','2021-09-01','Junior Partner',1000000,0,'no',0,0),('L005','Jennifer','Jones','2019-11-15','Senior Partner',2500000,7500,'no',0,0),('L006','Michael','Garcia','2015-03-22','Name Partner',4000000,0,'yes',0,0),('L007','Linda','Miller','2024-01-10','Paralegal',500000,9500,'no',0,0),('L008','Elizabeth','Davis','2023-06-18','Associate',750000,6000,'no',0,0),('L009','William','Rodriguez','2022-08-24','Junior Partner',1000000,15000,'no',0,0),('L010','David','Martinez','2018-04-12','Senior Partner',2500000,2500,'no',0,0),('L011','Richard','Hernandez','2014-07-19','Junior Partner',1000000,11000,'no',0,0),('L012','Susan','Lopez','2023-11-05','Associate',750000,7875,'no',0,0),('L013','Joseph','Gonzalez','2022-10-01','Associate',750000,8250,'no',0,0),('L014','Thomas','Wilson','2021-03-14','Junior Partner',1000000,19000,'no',0,0),('L015','Charles','Anderson','2020-01-20','Senior Partner',2500000,15000,'no',0,0),('L016','Christopher','Thomas','2016-09-05','Name Partner',4000000,3000,'yes',0,0),('L017','Barbara','Taylor','2024-02-28','Paralegal',500000,10250,'no',0,0),('L018','Matthew','Moore','2023-04-17','Associate',750000,16875,'no',0,0),('L019','Daniel','Jackson','2022-01-11','Junior Partner',1000000,22000,'no',0,0),('L020','Mark','Martin','2017-12-01','Senior Partner',2500000,16250,'no',0,0),('L021','Donald','Lee','2013-05-14','Name Partner',4000000,22500,'yes',0,0),('L022','Nancy','Perez','2023-08-12','Paralegal',500000,2750,'no',0,0),('L023','Paul','Thompson','2022-09-09','Associate',750000,19875,'no',0,0),('L024','Andrew','White','2021-06-21','Junior Partner',1000000,12000,'no',0,0),('L025','Ronald','Walker','2011-04-04','Associate',750000,5250,'no',0,0);
/*!40000 ALTER TABLE `lawyers` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-07-23 13:58:24
