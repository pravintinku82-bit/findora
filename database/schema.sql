-- ============================================================
-- Findora Database Schema
-- Smart Local Business Discovery Platform
-- ============================================================

CREATE DATABASE IF NOT EXISTS findora_db;
USE findora_db;

-- ------------------------------------------------------------
-- Table: users  (Guests who register become "user" role)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(120) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    role ENUM('user', 'owner', 'admin') NOT NULL DEFAULT 'user',
    profile_image VARCHAR(255) DEFAULT NULL,
    is_active TINYINT(1) DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ------------------------------------------------------------
-- Table: business_owners (extra profile info for owner role)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS business_owners (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    company_name VARCHAR(150),
    verified TINYINT(1) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- Table: categories
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(80) NOT NULL UNIQUE,
    icon VARCHAR(60) DEFAULT 'fa-store',
    description VARCHAR(255)
);

-- ------------------------------------------------------------
-- Table: businesses
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS businesses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    owner_id INT NOT NULL,
    category_id INT NOT NULL,
    name VARCHAR(150) NOT NULL,
    description TEXT,
    address VARCHAR(255),
    city VARCHAR(100),
    latitude DECIMAL(10, 7),
    longitude DECIMAL(10, 7),
    phone VARCHAR(20),
    email VARCHAR(150),
    website VARCHAR(200),
    opening_hours VARCHAR(150),
    cover_image VARCHAR(255) DEFAULT NULL,
    status ENUM('pending', 'approved', 'rejected') DEFAULT 'pending',
    is_featured TINYINT(1) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (owner_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE RESTRICT
);

-- ------------------------------------------------------------
-- Table: business_images (multiple images per business)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS business_images (
    id INT AUTO_INCREMENT PRIMARY KEY,
    business_id INT NOT NULL,
    image_path VARCHAR(255) NOT NULL,
    FOREIGN KEY (business_id) REFERENCES businesses(id) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- Table: reviews
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS reviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    business_id INT NOT NULL,
    user_id INT NOT NULL,
    rating TINYINT NOT NULL CHECK (rating BETWEEN 1 AND 5),
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (business_id) REFERENCES businesses(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- Table: favorites
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS favorites (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    business_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE KEY unique_favorite (user_id, business_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (business_id) REFERENCES businesses(id) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- Table: admins (maps to users with role='admin', optional extra data)
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS admins (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    access_level ENUM('super', 'moderator') DEFAULT 'moderator',
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ------------------------------------------------------------
-- Seed default categories
-- ------------------------------------------------------------
INSERT IGNORE INTO categories (name, icon, description) VALUES
('Restaurants', 'fa-utensils', 'Places to eat and drink'),
('Salons & Spas', 'fa-scissors', 'Beauty and wellness services'),
('Repair Services', 'fa-wrench', 'Home and appliance repair'),
('Grocery', 'fa-basket-shopping', 'Grocery and supermarts'),
('Education', 'fa-graduation-cap', 'Tuitions, coaching, and schools'),
('Healthcare', 'fa-briefcase-medical', 'Clinics, pharmacies, hospitals'),
('Fitness', 'fa-dumbbell', 'Gyms and fitness centers'),
('Electronics', 'fa-plug', 'Electronics and gadget stores');

-- NOTE:
-- The default admin account is NOT seeded here because password
-- hashes must be generated by Werkzeug at runtime.
-- Run `python create_admin.py` after setting up the database
-- to create the first admin account interactively.
