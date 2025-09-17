CREATE DATABASE  IF NOT EXISTS `mydb` /*!40100 DEFAULT CHARACTER SET utf8mb3 */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `mydb`;
-- MySQL dump 10.13  Distrib 8.0.38, for macos14 (arm64)
--
-- Host: localhost    Database: mydb
-- ------------------------------------------------------
-- Server version	8.0.39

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
-- Table structure for table `author`
--

DROP TABLE IF EXISTS `author`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `author` (
  `Person_idPerson` int unsigned NOT NULL,
  PRIMARY KEY (`Person_idPerson`),
  KEY `fk_Author_Person1_idx` (`Person_idPerson`),
  CONSTRAINT `fk_Author_Person1` FOREIGN KEY (`Person_idPerson`) REFERENCES `person` (`idPerson`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `author`
--

LOCK TABLES `author` WRITE;
/*!40000 ALTER TABLE `author` DISABLE KEYS */;
INSERT INTO `author` VALUES (1),(2),(3),(4),(5),(7),(8),(10),(12),(13),(14),(16),(17),(19),(20),(23),(24),(25),(26),(28),(29),(30),(31),(33),(35),(36),(38),(42),(44),(47),(48),(51),(52),(53),(55),(56),(57),(58),(60),(62),(64),(65),(67),(69),(73),(75),(77),(80),(81),(82),(83),(84),(86),(88),(89),(90),(91),(93),(94),(98);
/*!40000 ALTER TABLE `author` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `author_has_book`
--

DROP TABLE IF EXISTS `author_has_book`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `author_has_book` (
  `Author_Person_idPerson` int unsigned NOT NULL,
  `Book_idBook` int unsigned NOT NULL,
  PRIMARY KEY (`Author_Person_idPerson`,`Book_idBook`),
  KEY `fk_Author_has_Book_Book1_idx` (`Book_idBook`),
  KEY `fk_Author_has_Book_Author1_idx` (`Author_Person_idPerson`),
  CONSTRAINT `fk_Author_has_Book_Author1` FOREIGN KEY (`Author_Person_idPerson`) REFERENCES `author` (`Person_idPerson`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_Author_has_Book_Book1` FOREIGN KEY (`Book_idBook`) REFERENCES `book` (`idBook`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `author_has_book`
--

LOCK TABLES `author_has_book` WRITE;
/*!40000 ALTER TABLE `author_has_book` DISABLE KEYS */;
INSERT INTO `author_has_book` VALUES (13,1),(36,2),(35,3),(17,4),(57,7),(33,8),(7,9),(23,12),(60,16),(56,17),(53,19),(28,20),(29,23),(51,25),(20,26),(25,26),(31,27),(38,27),(42,28),(2,29),(24,32),(48,33),(44,34),(10,35),(16,36),(31,37),(55,38),(12,39),(1,40),(14,41),(30,44),(38,45),(19,46),(26,48),(2,49),(8,49),(3,50),(4,51),(5,52),(47,54),(28,56),(20,58),(52,59),(58,60),(30,61),(26,62),(31,62),(48,63),(7,64),(5,65),(8,66),(10,69),(12,70),(17,71),(44,73),(58,75),(3,76),(33,76),(51,77),(1,78),(60,79),(23,80),(55,82),(14,83),(35,84),(51,86),(25,90),(42,91),(57,92),(29,93),(52,93),(2,94),(36,95),(17,97),(4,101),(53,102),(52,103),(3,104),(24,105),(42,106),(19,107),(30,108),(26,109),(20,111),(16,113),(28,115),(13,116),(47,119),(56,120),(38,121),(7,122),(44,123),(5,126),(58,127),(53,129),(13,132),(23,133),(33,134),(24,138),(19,140),(14,142),(8,145),(56,145),(16,146),(10,147),(35,148),(36,148),(55,149),(12,150),(57,150);
/*!40000 ALTER TABLE `author_has_book` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `book`
--

DROP TABLE IF EXISTS `book`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `book` (
  `idBook` int unsigned NOT NULL AUTO_INCREMENT,
  `Title` varchar(45) NOT NULL,
  `Quanity` int unsigned DEFAULT NULL,
  PRIMARY KEY (`idBook`),
  UNIQUE KEY `idBook_UNIQUE` (`idBook`)
) ENGINE=InnoDB AUTO_INCREMENT=591 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `book`
--

LOCK TABLES `book` WRITE;
/*!40000 ALTER TABLE `book` DISABLE KEYS */;
INSERT INTO `book` VALUES (1,'Magician',39),(2,'Mister Johnson',95),(3,'Little Night Music',59),(4,'The Shooting',7),(5,'Beyond Bedlam',28),(6,'Hills Have Eyes',78),(7,'Barbary Coast Gent',83),(8,'Finian\'s Rainbow',82),(9,'There\'s a Girl in My Soup',90),(10,'Monkey in Winter',31),(11,'Glamorous Life of Sachiko Hanai',82),(12,'Drunk Stoned Brilliant Dead',62),(13,'Stereo',68),(14,'Wild Man Blues',31),(15,'Funeral, The (Ososhiki)',64),(16,'Steel Dawn',17),(17,'Fast and the Furious',25),(18,'Gun the Man Down',67),(19,'Hui Buh: The Castle Ghost',79),(20,'Our Sunhi',76),(21,'Fist of the North Star',92),(22,'Cutter\'s Way',48),(23,'Hunting of the President',73),(24,'Pharaoh\'s Curse',65),(25,'Certified Copy (Copie conforme)',80),(26,'Princess Diaries 2: Royal Engagement',70),(27,'Endurance: Antarctic Expedition',35),(28,'History of Future Folk',49),(29,'Problem Child 2',50),(30,'Phil Spector',73),(31,'17 Girls (17 filles)',81),(32,'Network',36),(33,'Voyage to the Prehistoric Planet',66),(34,'4 for Texas',40),(35,'How Do You Write a Joe Schermann Song',88),(36,'Hard Times',83),(37,'Loving',13),(38,'Grudge 2',2),(39,'The World Forgotten',67),(40,'Ice Rink (La patinoire)',4),(41,'Night We Never Met',15),(42,'Strange Case of Dr. Jekyll and Mr. Hyde',99),(43,'Ultimate Gift',5),(44,'Loco Love (Mi Casa, Su Casa)',25),(45,'Harlan County U.S.A.',54),(46,'Unbreakable',6),(47,'Nicht mein Tag',4),(48,'Good Student (Mr. Gibb)',7),(49,'Walking With Dinosaurs',23),(50,'Simple-Minded Murder',42),(51,'Play Misty for Me',3),(52,'Bhaji on the Beach',79),(53,'Weddings and Babies',40),(54,'Where the Day Takes You',90),(55,'Mr. Skeffington',38),(56,'Manrape',95),(57,'Seven Little Foys',31),(58,'My Favorite Martian',87),(59,'Rage in Heaven',27),(60,'Goodbye Bafana (The Color of Freedom)',4),(61,'Indiana Jones and the Temple of Doom',86),(62,'Absentia',58),(63,'Inspector General',51),(64,'Code Conspiracy',95),(65,'Evocateur: The Morton Downey Jr. Movie',18),(66,'Perfect Stranger',23),(67,'Donnie Brasco',53),(68,'Rogue Cop',19),(69,'Twice Born (Venuto al mondo)',14),(70,'My Man Godfrey',48),(71,'Where the Rivers Flow North',46),(72,'Screaming Man, A (Un homme qui crie)',5),(73,'Beach Red',19),(74,'Transamerica',23),(75,'Quicksand',100),(76,'Quackser Fortune Has a Cousin in the Bronx',19),(77,'Informant!',26),(78,'Battle of Britain',33),(79,'The Whisperer in Darkness',91),(80,'Alice\'s Adventures in Wonderland',54),(81,'Message',44),(82,'Say It Isn\'t So',69),(83,'Escape',43),(84,'Cabeza de Vaca',96),(85,'Dead Zone',57),(86,'Omagh',60),(87,'Witless Protection',60),(88,'House at the End of the Street',56),(89,'Last Exit',46),(90,'Century of the Dragon',37),(91,'Fortress',22),(92,'Made in Britain',36),(93,'Beer Wars',45),(94,'Any Which Way You Can',87),(95,'The Little Fox',92),(96,'Toomorrow',90),(97,'My Life',84),(98,'Lady Dragon',96),(99,'Smoke on the Potato Fields',99),(100,'Siberian Education (Educazione siberiana)',56),(101,'Ashik Kerib',26),(102,'Circle',14),(103,'Tatort: Im Schmerz geboren',96),(104,'Jungle Fever',30),(105,'Cargo',41),(106,'The Amazing Dr. Clitterhouse',54),(107,'Colossal Youth (Juventude Em Marcha)',13),(108,'Next Man',97),(109,'Children Shouldn\'t Play with Dead Things',45),(110,'Garden',78),(111,'Secret of Moonacre',78),(112,'Distant Voices, Still Lives',57),(113,'In the Fog (V tumane)',23),(114,'Dancing at the Blue Iguana',57),(115,'Jamesy Boy',64),(116,'Walking on Sunshine',13),(117,'Color Me Blood Red',14),(118,'Lettera Amorosa',22),(119,'In Her Shoes',88),(120,'Pleasure at Her Majesty\'s',58),(121,'Glass Bottom Boat',56),(122,'Power',92),(123,'Man of No Importance',20),(124,'Ricky Gervais Live 3: Fame',35),(125,'I, Monster',75),(126,'Six Degrees of Separation',100),(127,'Charlie Chan at the Wax Museum',47),(128,'Mother',69),(129,'Material Girls',70),(130,'Prisoner of Paradise',93),(131,'Thin Blue Lie',4),(132,'Serial',32),(133,'Mooring',84),(134,'Elvis and Me',28),(135,'It\'s a Bird',62),(136,'Haunted World of Edward D. Wood Jr.',20),(137,'The Arrival of Wang',73),(138,'Hunchback',66),(139,'Return to the 36th Chamber ',1),(140,'Serious Moonlight',35),(141,'Dirty Shame',56),(142,'Internecine Project',91),(143,'Cold Light of Day',79),(144,'Funny Face',18),(145,'Taxi 4',33),(146,'Let\'s Get Harry',43),(147,'Velvet Vampire, The',52),(148,'Star Trek: Generations',89),(149,'Dante\'s Inferno',78),(150,'Stray Cat Rock: Sex Hunter ',21);
/*!40000 ALTER TABLE `book` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `customer`
--

DROP TABLE IF EXISTS `customer`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `customer` (
  `Person_idPerson` int unsigned NOT NULL,
  `RewardsPoints` int DEFAULT NULL,
  PRIMARY KEY (`Person_idPerson`),
  CONSTRAINT `fk_Customer_Person1` FOREIGN KEY (`Person_idPerson`) REFERENCES `person` (`idPerson`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `customer`
--

LOCK TABLES `customer` WRITE;
/*!40000 ALTER TABLE `customer` DISABLE KEYS */;
INSERT INTO `customer` VALUES (15,107),(18,813),(22,804),(27,986),(32,127),(34,817),(37,68),(39,341),(40,803),(45,221),(54,936),(66,689),(68,592),(72,788),(74,270),(76,371),(78,850),(79,792),(92,382),(96,908);
/*!40000 ALTER TABLE `customer` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employee`
--

DROP TABLE IF EXISTS `employee`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employee` (
  `Person_idPerson` int unsigned NOT NULL,
  `Salary` int unsigned NOT NULL,
  PRIMARY KEY (`Person_idPerson`),
  UNIQUE KEY `Person_idPerson_UNIQUE` (`Person_idPerson`),
  KEY `fk_Employee_Person_idx` (`Person_idPerson`),
  CONSTRAINT `fk_Employee_Person` FOREIGN KEY (`Person_idPerson`) REFERENCES `person` (`idPerson`) ON DELETE CASCADE ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employee`
--

LOCK TABLES `employee` WRITE;
/*!40000 ALTER TABLE `employee` DISABLE KEYS */;
INSERT INTO `employee` VALUES (6,534043),(9,615166),(11,594409),(21,503402),(41,425965),(43,445047),(46,325339),(49,665042),(50,348348),(59,371202),(61,557940),(63,630144),(70,398492),(71,350829),(85,337174),(87,523087),(95,450977),(97,543922),(99,383875),(100,419761);
/*!40000 ALTER TABLE `employee` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `person`
--

DROP TABLE IF EXISTS `person`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `person` (
  `idPerson` int unsigned NOT NULL AUTO_INCREMENT,
  `FirstName` varchar(45) NOT NULL,
  `LastName` varchar(45) DEFAULT NULL,
  `PhoneNumber` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`idPerson`),
  UNIQUE KEY `idPerson_UNIQUE` (`idPerson`)
) ENGINE=InnoDB AUTO_INCREMENT=3001 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `person`
--

LOCK TABLES `person` WRITE;
/*!40000 ALTER TABLE `person` DISABLE KEYS */;
INSERT INTO `person` VALUES (1,'Merrily','Height','3093761576'),(2,'Jeanette','Szwarc','2127799439'),(3,'Culver','Ivanishin','4664811143'),(4,'Gloriana','Janeway','7802987159'),(5,'Connor','Dutt','2282654294'),(6,'Lucian','Lodin','7379660151'),(7,'Rafael','D\'Aeth','9526348799'),(8,'Lee','Perassi','4533045941'),(9,'Shelby','Bodega','2152906324'),(10,'Jada','Liverseege','6397401566'),(11,'Alli','Threadgall','9954932963'),(12,'Genna','Campkin','5066149972'),(13,'Alleen','Rennix','1913001792'),(14,'Murielle','Assante','6907086719'),(15,'Olin','Hens','6637912639'),(16,'Elmer','Neilly','1155242251'),(17,'Sharon','Stubbert','5024705726'),(18,'Ray','Sherar','1407866121'),(19,'Twyla','Cowthard','7579108067'),(20,'Debora','Beine','9401651727'),(21,'Bernarr','Rosier','5853781414'),(22,'Quinton','Barnson','6154725136'),(23,'Coraline','Lamborn','9043560024'),(24,'Norrie','Scurrell','3413287075'),(25,'Alfredo','Thoresbie','2921008674'),(26,'Emmalynn','Iacovuzzi','6939073380'),(27,'Kimberly','De Gregoli','7621482622'),(28,'Bram','Hoyland','7681016816'),(29,'Trace','Beaston','2062001021'),(30,'Bevin','Do','6437628457'),(31,'Katerine','Crownshaw','5425814042'),(32,'Jerrie','Ahrend','1122670074'),(33,'Dennie','Illwell','7737469489'),(34,'Averell','Aronowicz','3426030752'),(35,'Marsiella','Meeks','1774689419'),(36,'Ado','Desantis','3922989053'),(37,'Midge','Legging','7892562182'),(38,'Nariko','Domino','3394028507'),(39,'Kaylil','Smythe','8378457032'),(40,'Leola','Feeney','7228066381'),(41,'Mitchel','Synder','6319313222'),(42,'Quintilla','Taffs','5356913839'),(43,'Hall','Streather','8532731014'),(44,'Lissy','Brownett','2075642509'),(45,'Maisie','Lythgoe','8398352163'),(46,'Wallace','Battlestone','3596313832'),(47,'Jefferey','Algar','6446300722'),(48,'Evyn','Burtt','1737663676'),(49,'Morris','Ateggart','6069545030'),(50,'Jeffry','Clotworthy','9896505098'),(51,'Wade','Knapp','8834019426'),(52,'Rica','Hudel','9975331176'),(53,'Georgine','Boss','9884019391'),(54,'Tamqrah','Hayland','5584431982'),(55,'Sada','Airds','1662807540'),(56,'Ryan','Ruter','6703817472'),(57,'Noni','Chander','1185410936'),(58,'Mayne','Brevitt','5023849573'),(59,'Mara','Hatchette','5204920293'),(60,'Margaretha','Nickerson','3102242222'),(61,'Timoteo','Lorryman','5177476771'),(62,'Steffane','Narducci','9991294650'),(63,'Dallon','Dmitrienko','1467009450'),(64,'Codie','Reoch','5644554872'),(65,'Donalt','Glasspool','8578976411'),(66,'Phyllida','Macourek','7494249277'),(67,'Yvonne','Antonnikov','9689318725'),(68,'Brandea','Ben','2563149342'),(69,'Bartholomeus','Dirand','7625777493'),(70,'Layton','Gretton','2165701924'),(71,'Yuma','Lindenbluth','6736088480'),(72,'Sapphira','O\'Hannigan','1844613950'),(73,'Klemens','Momery','9932701510'),(74,'Caresse','Dancer','5413955903'),(75,'Marcile','Tesmond','1185738552'),(76,'Burton','Da Costa','1402586451'),(77,'Guinna','Goffe','6456237948'),(78,'Missie','Buggy','6767451352'),(79,'Jannel','Chisnall','3272423884'),(80,'Gloriana','Tyndall','9956223434'),(81,'Jeanelle','Heck','8121379524'),(82,'Sheila-kathryn','Dugall','9639463738'),(83,'Riannon','Shreve','5628330775'),(84,'Kliment','Uebel','1233700046'),(85,'Francisca','Werrett','7047048598'),(86,'Nomi','Henniger','4297510632'),(87,'Archibaldo','Greenhall','6737032279'),(88,'Jess','Brucker','6409024500'),(89,'Lonny','Gibling','2031421744'),(90,'Ami','Goodere','2769910240'),(91,'Wileen','Itzkowicz','3111596546'),(92,'James','Clack','2816212615'),(93,'Chaddy','Fearnside','4505138612'),(94,'Giffer','Pollett','6347741209'),(95,'Ham','Bignal','2214417148'),(96,'Bar','Wyllcock','8806262244'),(97,'Phaedra','Biagi','2673363354'),(98,'Kristoffer','McDonough','9874162141'),(99,'Elana','Cavet','6366695070'),(100,'Giana','Beeke','5422291316');
/*!40000 ALTER TABLE `person` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `publisher`
--

DROP TABLE IF EXISTS `publisher`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `publisher` (
  `idPublisher` int unsigned NOT NULL AUTO_INCREMENT,
  `Name` varchar(45) NOT NULL,
  PRIMARY KEY (`idPublisher`),
  UNIQUE KEY `idPublisher_UNIQUE` (`idPublisher`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `publisher`
--

LOCK TABLES `publisher` WRITE;
/*!40000 ALTER TABLE `publisher` DISABLE KEYS */;
INSERT INTO `publisher` VALUES (1,'Brightdog'),(2,'Topdrive'),(3,'Dabtype'),(4,'Youspan'),(5,'Zoomdog'),(6,'Ozu'),(7,'Dablist'),(8,'Brainsphere'),(9,'Zoovu'),(10,'Rhycero'),(11,'BlogXS'),(12,'Jaxworks'),(13,'BlogXS'),(14,'Voolia'),(15,'Youspan'),(16,'Divanoodle'),(17,'Skippad'),(18,'Kazu'),(19,'Gigaclub'),(20,'Bubblebox');
/*!40000 ALTER TABLE `publisher` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `publisher_has_book`
--

DROP TABLE IF EXISTS `publisher_has_book`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `publisher_has_book` (
  `Publisher_idPublisher` int unsigned NOT NULL,
  `Book_idBook` int unsigned NOT NULL,
  PRIMARY KEY (`Publisher_idPublisher`,`Book_idBook`),
  KEY `fk_Publisher_has_Book_Book1_idx` (`Book_idBook`),
  KEY `fk_Publisher_has_Book_Publisher1_idx` (`Publisher_idPublisher`),
  CONSTRAINT `fk_Publisher_has_Book_Book1` FOREIGN KEY (`Book_idBook`) REFERENCES `book` (`idBook`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_Publisher_has_Book_Publisher1` FOREIGN KEY (`Publisher_idPublisher`) REFERENCES `publisher` (`idPublisher`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `publisher_has_book`
--

LOCK TABLES `publisher_has_book` WRITE;
/*!40000 ALTER TABLE `publisher_has_book` DISABLE KEYS */;
INSERT INTO `publisher_has_book` VALUES (2,1),(10,2),(7,3),(11,4),(1,5),(18,6),(8,7),(9,8),(14,9),(17,10),(5,11),(4,12),(13,13),(15,14),(19,15),(6,16),(12,17),(16,18),(20,19),(3,20),(3,21),(20,22),(5,23),(11,24),(14,25),(9,26),(7,27),(19,28),(1,29),(6,30),(13,31),(17,32),(12,33),(15,34),(18,35),(8,36),(2,37),(16,38),(10,39),(4,40),(19,41),(4,42),(3,43),(12,44),(5,45),(13,46),(8,47),(17,48),(10,49),(11,50),(7,51),(2,52),(20,53),(15,54),(1,55),(6,56),(18,57),(9,58),(16,59),(14,60),(1,61),(13,62),(5,63),(10,64),(4,65),(15,66),(11,67),(6,68),(3,69),(17,70),(19,71),(14,72),(16,73),(7,74),(9,75),(8,76),(2,77),(12,78),(18,79),(20,80),(8,81),(9,82),(3,83),(2,84),(7,85),(13,86),(5,87),(17,88),(14,89),(10,90),(16,91),(12,92),(1,93),(19,94),(6,95),(11,96),(4,97),(20,98),(18,99),(15,100),(17,101),(15,102),(13,103),(4,104),(14,105),(19,106),(11,107),(10,108),(1,109),(7,110),(6,111),(9,112),(20,113),(18,114),(5,115),(16,116),(3,117),(12,118),(2,119),(8,120),(20,121),(9,122),(7,123),(10,124),(2,125),(5,126),(12,127),(14,128),(1,129),(15,130),(3,131),(6,132),(18,133),(16,134),(17,135),(4,136),(19,137),(8,138),(13,139),(11,140),(13,141),(19,142),(10,143),(9,144),(11,145),(1,146),(12,147),(16,148),(7,149),(18,150);
/*!40000 ALTER TABLE `publisher_has_book` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2024-12-11 22:18:54
