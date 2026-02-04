-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 29, 2026 at 02:57 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `rapot_fauzan`
--

-- --------------------------------------------------------

--
-- Table structure for table `absensi_fauzan`
--

CREATE TABLE `absensi_fauzan` (
  `id_absen` varchar(100) NOT NULL,
  `nis` int(11) NOT NULL,
  `sakit` int(11) NOT NULL,
  `izin` int(11) NOT NULL,
  `alfa` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `absensi_fauzan`
--

INSERT INTO `absensi_fauzan` (`id_absen`, `nis`, `sakit`, `izin`, `alfa`) VALUES
('A001', 10243293, 2, 0, 0);

-- --------------------------------------------------------

--
-- Table structure for table `guru_fauzan`
--

CREATE TABLE `guru_fauzan` (
  `id_guru` varchar(100) NOT NULL,
  `nama_guru` varchar(50) NOT NULL,
  `id_mapel` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `guru_fauzan`
--

INSERT INTO `guru_fauzan` (`id_guru`, `nama_guru`, `id_mapel`) VALUES
('G001', 'Joko', 'M001');

-- --------------------------------------------------------

--
-- Table structure for table `kelas_fauzan`
--

CREATE TABLE `kelas_fauzan` (
  `id_kelas` varchar(100) NOT NULL,
  `nama_kelas` varchar(50) NOT NULL,
  `id_guru` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `kelas_fauzan`
--

INSERT INTO `kelas_fauzan` (`id_kelas`, `nama_kelas`, `id_guru`) VALUES
('K001', 'XI RPL B', 'G001');

-- --------------------------------------------------------

--
-- Table structure for table `mapel_fauzan`
--

CREATE TABLE `mapel_fauzan` (
  `id_mapel` varchar(100) NOT NULL,
  `nama_mapel` varchar(50) NOT NULL,
  `kkm` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `mapel_fauzan`
--

INSERT INTO `mapel_fauzan` (`id_mapel`, `nama_mapel`, `kkm`) VALUES
('M001', 'B.Jepang', 75),
('M002', 'B.Indonesia', 75),
('M003', 'B.Inggris', 80),
('M004', 'B.Sunda', 75),
('M005', 'B.Mandarin', 80);

-- --------------------------------------------------------

--
-- Table structure for table `nilai_fauzan`
--

CREATE TABLE `nilai_fauzan` (
  `id_nilai` varchar(10) NOT NULL,
  `nis` int(11) NOT NULL,
  `id_mapel` varchar(100) NOT NULL,
  `nilai_tugas` int(11) NOT NULL,
  `nilai_uts` int(11) NOT NULL,
  `nilai_uas` int(11) NOT NULL,
  `nilai_akhir` int(11) NOT NULL,
  `deskripsi` varchar(50) NOT NULL,
  `semester` varchar(50) NOT NULL,
  `tahun_ajaran` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `nilai_fauzan`
--

INSERT INTO `nilai_fauzan` (`id_nilai`, `nis`, `id_mapel`, `nilai_tugas`, `nilai_uts`, `nilai_uas`, `nilai_akhir`, `deskripsi`, `semester`, `tahun_ajaran`) VALUES
('N001', 10243293, 'M001', 80, 90, 90, 86, 'Bagus', '1', 2025),
('N002', 10243293, 'M003', 80, 90, 45, 71, 'Tingkatkan Lagi', '2', 2026),
('N003', 10249843, 'M002', 90, 90, 95, 91, 'Sangat Bagus', '1', 2024),
('N004', 10249843, 'M005', 90, 89, 40, 73, 'Tingkatkan Lagi', '2', 2024),
('N005', 10243325, 'M001', 10, 10, 10, 10, 'Buruk Sekali Tingkatkan Lagi', '1', 2024);

-- --------------------------------------------------------

--
-- Table structure for table `siswa_fauzan`
--

CREATE TABLE `siswa_fauzan` (
  `nis` int(11) NOT NULL,
  `nama` varchar(50) NOT NULL,
  `tempat_lahir` varchar(100) NOT NULL,
  `tgl_lahir` date NOT NULL,
  `alamat` varchar(100) NOT NULL,
  `id_kelas` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `siswa_fauzan`
--

INSERT INTO `siswa_fauzan` (`nis`, `nama`, `tempat_lahir`, `tgl_lahir`, `alamat`, `id_kelas`) VALUES
(10243293, 'Fauzan Aby Pratama', 'Bekasi', '2009-05-07', 'Jl.Pojok Selatan No 8/56', 'K001'),
(10243309, 'Cristiano Ronaldo', 'Funchal', '1985-02-05', 'Rua Dr. Fernão de Ornelas No. 7', 'K001'),
(10243310, 'Lionel Messi', 'Rosario', '1987-06-24', 'Calle Lavalle No. 10, Santa Fe', 'K001'),
(10243325, 'Kratos', 'Sparta', '2005-03-22', 'God of War Temple, Mount Olympus', 'K001'),
(10249843, 'Kumar', 'Manila', '2005-09-21', 'Land of Dawn St. No. 7', 'K001');

-- --------------------------------------------------------

--
-- Table structure for table `user_fauzan`
--

CREATE TABLE `user_fauzan` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(100) NOT NULL,
  `role` enum('admin','guru','wali kelas') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `user_fauzan`
--

INSERT INTO `user_fauzan` (`id`, `username`, `password`, `role`) VALUES
(12345610, 'Udin', 'Udin123', 'wali kelas'),
(12345678, 'Jann', 'Jann123', 'admin'),
(12345679, 'Billie', 'Billie123', 'guru');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `absensi_fauzan`
--
ALTER TABLE `absensi_fauzan`
  ADD PRIMARY KEY (`id_absen`),
  ADD KEY `nis` (`nis`);

--
-- Indexes for table `guru_fauzan`
--
ALTER TABLE `guru_fauzan`
  ADD PRIMARY KEY (`id_guru`),
  ADD KEY `id_mapel` (`id_mapel`);

--
-- Indexes for table `kelas_fauzan`
--
ALTER TABLE `kelas_fauzan`
  ADD PRIMARY KEY (`id_kelas`),
  ADD KEY `id_guru` (`id_guru`);

--
-- Indexes for table `mapel_fauzan`
--
ALTER TABLE `mapel_fauzan`
  ADD PRIMARY KEY (`id_mapel`);

--
-- Indexes for table `nilai_fauzan`
--
ALTER TABLE `nilai_fauzan`
  ADD PRIMARY KEY (`id_nilai`),
  ADD KEY `nis` (`nis`,`id_mapel`),
  ADD KEY `nilai_fauzan_ibfk_1` (`id_mapel`);

--
-- Indexes for table `siswa_fauzan`
--
ALTER TABLE `siswa_fauzan`
  ADD PRIMARY KEY (`nis`),
  ADD KEY `id_kelas` (`id_kelas`);

--
-- Indexes for table `user_fauzan`
--
ALTER TABLE `user_fauzan`
  ADD PRIMARY KEY (`id`);

--
-- Constraints for dumped tables
--

--
-- Constraints for table `absensi_fauzan`
--
ALTER TABLE `absensi_fauzan`
  ADD CONSTRAINT `absensi_fauzan_ibfk_1` FOREIGN KEY (`nis`) REFERENCES `siswa_fauzan` (`nis`);

--
-- Constraints for table `guru_fauzan`
--
ALTER TABLE `guru_fauzan`
  ADD CONSTRAINT `guru_fauzan_ibfk_1` FOREIGN KEY (`id_mapel`) REFERENCES `mapel_fauzan` (`id_mapel`);

--
-- Constraints for table `kelas_fauzan`
--
ALTER TABLE `kelas_fauzan`
  ADD CONSTRAINT `kelas_fauzan_ibfk_1` FOREIGN KEY (`id_guru`) REFERENCES `guru_fauzan` (`id_guru`);

--
-- Constraints for table `nilai_fauzan`
--
ALTER TABLE `nilai_fauzan`
  ADD CONSTRAINT `nilai_fauzan_ibfk_1` FOREIGN KEY (`id_mapel`) REFERENCES `mapel_fauzan` (`id_mapel`),
  ADD CONSTRAINT `nilai_fauzan_ibfk_2` FOREIGN KEY (`nis`) REFERENCES `siswa_fauzan` (`nis`);

--
-- Constraints for table `siswa_fauzan`
--
ALTER TABLE `siswa_fauzan`
  ADD CONSTRAINT `siswa_fauzan_ibfk_1` FOREIGN KEY (`id_kelas`) REFERENCES `kelas_fauzan` (`id_kelas`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
