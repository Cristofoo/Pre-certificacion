
# Tabla de usuarios
CREATE TABLE usuarios (
	id INT AUTO_INCREMENT PRIMARY KEY,
	nombre VARCHAR(100) NOT NULL,
	apellido VARCHAR(100),
	email VARCHAR(100) NOT NULL UNIQUE,
	password VARCHAR(255) NOT NULL,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

# Tabla de viajes
CREATE TABLE viajes (
	id INT AUTO_INCREMENT PRIMARY KEY,
	destino VARCHAR(100) NOT NULL,
	descripcion TEXT,
	fecha_inicio DATE NOT NULL,
	fecha_fin DATE NOT NULL,
	usuario_id INT NOT NULL,
	created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
);

# Tabla de unión usuarios_viajes
CREATE TABLE usuarios_viajes (
	id INT AUTO_INCREMENT PRIMARY KEY,
	usuario_id INT NOT NULL,
	viaje_id INT NOT NULL,
	joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
	FOREIGN KEY (viaje_id) REFERENCES viajes(id)
);
