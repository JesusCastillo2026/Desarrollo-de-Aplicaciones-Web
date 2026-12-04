#!/bin/sh
set -eu
mysql -uroot -p"$MYSQL_ROOT_PASSWORD" <<SQL
CREATE USER IF NOT EXISTS 'restaurant_user'@'%' IDENTIFIED BY '$MYSQL_APP_PASSWORD';
GRANT ALL PRIVILEGES ON bd_cliente.* TO 'restaurant_user'@'%';
GRANT ALL PRIVILEGES ON bd_plato.* TO 'restaurant_user'@'%';
GRANT ALL PRIVILEGES ON bd_pedido.* TO 'restaurant_user'@'%';
FLUSH PRIVILEGES;
SQL

