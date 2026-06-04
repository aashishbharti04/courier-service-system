-- ---------------------------------------------------------------------------
-- Courier Service System — database schema (MySQL).
--
-- The application creates these tables automatically (see database.py), so you
-- only need this file for manual setup, inspection, or documentation.
--
-- For SQLite, replace `INT AUTO_INCREMENT PRIMARY KEY` with
-- `INTEGER PRIMARY KEY AUTOINCREMENT` and `DECIMAL(10,2)` with `REAL`.
-- ---------------------------------------------------------------------------

CREATE DATABASE IF NOT EXISTS courier_service_system;
USE courier_service_system;

-- User accounts. Passwords are stored as salted PBKDF2 hashes, never plaintext.
CREATE TABLE IF NOT EXISTS users (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    username      VARCHAR(32)  NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL
);

-- Courier shipments (sender + receiver). Replaces the original `couriers` table.
CREATE TABLE IF NOT EXISTS orders (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    customer_name    VARCHAR(120) NOT NULL,
    customer_mobile  VARCHAR(20)  NOT NULL,
    customer_address VARCHAR(255) NOT NULL,
    receiver_name    VARCHAR(120) NOT NULL,
    receiver_mobile  VARCHAR(20)  NOT NULL,
    receiver_address VARCHAR(255) NOT NULL
);

-- Weight/cost tiers. Replaces the original `couriers2` table.
CREATE TABLE IF NOT EXISTS billing_rates (
    weight_kg INT           NOT NULL UNIQUE,
    cost      DECIMAL(10,2) NOT NULL
);

-- Delivery agents per city. Replaces the original `couriers3` table.
CREATE TABLE IF NOT EXISTS agents (
    id     INT AUTO_INCREMENT PRIMARY KEY,
    city   VARCHAR(80)  NOT NULL,
    name   VARCHAR(120) NOT NULL,
    mobile VARCHAR(20)  NOT NULL
);
