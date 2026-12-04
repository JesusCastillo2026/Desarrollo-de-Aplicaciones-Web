CREATE DATABASE IF NOT EXISTS bd_cliente CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE DATABASE IF NOT EXISTS bd_plato CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE DATABASE IF NOT EXISTS bd_pedido CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS bd_cliente.clientes (
  id_cliente BIGINT NOT NULL AUTO_INCREMENT, activo BIT NOT NULL, apellidos VARCHAR(80) NOT NULL,
  correo VARCHAR(120) NOT NULL, nombres VARCHAR(80) NOT NULL, numero_documento VARCHAR(20) NOT NULL,
  PRIMARY KEY (id_cliente), CONSTRAINT uk_cliente_documento UNIQUE (numero_documento)
);
CREATE TABLE IF NOT EXISTS bd_plato.platos (
  id_plato BIGINT NOT NULL AUTO_INCREMENT, disponible BIT NOT NULL, codigo VARCHAR(30) NOT NULL,
  descripcion VARCHAR(500), nombre VARCHAR(100) NOT NULL, precio DECIMAL(10,2) NOT NULL,
  PRIMARY KEY (id_plato), CONSTRAINT uk_plato_codigo UNIQUE (codigo)
);
CREATE TABLE IF NOT EXISTS bd_pedido.pedidos (
  id_pedido BIGINT NOT NULL AUTO_INCREMENT, estado VARCHAR(20) NOT NULL, fecha DATETIME(6) NOT NULL,
  id_cliente BIGINT NOT NULL, total DECIMAL(12,2) NOT NULL, PRIMARY KEY (id_pedido)
);
CREATE TABLE IF NOT EXISTS bd_pedido.detalle_pedido (
  id_detalle BIGINT NOT NULL AUTO_INCREMENT, cantidad INT NOT NULL, id_plato BIGINT NOT NULL,
  nombre_plato VARCHAR(100) NOT NULL, precio_unitario DECIMAL(10,2) NOT NULL,
  subtotal DECIMAL(12,2) NOT NULL, pedido_id BIGINT NOT NULL, PRIMARY KEY (id_detalle),
  CONSTRAINT fk_detalle_pedido FOREIGN KEY (pedido_id) REFERENCES bd_pedido.pedidos (id_pedido)
);

