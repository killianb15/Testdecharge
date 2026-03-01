CREATE DATABASE IF NOT EXISTS bfd_db;
USE bfd_db;

CREATE TABLE users (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    first_name  VARCHAR(100) NOT NULL,
    last_name   VARCHAR(100) NOT NULL,
    email       VARCHAR(255) NOT NULL UNIQUE,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

INSERT INTO users (first_name, last_name, email) VALUES
('Jean',   'Dupont',  'jean.dupont@email.com'),
('Marie',  'Martin',  'marie.martin@email.com'),
('Pierre', 'Bernard', 'pierre.bernard@email.com');
