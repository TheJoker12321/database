CREATE DATABASE IF NOT EXISTS soldier_courses_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE soldier_courses_db;

CREATE TABLE IF NOT EXISTS courses (
  id INT AUTO_INCREMENT PRIMARY KEY,
  institution VARCHAR(255) NOT NULL,
  city VARCHAR(255) NOT NULL,
  address VARCHAR(255),
  course VARCHAR(255) NOT NULL,
  district VARCHAR(255),
  telephone VARCHAR(50),
  email VARCHAR(255)
);
-- Type this before starting the project