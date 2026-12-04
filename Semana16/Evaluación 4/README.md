# Evaluación 4 - Pedidos de restaurante

**Curso:** Desarrollo de Aplicaciones Web Avanzado  
**Estudiante:** Jesús Castillo Sumire  
**Asignación individual:** N.º 4, Pedidos de restaurante

Implementación de Cliente, Plato y Pedido como servicios Spring Boot independientes. Cada servicio persiste en su propia base MySQL. Eureka registra los servicios, Spring Cloud Gateway dirige las solicitudes usando los nombres del registro, y Pedido usa OpenFeign y Resilience4j para consultar Cliente y Plato y responder de forma controlada cuando alguno no está disponible.

## Arquitectura y puertos

| Componente | Puerto | Responsabilidad |
|---|---:|---|
| Eureka Server | 8761 | Registro y descubrimiento de servicios |
| API Gateway | 8080 | Entrada central y rutas `/api/clientes/**`, `/api/platos/**`, `/api/pedidos/**` |
| Cliente | 8081 | CRUD de clientes y persistencia en `bd_cliente` |
| Plato | 8082 | CRUD de platos y persistencia en `bd_plato` |
| Pedido | 8083 | CRUD de pedidos/detalles en `bd_pedido`; consultas Feign a Cliente y Plato |
| MySQL | 3306 | Servidor de las tres bases independientes |

La base de Pedido guarda los IDs remotos de Cliente y Plato, sin claves foráneas entre bases. Los detalles sí tienen una clave foránea local al pedido.

## Requisitos

- Java 17 y MySQL 8.x.
- Maven Wrapper incluido (`mvnw.cmd`).
- Postman para ejecutar la colección.
- Docker Desktop si se desea levantar el sistema completo con Compose.

## Preparar MySQL

Con MySQL activo, ejecutar `database/create-databases.sql`. En desarrollo, cada servicio usa el perfil `dev`, conecta a su base y Hibernate actualiza las tablas. Usuario y contraseña se pueden cambiar mediante `DB_USERNAME` y `DB_PASSWORD`.

Para una comprobación local sin MySQL, usar el perfil `demo`, que crea una base H2 en memoria independiente para cada servicio. Este modo es temporal y pierde los datos cuando se detienen las aplicaciones.

## Ejecución en cinco terminales

Abre una terminal en esta carpeta y ejecuta una orden distinta en cada terminal. Inicia primero Eureka y luego los servicios; inicia Gateway al final.

```powershell
.\mvnw.cmd -pl eureka-server spring-boot:run
$env:SPRING_PROFILES_ACTIVE='demo'; .\mvnw.cmd -pl cliente-service spring-boot:run
$env:SPRING_PROFILES_ACTIVE='demo'; .\mvnw.cmd -pl plato-service spring-boot:run
$env:SPRING_PROFILES_ACTIVE='demo'; .\mvnw.cmd -pl pedido-service spring-boot:run
.\mvnw.cmd -pl api-gateway spring-boot:run
```

Panel de Eureka: `http://localhost:8761`. En MySQL se usa el perfil predeterminado `dev`; no combines `demo` con `dev` al mismo tiempo en el mismo puerto.

## Rutas REST

Todas las solicitudes de negocio se realizan por Gateway, en el puerto 8080.

| Servicio | Método y ruta | Operación |
|---|---|---|
| Cliente | `GET /api/clientes`, `GET /api/clientes/{id}` | Listar y consultar |
| Cliente | `POST /api/clientes`, `PUT /api/clientes/{id}`, `DELETE /api/clientes/{id}` | Crear, actualizar y eliminar |
| Plato | `GET /api/platos`, `GET /api/platos/{id}` | Listar y consultar |
| Plato | `POST /api/platos`, `PUT /api/platos/{id}`, `DELETE /api/platos/{id}` | Crear, actualizar y eliminar |
| Pedido | `GET /api/pedidos`, `GET /api/pedidos/{id}` | Listar y consultar |
| Pedido | `POST /api/pedidos`, `PUT /api/pedidos/{id}`, `DELETE /api/pedidos/{id}` | Crear, actualizar y eliminar |

Al registrar un pedido, Pedido consulta el cliente y los platos por OpenFeign usando Eureka, comprueba que el cliente esté activo y que cada plato esté disponible, conserva el precio consultado y calcula subtotal y total.

## Perfiles

- `dev`: MySQL local, `ddl-auto: update` y SQL visible. Ajusta `DB_URL`, `DB_USERNAME` y `DB_PASSWORD` si tu instalación no usa los valores locales predeterminados.
- `prod`: conexión por variables de entorno y `ddl-auto: validate`; requiere que el script SQL haya creado previamente las bases y tablas.
- `demo`: H2 en memoria para verificar la integración sin MySQL.

## Probar con Postman

Importa `postman/Evaluacion04_PedidosRestaurante.postman_collection.json` y ejecuta la colección en este orden: salud/registro, CRUD Cliente, CRUD Plato, CRUD Pedido, validación. La variable `baseUrl` ya apunta al Gateway local. La colección de tolerancia a fallos está separada en `postman/Evaluacion04_CircuitBreaker_Fallback.postman_collection.json`: ejecútala solo después de detener el servicio Cliente; el resultado esperado es HTTP 503 con el mensaje del fallback. Al finalizar, vuelve a iniciar Cliente.

## Prueba técnica realizada

La compilación Maven del reactor de cinco aplicaciones finalizó correctamente. En ejecución local con Eureka, H2 demo, Gateway y los tres servicios se comprobaron las operaciones CRUD, las rutas centrales, la consulta Feign desde Pedido, el cálculo de importes, la respuesta HTTP 400 de una entrada inválida y el fallback HTTP 503 al detener Cliente.

## Despliegue

El proyecto incluye Dockerfile, `docker-compose.yml`, `.env.example` y el script de inicialización SQL. El despliegue está preparado en esos archivos, pero debe ejecutarse en Docker o en una plataforma compatible y requiere configurar credenciales privadas para MySQL. No se incluye ninguna contraseña real en el repositorio.

## Archivos principales

- `eureka-server/`: servidor de registro.
- `api-gateway/`: rutas centrales.
- `cliente-service/`, `plato-service/`, `pedido-service/`: servicios de negocio.
- `database/create-databases.sql`: bases, tablas e índices/relaciones locales.
- `postman/`: colecciones de integración y fallback.
- `docker-compose.yml`, `Dockerfile`, `.env.example`: despliegue local.

