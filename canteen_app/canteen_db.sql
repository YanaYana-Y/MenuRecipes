-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Dec 11, 2026 at 02:53 PM
-- Server version: 8.4.3
-- PHP Version: 8.3.33

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `canteen_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `categories`
--

CREATE TABLE `categories` (
  `id` int NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `categories`
--

INSERT INTO `categories` (`id`, `name`) VALUES
(2, 'Горячее'),
(4, 'Десерты'),
(5, 'Напитки'),
(3, 'Салаты'),
(1, 'Супы');

-- --------------------------------------------------------

--
-- Table structure for table `ingredients`
--

CREATE TABLE `ingredients` (
  `id` int NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_unicode_ci NOT NULL,
  `calories_per_100g` decimal(6,1) NOT NULL DEFAULT '0.0'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `ingredients`
--

INSERT INTO `ingredients` (`id`, `name`, `calories_per_100g`) VALUES
(1, 'Картофель', 77.0),
(2, 'Морковь', 41.0),
(3, 'Курица', 165.0),
(4, 'Лук', 40.0),
(5, 'Сметана', 206.0),
(6, 'Яблоко', 52.0),
(7, 'Мука', 364.0),
(8, 'Свекла', 43.0),
(9, 'Капуста', 25.0),
(10, 'Сыр', 364.0),
(11, 'Помидор', 20.0),
(12, 'Огурец', 15.0),
(13, 'Рис', 344.0),
(14, 'Гречка', 343.0),
(15, 'Молоко', 52.0),
(16, 'Сахар', 399.0),
(17, 'Яйцо', 155.0),
(18, 'Масло сливочное', 717.0),
(19, 'Говядина', 250.0),
(20, 'Чеснок', 149.0),
(21, 'Лимон', 29.0),
(22, 'Банан', 89.0),
(23, 'Овсянка', 366.0),
(24, 'Мёд', 304.0),
(25, 'Какао', 289.0),
(26, 'Творог', 121.0),
(27, 'Малина', 46.0),
(28, 'Свинина', 259.0),
(29, 'Перец болгарский', 27.0),
(30, 'Зелень', 36.0);

-- --------------------------------------------------------

--
-- Table structure for table `recipes`
--

CREATE TABLE `recipes` (
  `id` int NOT NULL,
  `name` varchar(150) COLLATE utf8mb4_unicode_ci NOT NULL,
  `category_id` int DEFAULT NULL,
  `description` text COLLATE utf8mb4_unicode_ci
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `recipes`
--

INSERT INTO `recipes` (`id`, `name`, `category_id`, `description`) VALUES
(1, 'Куриный суп', 1, 'Лёгкий суп с курицей и овощами'),
(2, 'Борщ', 1, 'Классический борщ со свеклой и капустой'),
(3, 'Салат из яблок', 3, 'Свежий салат с яблоком и сметаной'),
(4, 'Салат овощной', 3, 'Помидоры, огурцы, зелень'),
(5, 'Курица с картофелем', 2, 'Горячее блюдо с гарниром'),
(6, 'Гречка с говядиной', 2, 'Гречневая каша с тушёной говядиной'),
(7, 'Плов', 2, 'Рис с мясом и морковью'),
(8, 'Сырный суп', 1, 'Суп с плавленым сыром и картофелем'),
(9, 'Овсяная каша с бананом', 4, 'Завтрак: овсянка, банан, мёд'),
(10, 'Творожная запеканка', 4, 'Запеканка из творога с малиной'),
(11, 'Шоколадный кекс', 4, 'Простой кекс с какао'),
(12, 'Компот из яблок', 5, 'Домашний компот с яблоком и лимоном'),
(13, 'Молочный коктейль', 5, 'Молоко, банан, мёд');

-- --------------------------------------------------------

--
-- Table structure for table `recipe_ingredients`
--

CREATE TABLE `recipe_ingredients` (
  `recipe_id` int NOT NULL,
  `ingredient_id` int NOT NULL,
  `grams` decimal(7,1) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `recipe_ingredients`
--

INSERT INTO `recipe_ingredients` (`recipe_id`, `ingredient_id`, `grams`) VALUES
(1, 1, 150.0),
(1, 2, 50.0),
(1, 3, 200.0),
(1, 4, 30.0),
(1, 30, 10.0),
(2, 1, 100.0),
(2, 2, 50.0),
(2, 4, 30.0),
(2, 5, 20.0),
(2, 8, 150.0),
(2, 9, 100.0),
(3, 5, 30.0),
(3, 6, 200.0),
(3, 16, 5.0),
(4, 11, 150.0),
(4, 12, 100.0),
(4, 20, 5.0),
(4, 30, 20.0),
(5, 1, 200.0),
(5, 2, 50.0),
(5, 3, 250.0),
(5, 18, 10.0),
(6, 4, 30.0),
(6, 14, 150.0),
(6, 18, 10.0),
(6, 19, 200.0),
(7, 2, 80.0),
(7, 4, 30.0),
(7, 13, 150.0),
(7, 18, 15.0),
(7, 28, 200.0),
(8, 1, 150.0),
(8, 2, 50.0),
(8, 4, 30.0),
(8, 5, 20.0),
(8, 10, 80.0),
(9, 15, 200.0),
(9, 22, 100.0),
(9, 23, 60.0),
(9, 24, 20.0),
(10, 16, 30.0),
(10, 17, 50.0),
(10, 26, 200.0),
(10, 27, 50.0),
(11, 7, 150.0),
(11, 16, 100.0),
(11, 17, 50.0),
(11, 18, 50.0),
(11, 25, 30.0),
(12, 6, 200.0),
(12, 16, 30.0),
(12, 21, 30.0),
(13, 15, 200.0),
(13, 22, 100.0),
(13, 24, 20.0);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `categories`
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `ingredients`
--
ALTER TABLE `ingredients`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `recipes`
--
ALTER TABLE `recipes`
  ADD PRIMARY KEY (`id`),
  ADD KEY `category_id` (`category_id`);

--
-- Indexes for table `recipe_ingredients`
--
ALTER TABLE `recipe_ingredients`
  ADD PRIMARY KEY (`recipe_id`,`ingredient_id`),
  ADD KEY `ingredient_id` (`ingredient_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `categories`
--
ALTER TABLE `categories`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `ingredients`
--
ALTER TABLE `ingredients`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT for table `recipes`
--
ALTER TABLE `recipes`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `recipes`
--
ALTER TABLE `recipes`
  ADD CONSTRAINT `recipes_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `categories` (`id`);

--
-- Constraints for table `recipe_ingredients`
--
ALTER TABLE `recipe_ingredients`
  ADD CONSTRAINT `recipe_ingredients_ibfk_1` FOREIGN KEY (`recipe_id`) REFERENCES `recipes` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `recipe_ingredients_ibfk_2` FOREIGN KEY (`ingredient_id`) REFERENCES `ingredients` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
