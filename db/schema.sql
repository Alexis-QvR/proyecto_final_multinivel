CREATE DATABASE IF NOT EXISTS rpg_manager;
USE rpg_manager;
DROP TABLE IF EXISTS personajes;
CREATE TABLE personajes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL,
    tipo VARCHAR(20) NOT NULL,
    nivel INT NOT NULL DEFAULT 1
);
INSERT INTO personajes (nombre, tipo, nivel) VALUES 
('Aragorn', 'Guerrero', 5),
('Gandalf', 'Mago', 8),
('Legolas', 'Arquero', 4);