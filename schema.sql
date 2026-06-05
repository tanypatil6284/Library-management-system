-- ============================================
-- Library Management System - Database Schema
-- ============================================

CREATE DATABASE IF NOT EXISTS library_db;
USE library_db;

-- Books table to store book inventory
CREATE TABLE IF NOT EXISTS books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    author VARCHAR(255) NOT NULL,
    genre VARCHAR(10000),
    quantity INT DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Members table to store library member records
CREATE TABLE IF NOT EXISTS members (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    phone VARCHAR(20),
    joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Sample data for books
INSERT INTO books (title, author, genre, quantity) VALUES
('The Alchemist', 'Paulo Coelho', 'Fiction', 3),
('Clean Code', 'Robert C. Martin', 'Technology', 2),
('Atomic Habits', 'James Clear', 'Self-Help', 5),
('The Hobbit', 'J. R. R. Tolkien', 'Adventure', 4),
('Pride and Prejudice', 'Jane Austen', 'Romance', 6),
('1984', 'George Orwell', 'Political Fiction', 7);

-- Sample data for members
INSERT INTO members (name, email, phone) VALUES
('Alice Johnson', 'alice@example.com', '9876543210'),
('Bob Smith', 'bob@example.com', '9123456789');
