# Laboratorio 14 — Config Server y resiliencia

**Curso:** Desarrollo de Aplicaciones Web  
**Estudiante:** Jesús Castillo Sumire  
**Sección:** C24-D

## Objetivo
Centralizar la configuración de seis aplicaciones Spring mediante Spring Cloud Config, separar parámetros de desarrollo y producción con perfiles, y proteger llamadas REST con Circuit Breaker, Retry y Bulkhead.

## Arquitectura

| Aplicación | Puerto dev | Función |
|---|---:|---|
| Config Server | 8888 | Publica configuración desde `config-repo/` (backend native versionado junto al proyecto). |
| Eureka Server | 8761 | Registro de servicios. |
| Gateway | 8080 | Entrada HTTP a las APIs registradas. |
| Cliente | 8081 | Clientes y demostración opcional de latencia. |
| Categoría | 8082 | Categorías consumidas desde Producto. |
| Producto | 8083 | Productos y Circuit Breaker al consultar Categoría. |
| Pedido | 8084 | Pedidos; Retry para Cliente y Bulkhead para Producto. |

Los perfiles `dev` y `prod` tienen puertos y esquemas MySQL independientes. Las referencias entre microservicios son IDs y se validan por REST; no hay claves foráneas entre bases distintas.

## Requisitos
- Java 17 y Maven Wrapper incluido.
- MySQL de XAMPP disponible en `localhost:3306` con usuario `root` y contraseña vacía (o ajustar propiedades del datasource en `config-repo`).
- Puertos libres: 8080–8084, 8761 y 8888.

## Ejecución
Desde esta carpeta abre una terminal por proceso y deja cada una activa. Inicia primero Config Server, luego Eureka, los cuatro servicios y Gateway. Ejemplo:

```powershell
.\mvnw.cmd -f microservicios\config-server\pom.xml spring-boot:run
```

En las otras terminales ejecuta lo mismo cambiando el POM, en este orden: `eureka-server`, `categoria-service`, `cliente-service`, `producto-service`, `pedido-service` y `gateway-service`:

```powershell
.\mvnw.cmd -f microservicios\eureka-server\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\categoria-service\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\cliente-service\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\producto-service\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\pedido-service\pom.xml spring-boot:run
.\mvnw.cmd -f microservicios\gateway-service\pom.xml spring-boot:run
```

Consulta `http://localhost:8888/categoria-service/dev` y `/producto-service/dev` para verificar el Config Server. La consola Eureka queda en `http://localhost:8761`; el Gateway expone las APIs de servicios registrados.

## Resiliencia implementada
- **Circuit Breaker:** Producto protege la consulta REST a Categoría. Se aplica al validar Categoría desde Producto y a las llamadas de Pedido hacia Cliente y Producto. Cada instancia abre después de 3 llamadas mínimas con 50% de fallos en ventana de 5 y espera 10 s antes de probar recuperación.
- **Retry:** Pedido vuelve a intentar hasta 3 veces la consulta a Cliente, con espera de 2 s.
- **Bulkhead:** Pedido permite hasta 2 consultas concurrentes a Producto; las demás esperan hasta 1 s y reciben fallback si no consiguen espacio.
- La carpeta `config-repo` incluye el perfil opcional `demo`: activa `SPRING_PROFILES_ACTIVE=dev,demo` al iniciar Cliente y Producto para simular 5 s y 10 s de latencia. El perfil normal `dev` mantiene la demora en 0 ms.

## Evidencias y documento
El informe de la práctica, con fragmentos explicados, arquitectura, verificaciones y registros de respuestas HTTP y métricas verificados, se guarda en `output/pdf/Semana 14.pdf` y en `Documentos/Laboratorios/Semana 14/Semana 14.pdf` del repositorio.
