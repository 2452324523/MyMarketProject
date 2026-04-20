-- phpMyAdmin SQL Dump
-- version 4.1.14
-- http://www.phpmyadmin.net
--
-- Host: 127.0.0.1
-- Generation Time: Mar 12, 2026 at 06:54 PM
-- Server version: 5.6.17
-- PHP Version: 5.5.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `gestion_annonces_de_ventes`
--

-- --------------------------------------------------------

--
-- Table structure for table `annonce`
--

CREATE TABLE IF NOT EXISTS `annonce` (
  `id_ann` int(11) NOT NULL AUTO_INCREMENT,
  `titre` varchar(50) NOT NULL,
  `desc_ann` varchar(50) DEFAULT NULL,
  `prix` int(11) NOT NULL,
  `date_pub` date NOT NULL,
  `id_prod` int(11) NOT NULL,
  `id_user` int(11) NOT NULL,
  PRIMARY KEY (`id_ann`),
  KEY `id_prod` (`id_prod`),
  KEY `id_user` (`id_user`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=154 ;

--
-- Dumping data for table `annonce`
--

INSERT INTO `annonce` (`id_ann`, `titre`, `desc_ann`, `prix`, `date_pub`, `id_prod`, `id_user`) VALUES
(1, 'Vente iPhone 14 - occasion', 'Téléphone en parfait état, batterie 95%', 280000, '2025-01-05', 1, 1),
(2, 'Samsung Galaxy S23 à vendre', 'Peu utilisé, tous accessoires inclus', 240000, '2025-01-10', 2, 2),
(3, 'MacBook Pro M2 - offre limitée', 'Idéal pour développeurs et graphistes', 950000, '2025-01-15', 3, 3),
(4, 'Dell XPS 15 presque neuf', 'Acheté il y a 6 mois, facture disponible', 750000, '2025-01-20', 4, 4),
(5, 'TV LG OLED 55" - prix négociable', 'Écran parfait, télécommande incluse', 450000, '2025-01-25', 5, 5),
(6, 'Réfrigérateur Samsung - bon état', 'Fonctionne parfaitement, déménagement', 180000, '2025-02-01', 6, 6),
(7, 'Lave-linge Bosch 8 kg', 'Livraison possible dans Nouakchott', 160000, '2025-02-05', 7, 7),
(8, 'Canapé Ikea gris - occasion', 'Très confortable, légères traces d''usure', 55000, '2025-02-10', 8, 8),
(9, 'Table basse chêne Ikea', 'Comme neuve, jamais utilisée', 25000, '2025-02-12', 9, 9),
(10, 'Vélo de route Trek 28"', 'État irréprochable, révision récente', 85000, '2025-02-15', 10, 10),
(11, 'Tapis de yoga Decathlon neuf', 'Jamais sorti de son emballage', 3500, '2025-02-18', 11, 11),
(12, 'Imprimante HP LaserJet Pro', 'Cartouches incluses, peu de pages imprimées', 95000, '2025-02-20', 12, 12),
(13, 'Canon EOS 250D + objectif kit', 'Boîtier + 18-55 mm, housse incluse', 185000, '2025-02-22', 13, 13),
(14, 'Drone DJI Mini 3 - état neuf', '3 batteries, sac de transport inclus', 250000, '2025-02-25', 14, 14),
(15, 'PS5 Standard + 2 manettes', 'Console + FIFA 25 + câbles', 450000, '2025-03-01', 15, 15),
(16, 'Manette Xbox Series X', 'Neuve, emballage d''origine', 18000, '2025-03-03', 16, 16),
(17, 'Guitare Yamaha F310', 'Idéale pour débutants, étui inclus', 35000, '2025-03-05', 17, 17),
(18, 'Clavier MIDI Arturia KeyLab 49', 'Parfait pour studio home recording', 95000, '2025-03-07', 18, 18),
(19, 'Garmin Fenix 7 - comme neuf', 'Bracelet supplémentaire, chargeur original', 280000, '2025-03-09', 19, 19),
(20, 'Sony WF-1000XM5 - peu utilisés', 'Son exceptionnel, boîte originale', 95000, '2025-03-11', 20, 20),
(21, 'Toyota Corolla hybride 2019', 'Révision à jour, excellent état général', 2200000, '2025-03-13', 21, 21),
(22, 'Renault Clio V 2021 GPS', '1er propriétaire, carnet d''entretien', 1650000, '2025-03-15', 22, 22),
(23, 'F3 à louer - Tevragh-Zeïna', 'Appartement lumineux, parking disponible', 180000, '2025-03-17', 23, 23),
(24, 'Terrain constructible Nouakchott', 'Titre foncier en ordre, quartier calme', 900000, '2025-03-18', 24, 24),
(25, 'Livre Clean Code - état neuf', 'Version française, jamais lu', 8500, '2025-03-19', 25, 25),
(149, 'Encyclopédie Larousse 20 vol.', 'Collection complète, bon état général', 45000, '2025-03-20', 26, 26),
(150, 'Chaise ergonomique Herman Miller', 'Réglage parfait, idéal télétravail', 380000, '2025-03-21', 27, 27),
(151, 'Bureau IKEA angle blanc', 'Monté une seule fois, impeccable', 65000, '2025-03-22', 28, 28),
(152, 'Cookeo Moulinex 6L', 'Avec livre de recettes original', 45000, '2025-03-23', 29, 29),
(153, 'Set couteaux Wüsthof 7 pièces', 'Acier inox, bloc en bois, parfait état', 95000, '2025-03-24', 30, 30);

-- --------------------------------------------------------

--
-- Table structure for table `categorie`
--

CREATE TABLE IF NOT EXISTS `categorie` (
  `id_catg` int(11) NOT NULL AUTO_INCREMENT,
  `nom_catg` varchar(50) NOT NULL,
  PRIMARY KEY (`id_catg`),
  UNIQUE KEY `nom_catg` (`nom_catg`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=32 ;

--
-- Dumping data for table `categorie`
--

INSERT INTO `categorie` (`id_catg`, `nom_catg`) VALUES
(2, 'Alimentation'),
(3, 'Animaux'),
(4, 'Art & Décoration'),
(5, 'Automobile'),
(6, 'Autre'),
(7, 'Beauté & Santé'),
(8, 'Bijoux & Montres'),
(9, 'Bricolage'),
(10, 'Chaussures'),
(11, 'Cuisine'),
(1, 'electrique '),
(12, 'Électroménager'),
(13, 'Électronique'),
(14, 'Enfants & Jouets'),
(15, 'Équipement médical'),
(16, 'Immobilier'),
(17, 'Informatique'),
(18, 'Instruments de musique'),
(19, 'Jardinage'),
(20, 'Jeux Vidéo'),
(21, 'Livres & BD'),
(22, 'Matériel de bureau'),
(23, 'Meubles'),
(24, 'Musique'),
(25, 'Photo & Vidéo'),
(26, 'Pièces détachées'),
(27, 'Services'),
(28, 'Sports & Loisirs'),
(31, 'Téléphonie'),
(29, 'Vêtements'),
(30, 'Voyages');

-- --------------------------------------------------------

--
-- Table structure for table `image`
--

CREATE TABLE IF NOT EXISTS `image` (
  `id_img` int(11) NOT NULL AUTO_INCREMENT,
  `url_img` varchar(50) NOT NULL,
  `id_ann` int(11) NOT NULL,
  PRIMARY KEY (`id_img`),
  KEY `id_ann` (`id_ann`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=88 ;

--
-- Dumping data for table `image`
--

INSERT INTO `image` (`id_img`, `url_img`, `id_ann`) VALUES
(63, 'https://images.unsplash.com/photo-1695048133142-1a', 1),
(64, 'https://images.unsplash.com/photo-1610945415295-d9', 2),
(65, 'https://images.unsplash.com/photo-1517336714731-48', 3),
(66, 'https://images.unsplash.com/photo-1593642632559-0c', 4),
(67, 'https://images.unsplash.com/photo-1593305841991-05', 5),
(68, 'https://images.unsplash.com/photo-1571175443880-49', 6),
(69, 'https://images.unsplash.com/photo-1558618666-fcd25', 7),
(70, 'https://images.unsplash.com/photo-1555041469-a586c', 8),
(71, 'https://images.unsplash.com/photo-1506439773649-6e', 9),
(72, 'https://images.unsplash.com/photo-1485965120184-e2', 10),
(73, 'https://images.unsplash.com/photo-1601925228958-c1', 11),
(74, 'https://images.unsplash.com/photo-1612815154858-60', 12),
(75, 'https://images.unsplash.com/photo-1516035069371-29', 13),
(76, 'https://images.unsplash.com/photo-1473968512647-3e', 14),
(77, 'https://images.unsplash.com/photo-1606813907291-d8', 15),
(78, 'https://images.unsplash.com/photo-1593642702821-c8', 16),
(79, 'https://images.unsplash.com/photo-1510915361894-db', 17),
(80, 'https://images.unsplash.com/photo-1520523839897-bd', 18),
(81, 'https://images.unsplash.com/photo-1523475496153-3e', 19),
(82, 'https://images.unsplash.com/photo-1590658268037-6b', 20),
(83, 'https://images.unsplash.com/photo-1550355291-bbee0', 21),
(84, 'https://images.unsplash.com/photo-1541899481282-d5', 22),
(85, 'https://images.unsplash.com/photo-1560518883-ce090', 23),
(86, 'https://images.unsplash.com/photo-1500382017468-90', 24),
(87, 'https://images.unsplash.com/photo-1532012197267-da', 25);

-- --------------------------------------------------------

--
-- Table structure for table `produit`
--

CREATE TABLE IF NOT EXISTS `produit` (
  `id_prod` int(11) NOT NULL AUTO_INCREMENT,
  `nom_prod` varchar(50) NOT NULL,
  `marque` varchar(50) NOT NULL,
  `desc_prod` varchar(50) DEFAULT NULL,
  `id_catg` int(11) NOT NULL,
  PRIMARY KEY (`id_prod`),
  KEY `id_catg` (`id_catg`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=333 ;

--
-- Dumping data for table `produit`
--

INSERT INTO `produit` (`id_prod`, `nom_prod`, `marque`, `desc_prod`, `id_catg`) VALUES
(1, 'iPhone 14', 'Apple', 'Smartphone 6,1" 128 Go, excellent état', 3),
(2, 'Galaxy S23', 'Samsung', 'Smartphone Android, 256 Go, comme neuf', 3),
(3, 'MacBook Pro 14"', 'Apple', 'Laptop M2 Pro, 16 Go RAM, SSD 512 Go', 2),
(4, 'Dell XPS 15', 'Dell', 'PC portable 15,6", Intel i7, 32 Go RAM', 2),
(5, 'TV OLED 55"', 'LG', 'Téléviseur 4K HDR, smart TV WebOS', 1),
(6, 'Réfrigérateur double porte', 'Samsung', 'Capacité 450L, No Frost, classe A++', 9),
(7, 'Machine à laver 8 kg', 'Bosch', 'Lave-linge frontal, 1400 tr/min', 9),
(8, 'Canapé 3 places', 'Ikea', 'Canapé tissu gris, très bon état', 8),
(9, 'Table basse en bois', 'Ikea', 'Table rectangulaire 120×60 cm, chêne', 8),
(10, 'Vélo de route 28"', 'Trek', 'Cadre aluminium, 21 vitesses, freins V-brake', 11),
(11, 'Tapis de yoga', 'Decathlon', 'Antidérapant, 6 mm, 183×61 cm', 11),
(12, 'Imprimante laser', 'HP', 'LaserJet Pro M404dn, recto-verso auto', 6),
(13, 'Appareil photo', 'Canon', 'EOS 250D, 24 MP, kit 18-55 mm', 24),
(14, 'Drone DJI Mini 3', 'DJI', 'Drone pliable 4K, autonomie 38 min', 24),
(15, 'Console PS5', 'Sony', 'PlayStation 5 édition standard, lecteur Blu-ray', 14),
(16, 'Manette Xbox', 'Microsoft', 'Manette sans fil, compatible PC', 14),
(17, 'Guitare acoustique', 'Yamaha', 'Guitare folk F310, cordes acier', 25),
(18, 'Clavier MIDI', 'Arturia', 'KeyLab Essential 49, 49 touches', 25),
(19, 'Montre connectée', 'Garmin', 'Fenix 7, GPS, cardio, suivi sommeil', 21),
(20, 'Écouteurs sans fil', 'Sony', 'WF-1000XM5, réduction de bruit active', 1),
(21, 'Toyota Corolla 2019', 'Toyota', 'Berline 1.8 hybride, 65 000 km, CT OK', 4),
(22, 'Renault Clio V', 'Renault', 'Hatchback 1.0 TCe 100, 2021, GPS', 4),
(23, 'Appartement F3 Nouakchott', 'Particulier', '75 m², 3 pièces, quartier Tevragh-Zeïna', 5),
(24, 'Terrain 500 m²', 'Particulier', 'Terrain constructible, titre foncier', 5),
(25, 'Livre "Clean Code"', 'Robert C. Martin', 'Édition française, état neuf', 12),
(26, 'redmi', 'xiamie', 'tres bon qualite', 26),
(27, 'turbine', '', NULL, 27),
(28, 'elitebook', 'Microsoft', NULL, 28),
(29, 'chaudier', '', NULL, 29),
(30, 'fer', '', NULL, 30),
(328, 'Encyclopédie Larousse', 'Larousse', '20 volumes, édition 2010', 12),
(329, 'Chaise de bureau ergonomique', 'Herman Miller', 'Réglable en hauteur, lombaire ajustable', 26),
(330, 'Bureau d''angle', 'IKEA', 'Bureau en L, 160×120 cm, blanc', 26),
(331, 'Robot culinaire', 'Moulinex', 'Cookeo 6L, 150 recettes intégrées', 27),
(332, 'Set de couteaux pro', 'Wüsthof', '7 couteaux acier inox, bloc en bois', 27);

-- --------------------------------------------------------

--
-- Table structure for table `utilisateur`
--

CREATE TABLE IF NOT EXISTS `utilisateur` (
  `id_user` int(11) NOT NULL AUTO_INCREMENT,
  `nom_user` varchar(50) NOT NULL,
  `prenom_user` varchar(50) NOT NULL,
  `Email_user` varchar(50) NOT NULL,
  `mot_de_passe` varchar(50) NOT NULL,
  `role` varchar(50) NOT NULL,
  PRIMARY KEY (`id_user`),
  UNIQUE KEY `Email_user` (`Email_user`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=32 ;

--
-- Dumping data for table `utilisateur`
--

INSERT INTO `utilisateur` (`id_user`, `nom_user`, `prenom_user`, `Email_user`, `mot_de_passe`, `role`) VALUES
(1, 'Diallo', 'Mamadou', 'mamadou.diallo@gmail.com', 'Pass123445!', 'admin'),
(2, 'Ba', 'Fatima', 'fatima.ba@yahoo.fr', 'Secure#01', 'user'),
(3, 'Ould', 'Ahmed', 'ahmed.ould@outlook.com', 'Ahmed@2024', 'user'),
(4, 'Mint', 'Mariem', 'mariem.mint@gmail.com', 'Mari3m!', 'user'),
(5, 'Ndiaye', 'Ibrahima', 'ibrahima.ndiaye@gmail.com', 'Ibra#5678', 'user'),
(6, 'Coulibaly', 'Aissatou', 'aissatou.coul@mail.com', 'Aissa2024', 'moderateur'),
(7, 'Traore', 'Sekou', 'sekou.traore@gmail.com', 'Sek0u!', 'user'),
(8, 'Sow', 'Hawa', 'hawa.sow@yahoo.fr', 'Hawa#123', 'user'),
(9, 'Keita', 'Moussa', 'moussa.keita@gmail.com', 'M0ussa!', 'admin'),
(10, 'Balde', 'Kadiatou', 'kadiatou.balde@gmail.com', 'Kadi@321', 'user'),
(11, 'Sy', 'Oumar', 'oumar.sy@outlook.com', 'Oumar!99', 'user'),
(12, 'Camara', 'Aminata', 'aminata.camara@mail.com', 'Amin@ta1', 'user'),
(13, 'Fofana', 'Lamine', 'lamine.fofana@gmail.com', 'Lamine#7', 'user'),
(14, 'Kouyate', 'Fatoumata', 'fatoumata.kouyate@gmail.com', 'Fatou!55', 'user'),
(15, 'Dembele', 'Cheikh', 'cheikh.dembele@yahoo.fr', 'Cheikh@8', 'moderateur'),
(16, 'Wague', 'Rokhaya', 'rokhaya.wague@gmail.com', 'Rokh@ya2', 'user'),
(17, 'Niane', 'Aliou', 'aliou.niane@outlook.com', 'Aliou!23', 'user'),
(18, 'Sarr', 'Khady', 'khady.sarr@gmail.com', 'Khady#0', 'user'),
(19, 'Fall', 'Pape', 'pape.fall@mail.com', 'Pap3F@ll', 'user'),
(20, 'Diop', 'Ndéye', 'ndeye.diop@gmail.com', 'Ndeye!10', 'user'),
(21, 'Mbaye', 'Cheikhou', 'cheikhou.mbaye@gmail.com', 'Mbaye@11', 'user'),
(22, 'Gaye', 'Sokhna', 'sokhna.gaye@yahoo.fr', 'Sokh@12', 'user'),
(23, 'Tamba', 'Boubou', 'boubou.tamba@outlook.com', 'Boub@13', 'user'),
(24, 'Mendy', 'Marianne', 'marianne.mendy@gmail.com', 'Mari@14', 'user'),
(25, 'Cisse', 'Abou', 'abou.cisse@gmail.com', 'Abou!15', 'user'),
(26, 'Diatta', 'Bintou', 'bintou.diatta@mail.com', 'Bint@16', 'user'),
(27, 'Sane', 'Youssou', 'youssou.sane@gmail.com', 'Yous@17', 'user'),
(28, 'Barry', 'Mariama', 'mariama.barry@yahoo.fr', 'Mari@18', 'user'),
(29, 'Lam', 'Souleymane', 'souleymane.lam@outlook.com', 'Soul@19', 'user'),
(30, 'Diallo', 'Aissata', 'aissata.diallo2@gmail.com', 'Aiss@20', 'admin'),
(31, 'oumar', 'ba', 'oumarbaa@gmail.com', '12ffe', 'cheff');

--
-- Constraints for dumped tables
--

--
-- Constraints for table `annonce`
--
ALTER TABLE `annonce`
  ADD CONSTRAINT `annonce_ibfk_1` FOREIGN KEY (`id_prod`) REFERENCES `produit` (`id_prod`),
  ADD CONSTRAINT `annonce_ibfk_2` FOREIGN KEY (`id_user`) REFERENCES `utilisateur` (`id_user`);

--
-- Constraints for table `image`
--
ALTER TABLE `image`
  ADD CONSTRAINT `image_ibfk_1` FOREIGN KEY (`id_ann`) REFERENCES `annonce` (`id_ann`);

--
-- Constraints for table `produit`
--
ALTER TABLE `produit`
  ADD CONSTRAINT `produit_ibfk_1` FOREIGN KEY (`id_catg`) REFERENCES `categorie` (`id_catg`);

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
