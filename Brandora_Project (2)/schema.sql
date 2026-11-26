CREATE DATABASE IF NOT EXISTS brandora_db;
USE brandora_db;

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    brand VARCHAR(100) NOT NULL,
    category ENUM('Men', 'Women', 'Unisex') NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    description TEXT,
    image_url TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO products (name, brand, category, price, description, image_url) VALUES
('Classic Logo T-Shirt', 'Nike', 'Men', 2499.00, 'Everyday comfort with a clean branded look.', 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=900'),
('Essential Hoodie', 'Adidas', 'Men', 3999.00, 'A soft, relaxed-fit hoodie for everyday wear.', 'https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=900'),
('Minimal Crewneck Tee', 'Puma', 'Women', 1899.00, 'A versatile wardrobe essential.', 'https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=900'),
('Denim Jacket', 'Levi''s', 'Unisex', 5999.00, 'Timeless denim styling with a modern fit.', 'https://images.unsplash.com/photo-1543076447-215ad9ba6923?w=900');
