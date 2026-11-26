CREATE DATABASE IF NOT EXISTS riskvault;

USE riskvault;

CREATE TABLE IF NOT EXISTS security_risks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    asset_name VARCHAR(100) NOT NULL,
    threat VARCHAR(150) NOT NULL,
    vulnerability TEXT NOT NULL,
    likelihood INT NOT NULL,
    impact INT NOT NULL,
    risk_score INT NOT NULL,
    risk_level VARCHAR(20) NOT NULL,
    mitigation TEXT NOT NULL,
    status VARCHAR(20) DEFAULT 'Open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);