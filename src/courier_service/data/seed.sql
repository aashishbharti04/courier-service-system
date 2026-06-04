-- ---------------------------------------------------------------------------
-- Courier Service System — reference seed data (MySQL).
--
-- The application seeds this data automatically on first run (see seed.py).
-- This file documents the same values for manual setup. Billing prices match
-- the original project exactly.
-- ---------------------------------------------------------------------------

USE courier_service_system;

INSERT INTO billing_rates (weight_kg, cost) VALUES
    (1, 50.00),   (2, 75.00),   (3, 100.00),  (4, 125.00),  (5, 150.00),
    (10, 275.00), (20, 525.00), (30, 775.00), (40, 1025.00),(50, 1275.00),
    (100, 2520.00),(150, 3770.00),(200, 5020.00),(250, 6270.00),(300, 7520.00),
    (350, 8770.00),(400, 10020.00),(450, 11270.00),(500, 12520.00);

INSERT INTO agents (city, name, mobile) VALUES
    ('Mumbai', 'Arjun Mehta', '9810000001'),
    ('Mumbai', 'Sana Khan', '9810000002'),
    ('Mumbai', 'Rohit Sharma', '9810000003'),
    ('Delhi', 'Vikram Singh', '9810000004'),
    ('Delhi', 'Neha Gupta', '9810000005'),
    ('Delhi', 'Imran Ali', '9810000006'),
    ('Bengaluru', 'Kavya Rao', '9810000007'),
    ('Bengaluru', 'Suresh Nair', '9810000008'),
    ('Chennai', 'Lakshmi Iyer', '9810000009'),
    ('Chennai', 'Karthik Raj', '9810000010'),
    ('Kolkata', 'Ananya Das', '9810000011'),
    ('Kolkata', 'Sourav Ghosh', '9810000012'),
    ('Hyderabad', 'Fatima Begum', '9810000013'),
    ('Hyderabad', 'Ravi Teja', '9810000014'),
    ('Pune', 'Priya Joshi', '9810000015'),
    ('Pune', 'Amit Patil', '9810000016'),
    ('Jaipur', 'Mohit Saini', '9810000017'),
    ('Jaipur', 'Ritika Agarwal', '9810000018');
