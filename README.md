# Desarrollo de Aplicaciones Web

Portafolio de laboratorios y evaluaciones organizados por semana.

**Documentos y descargas:** [índice de evaluaciones, laboratorios y materiales PDF](Documentos/README.md).

> [!IMPORTANT]
> ## 📝 EVALUACIÓN 1 — SEMANA 04
> Esta entrega corresponde a una **evaluación del módulo de Quirófano / Cirugía**. Incluye la solicitud quirúrgica, la evaluación preoperatoria y aprobación, la programación de cirugías y la gestión de los quirófanos necesarios para esa programación.
>
> **Entrega:** [Abrir carpeta de Evaluación 1](Semana04/Evaluaci%C3%B3n%201/quirofano-solicitudes-api/)


> [!IMPORTANT]
> ## 📝 EVALUACIÓN 2 — SEMANA 08
> Esta entrega amplía el Sistema de Gestión Quirúrgica con usuarios, roles, Spring Security, auditoría AOP y administración de cuentas.
>
> **Entrega:** [Abrir carpeta de Evaluación 2](Semana08/Evaluaci%C3%B3n%202/)

> [!IMPORTANT]
> ## 📝 EVALUACIÓN 3 — SEMANA 12
> Esta evaluación individual corresponde a la asignación N.º 4: Pedidos de restaurante. Incluye los servicios Cliente, Plato y Pedido, bases MySQL separadas, APIs REST, persistencia JPA y perfiles YAML. Las 28 aserciones de Postman aprobaron; el código, el informe PDF y las evidencias están en la carpeta de entrega.
>
> **Entrega:** [Abrir carpeta de Evaluación 3](Semana12/Evaluaci%C3%B3n%203/)

> [!IMPORTANT]
> ## 📝 EVALUACIÓN 4 — SEMANA 16
> Implementación integrada del sistema de pedidos de restaurante asignado a Jesús Castillo Sumire. Incluye Cliente, Plato y Pedido, bases independientes, Eureka, Spring Cloud Gateway, OpenFeign y Resilience4j con respuesta alternativa ante la caída de un servicio.
>
> **Entrega:** [Abrir carpeta de Evaluación 4](Semana16/Evaluaci%C3%B3n%204/)

## Contenido

<table>
  <thead>
    <tr><th>Semana</th><th>Trabajo</th><th>Objetivo</th></tr>
  </thead>
  <tbody>
    <tr><td align="center" valign="middle"><a href="Semana01/README.md">Semana 1</a></td><td>Laboratorio 1</td><td>Preparar el entorno de desarrollo y las herramientas necesarias para trabajar con Java y los proyectos del curso.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana02/README.md">Semana 2</a></td><td>Laboratorio 2</td><td>Comprender la inversión de control y aplicar la inyección de dependencias de Spring para conectar componentes con menor acoplamiento.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana03/README.md">Semana 3</a></td><td>Laboratorio 3</td><td>Desarrollar una API REST con Spring Boot para productos y ventas, aplicando arquitectura por capas, persistencia JPA/Hibernate, relaciones entre entidades, validaciones y reglas transaccionales de inventario.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana04/README.md">Semana 4</a></td><td>Laboratorio 4<br><br>Evaluación 1</td><td>Laboratorio: aplicar persistencia con Spring Boot, JPA e Hibernate, modelando entidades y conectándolas con la base de datos.<br><br>Evaluación: implementar el flujo del Sistema de Gestión Quirúrgica con solicitudes, evaluación y aprobación preoperatoria, programación de cirugías y gestión de quirófanos y disponibilidad.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana05/README.md">Semana 5</a></td><td>Laboratorio 5</td><td>Construir una API REST de productos con operaciones CRUD, persistencia relacional, validación de datos y manejo de errores.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana06/README.md">Semana 6</a></td><td>Laboratorio 6</td><td>Aplicar AOP para auditar operaciones de productos, registrar eventos y validar el acceso según roles.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana07/README.md">Semana 7</a></td><td>Laboratorio 7</td><td>Proteger una API REST con Spring Security, autenticación HTTP Basic, contraseñas BCrypt y autorización por roles.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana08/README.md">Semana 8</a></td><td>Laboratorio 8<br><br>Evaluación 2</td><td>Laboratorio: crear pruebas unitarias y de integración para productos, e implementar el CRUD de categorías con validaciones.<br><br>Evaluación: ampliar el Sistema de Gestión Quirúrgica con usuarios, roles, autenticación y autorización con Spring Security, auditoría AOP y administración de cuentas.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana09/README.md">Semana 9</a></td><td>Laboratorio 9</td><td>Implementar autenticación con JWT y proteger endpoints REST según roles de usuario.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana10/README.md">Semana 10</a></td><td>Laboratorio 10</td><td>Configurar los ambientes dev, qa, test y prod con Spring Profiles y variables de entorno en las API de productos y empleados.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana11/README.md">Semana 11</a></td><td>Laboratorio 11</td><td>Crear microservicios independientes para una tienda y un sistema de citas médicas, con APIs REST, persistencia JPA, validación y comunicación HTTP.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana12/README.md">Semana 12</a></td><td>Laboratorio 12<br><br>Evaluación 3</td><td>Laboratorio: crear servicios independientes registrados en Eureka y comunicar productos, categorías, clientes y pedidos mediante REST/OpenFeign, con bases separadas y validaciones.<br><br>Evaluación: desarrollar el sistema de pedidos de restaurante con microservicios Cliente, Plato y Pedido, persistencia separada, comunicación REST y perfiles YAML.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana13/service-discovery-gateway/README.md">Semana 13</a></td><td>Laboratorio 13</td><td>Registrar y descubrir microservicios con Eureka, centralizar las APIs mediante Spring Cloud Gateway y validar el enrutamiento REST y la persistencia independiente de cada servicio.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana14/config-server-resilience/README.md">Semana 14</a></td><td>Laboratorio 14</td><td>Centralizar la configuración de microservicios con Spring Cloud Config y aplicar tolerancia a fallos mediante Circuit Breaker, Retry y Bulkhead.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana15/README.md">Semana 15</a></td><td>Laboratorio 15</td><td>Implementar logging y monitoreo con Actuator, métricas Micrometer recolectadas en Prometheus, paneles en Grafana y trazabilidad distribuida con Micrometer Tracing y Zipkin para las llamadas entre microservicios.</td></tr>
    <tr><td align="center" valign="middle"><a href="Semana16/README.md">Semana 16</a></td><td>Evaluación 4</td><td>Integrar los microservicios Cliente, Plato y Pedido con bases de datos independientes, registro Eureka, API Gateway, comunicación OpenFeign y tolerancia a fallos con Circuit Breaker y fallback.</td></tr>
  </tbody>
</table>

Las carpetas conservan el código de los laboratorios y las evaluaciones ya realizados. El índice [Documentos](Documentos/README.md) reúne los PDF y los organiza por evaluación, laboratorio y semana.

