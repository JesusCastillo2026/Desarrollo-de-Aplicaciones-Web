# Laboratorio 15 - Observabilidad de microservicios

**Curso:** Desarrollo de Aplicaciones Web  
**Estudiante:** Jesús Castillo Sumire  
**Sección:** C24-D

## Objetivo
Instrumentar servicios Spring Boot para consultar su salud y sus logs, recolectar métricas con Micrometer y Prometheus, y seguir solicitudes entre servicios con Micrometer Tracing y Zipkin. Grafana presenta las métricas en un tablero común.

## Arquitectura

| Servicio | Puerto | Responsabilidad |
|---|---:|---|
| Config Server | 8888 | Distribuye propiedades desde `config-repo/`. |
| Eureka Server | 8761 | Registra y descubre instancias. |
| Gateway | 8080 | Punto de entrada y rutas hacia servicios descubiertos. |
| Cliente | 8081 | CRUD de clientes. |
| Categoría | 8082 | CRUD de categorías. |
| Producto | 8083 | CRUD de productos y consulta de categoría. |
| Pedido | 8084 | CRUD de pedidos; consulta Cliente y Producto. |
| Prometheus | 9090 | Recolecta métricas cada 15 segundos. |
| Grafana | 3000 | Presenta seis paneles de monitoreo. |
| Zipkin | 9411 | Recibe y visualiza trazas distribuidas. |

Los cuatro servicios de negocio usan una base independiente. El archivo `microservicios/database/create-databases.sql` prepara las bases MySQL de desarrollo y producción. Las relaciones entre servicios se mantienen como identificadores y se validan mediante llamadas REST.

## Requisitos
- Java 17 o superior.
- MySQL de XAMPP en `localhost:3306` para el modo de desarrollo predeterminado; usuario `root` y contraseña vacía, o ajustar las variables de entorno.
- Puertos libres: `8080-8084`, `8761`, `8888`, `9090`, `3000` y `9411`.
- Prometheus y Grafana instalados en Windows, o Docker Desktop para iniciar los tres componentes de monitoreo con Compose.

## Ejecutar los microservicios
Abre una terminal por proceso desde esta carpeta. Inicia Config Server primero, luego Eureka, los servicios de negocio y al final Gateway. Mantén cada terminal abierta.

```powershell
.\mvnw.cmd -f microservicios\config-server\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\eureka-server\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\categoria-service\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\cliente-service\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\producto-service\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\pedido-service\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\gateway-service\pom.xml spring-boot:run
```

En desarrollo, los servicios usan las bases MySQL `bd_categoria_dev`, `bd_cliente_dev`, `bd_producto_dev` y `bd_pedido_dev`. Para una prueba local desechable, puedes cambiar la URL de la base por H2 en memoria al iniciar cada servicio; los datos se borran al detener el proceso y no se modifica XAMPP.

## Actuator, logs y métricas
Cada aplicación incluye `spring-boot-starter-actuator` y `micrometer-registry-prometheus`. Los perfiles de desarrollo exponen `health`, `info`, `metrics`, `loggers` y `prometheus`, y muestran detalles del estado de salud. Las trazas se muestrean con probabilidad `1.0` en este laboratorio y se envían al endpoint `http://localhost:9411/api/v2/spans`.

Ejemplos de verificación:

```text
http://localhost:8083/actuator
http://localhost:8083/actuator/health
http://localhost:8083/actuator/loggers
http://localhost:8083/actuator/metrics
http://localhost:8083/actuator/prometheus
```

Repite las consultas en los puertos `8080-8084`, `8761` y `8888`. Las aplicaciones registran sus mensajes en consola; Micrometer Tracing añade los identificadores de traza y span a los logs asociados a una solicitud.

## Prometheus y Grafana en Windows
Desde la raíz del proyecto inicia Prometheus con la configuración nativa de Windows. Ajusta `PROMETHEUS_HOME` a la carpeta donde extrajiste Prometheus (por ejemplo, `C:\Prometheus`):

```powershell
$projectRoot = (Resolve-Path .).Path
$env:PROMETHEUS_HOME = 'C:\Prometheus'
& "$env:PROMETHEUS_HOME\prometheus.exe" --config.file="$projectRoot\monitoring\prometheus\prometheus-windows.yml"
```

En `http://localhost:9090/targets`, verifica que los siete trabajos estén `UP`; la consulta `up` debe devolver siete muestras con valor `1`. Para la instalación local de Grafana, agrega Prometheus como fuente con URL `http://localhost:9090` e importa `monitoring/grafana/dashboards/microservices.json`. Abre `http://localhost:3000` para consultar el tablero.

## Zipkin y trazas
Puedes levantar Zipkin en Docker junto con Prometheus y Grafana:

```powershell
$env:GF_SECURITY_ADMIN_PASSWORD='cambia-esta-clave'
docker compose up -d zipkin prometheus grafana
```

También puedes instalar Zipkin con Java siguiendo su [guía oficial de inicio rápido](https://zipkin.io/pages/quickstart). Después abre `http://localhost:9411`. Para generar una traza con llamadas entre Pedido, Cliente y Producto, crea un pedido con referencias existentes; la traza agrupa la petición de entrada y las consultas REST de ambos servicios.

## Tablero
`monitoring/grafana/dashboards/microservices.json` incluye seis paneles: servicios disponibles, uptime, memoria JVM, solicitudes HTTP, estado de Circuit Breakers y capacidad de Bulkhead. Los archivos `monitoring/prometheus/prometheus.yml` y `prometheus-windows.yml` se dirigen a los mismos puertos desde Docker y Windows, respectivamente.

## Validación realizada
- Los siete endpoints Actuator `health` respondieron `UP`.
- Los siete endpoints `/actuator/prometheus` respondieron HTTP 200 y quedaron como destinos `UP` en Prometheus.
- La consulta `up` devolvió siete muestras con valor `1`.
- Grafana confirmó la fuente Prometheus y el tablero de seis paneles.
- Zipkin recibió una traza de cinco spans entre `pedido-service`, `cliente-service` y `producto-service`.
- Se compiló cada módulo con Maven (`-DskipTests package`); no se ejecutó una suite de pruebas automatizadas.
- Las evidencias locales usaron bases H2 temporales en memoria para no alterar las bases de XAMPP. En uso normal, el perfil dev apunta a MySQL.

## Evidencias e informe
Las capturas de las respuestas reales de Actuator, Prometheus, Grafana y Zipkin están en `evidencias/`. El informe PDF de la semana se encuentra en [Documentos/Laboratorios/Semana 15](../../Documentos/Laboratorios/Semana%2015/Semana%2015.pdf).
