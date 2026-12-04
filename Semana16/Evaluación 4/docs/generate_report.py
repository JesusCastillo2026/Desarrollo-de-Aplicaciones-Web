from __future__ import annotations

import json
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageBreak,
    PageTemplate,
    Paragraph,
    Preformatted,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.graphics.shapes import Drawing, Line, Rect, String, Circle


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "evidencias"
OUTPUT = ROOT.parent.parent / "Documentos" / "Evaluación 4" / "EVALUACION_04.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

NAVY = colors.HexColor("#17324D")
BLUE = colors.HexColor("#176B87")
TEAL = colors.HexColor("#2A7F7F")
PALE = colors.HexColor("#EFF5F7")
LIGHT = colors.HexColor("#F6F8FA")
GRID = colors.HexColor("#CCD5DD")
TEXT = colors.HexColor("#23313F")
MUTED = colors.HexColor("#556574")
GREEN = colors.HexColor("#2D6B4D")
ORANGE = colors.HexColor("#A95B15")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=27, leading=32, textColor=NAVY, alignment=TA_CENTER, spaceAfter=10))
styles.add(ParagraphStyle(name="CoverSub", parent=styles["Normal"], fontName="Helvetica", fontSize=14, leading=20, textColor=BLUE, alignment=TA_CENTER, spaceAfter=8))
styles.add(ParagraphStyle(name="H1Custom", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=NAVY, spaceBefore=7, spaceAfter=8, keepWithNext=True))
styles.add(ParagraphStyle(name="H2Custom", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=15, textColor=BLUE, spaceBefore=7, spaceAfter=5, keepWithNext=True))
styles.add(ParagraphStyle(name="BodyCustom", parent=styles["BodyText"], fontName="Helvetica", fontSize=9.5, leading=14, textColor=TEXT, spaceAfter=6))
styles.add(ParagraphStyle(name="SmallCustom", parent=styles["BodyText"], fontName="Helvetica", fontSize=8, leading=11, textColor=MUTED, spaceAfter=4))
styles.add(ParagraphStyle(name="Cell", parent=styles["BodyText"], fontName="Helvetica", fontSize=8, leading=10, textColor=TEXT))
styles.add(ParagraphStyle(name="CellHead", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=8, leading=10, textColor=colors.white))
styles.add(ParagraphStyle(name="CodeCaption", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=BLUE, spaceBefore=3, spaceAfter=3))
styles.add(ParagraphStyle(name="Callout", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=9.5, leading=14, textColor=NAVY, backColor=PALE, borderColor=BLUE, borderWidth=0.6, borderPadding=8, spaceBefore=5, spaceAfter=8))


def P(text: str, style: str = "BodyCustom") -> Paragraph:
    return Paragraph(text, styles[style])


def code(text: str) -> Table:
    block = Preformatted(text.strip("\n"), ParagraphStyle("Code", fontName="Courier", fontSize=7.1, leading=9.1, textColor=TEXT, leftIndent=3, rightIndent=3))
    table = Table([[block]], colWidths=[468])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LIGHT),
        ("BOX", (0, 0), (-1, -1), 0.6, GRID),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return table


def architecture_diagram() -> Drawing:
    d = Drawing(468, 300)
    # Service registry and gateway
    d.add(Rect(173, 244, 122, 36, rx=7, ry=7, fillColor=PALE, strokeColor=BLUE, strokeWidth=1.2))
    d.add(String(234, 264, "EUREKA SERVER", textAnchor="middle", fontName="Helvetica-Bold", fontSize=9, fillColor=NAVY))
    d.add(String(234, 252, "8761 - registro y descubrimiento", textAnchor="middle", fontName="Helvetica", fontSize=7, fillColor=MUTED))
    d.add(Rect(173, 181, 122, 38, rx=7, ry=7, fillColor=colors.HexColor("#EAF2F8"), strokeColor=BLUE, strokeWidth=1.2))
    d.add(String(234, 202, "API GATEWAY", textAnchor="middle", fontName="Helvetica-Bold", fontSize=9, fillColor=NAVY))
    d.add(String(234, 190, "8080 - entrada central", textAnchor="middle", fontName="Helvetica", fontSize=7, fillColor=MUTED))
    # Lines between gateway/services and Eureka/services
    centers = [76, 234, 392]
    labels = ["CLIENTE", "PLATO", "PEDIDO"]
    dbs = ["bd_cliente", "bd_plato", "bd_pedido"]
    ports = ["8081", "8082", "8083"]
    for x in centers:
        d.add(Line(234, 244, x, 122, strokeColor=colors.HexColor("#8BA6B5"), strokeWidth=0.7, strokeDashArray=[3, 2]))
        d.add(Line(234, 181, x, 135, strokeColor=BLUE, strokeWidth=1.1))
        d.add(Line(x, 135, x, 129, strokeColor=BLUE, strokeWidth=1.1, endArrow=1))
    # Feign interaction from Pedido to Client and Plato
    d.add(Line(341, 70, 127, 70, strokeColor=TEAL, strokeWidth=1.3, strokeDashArray=[5, 3], endArrow=1))
    d.add(Line(341, 74, 285, 74, strokeColor=TEAL, strokeWidth=1.3, strokeDashArray=[5, 3], endArrow=1))
    d.add(String(234, 59, "OpenFeign: Pedido consulta Cliente y Plato", textAnchor="middle", fontName="Helvetica-Bold", fontSize=6.5, fillColor=TEAL))
    for x, label, port, db in zip(centers, labels, ports, dbs):
        d.add(Rect(x - 51, 78, 102, 49, rx=6, ry=6, fillColor=colors.white, strokeColor=BLUE, strokeWidth=1.1))
        d.add(String(x, 110, label, textAnchor="middle", fontName="Helvetica-Bold", fontSize=9, fillColor=NAVY))
        d.add(String(x, 96, f"{port} - Spring Boot", textAnchor="middle", fontName="Helvetica", fontSize=7, fillColor=MUTED))
        d.add(Rect(x - 51, 23, 102, 30, rx=4, ry=4, fillColor=LIGHT, strokeColor=GRID, strokeWidth=0.9))
        d.add(String(x, 41, "MySQL", textAnchor="middle", fontName="Helvetica-Bold", fontSize=8, fillColor=TEXT))
        d.add(String(x, 30, db, textAnchor="middle", fontName="Helvetica", fontSize=7, fillColor=MUTED))
        d.add(Line(x, 78, x, 54, strokeColor=GRID, strokeWidth=1, endArrow=1))
    d.add(String(8, 5, "Ruta de solicitudes: cliente -> Gateway -> servicio. Registro: línea discontinua. Comunicación Feign: línea verde discontinua.", fontName="Helvetica", fontSize=6.4, fillColor=MUTED))
    return d


def header_footer(canvas, doc):
    canvas.saveState()
    w, h = letter
    if doc.page > 1:
        canvas.setStrokeColor(GRID)
        canvas.setLineWidth(0.5)
        canvas.line(0.72 * inch, h - 0.55 * inch, w - 0.72 * inch, h - 0.55 * inch)
        canvas.setFont("Helvetica-Bold", 8)
        canvas.setFillColor(NAVY)
        canvas.drawString(0.72 * inch, h - 0.43 * inch, "EVALUACIÓN 04 - PEDIDOS DE RESTAURANTE")
    canvas.setStrokeColor(GRID)
    canvas.line(0.72 * inch, 0.55 * inch, w - 0.72 * inch, 0.55 * inch)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(0.72 * inch, 0.38 * inch, "Jesús Castillo Sumire")
    canvas.drawRightString(w - 0.72 * inch, 0.38 * inch, f"Página {doc.page}")
    canvas.restoreState()


def cell(text: str, head=False):
    return P(text, "CellHead" if head else "Cell")


def main():
    result_path = EVIDENCE / "resultado-integracion.json"
    results = json.loads(result_path.read_text(encoding="utf-8-sig")) if result_path.exists() else []
    fallback_path = EVIDENCE / "fallback-http-503.json"
    fallback = json.loads(fallback_path.read_text(encoding="utf-8-sig"))

    doc = BaseDocTemplate(str(OUTPUT), pagesize=letter, title="Evaluación 04 - Pedidos de restaurante", author="Jesús Castillo Sumire", leftMargin=0.72 * inch, rightMargin=0.72 * inch, topMargin=0.75 * inch, bottomMargin=0.72 * inch)
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="normal")
    doc.addPageTemplates([PageTemplate(id="all", frames=frame, onPage=header_footer)])
    story = []

    # Cover
    story.extend([Spacer(1, 0.58 * inch), P("EVALUACIÓN 04", "CoverTitle"), P("IMPLEMENTACIÓN E INTEGRACIÓN DE MICROSERVICIOS", "CoverSub"), Spacer(1, 0.16 * inch)])
    cover = Table([
        [P("Pedidos de restaurante", "H1Custom")],
        [P("Asignación individual N.º 4", "CoverSub")],
        [P("Microservicios Cliente, Plato y Pedido", "CoverSub")],
    ], colWidths=[468])
    cover.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE), ("BOX", (0, 0), (-1, -1), 1, BLUE), ("ALIGN", (0, 0), (-1, -1), "CENTER"), ("TOPPADDING", (0, 0), (-1, -1), 10), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
    story.extend([cover, Spacer(1, 0.28 * inch), P("Desarrollo de Aplicaciones Web Avanzado", "CoverSub"), P("Jesús Castillo Sumire", "CoverSub"), Spacer(1, 0.34 * inch), architecture_diagram(), PageBreak()])

    # Goals and rubric map
    story.extend([P("1. Objetivo y alcance", "H1Custom"), P("Implementar el sistema de pedidos de restaurante asignado, con tres servicios independientes, persistencia propia, APIs REST y una integración distribuida. Eureka registra y descubre las aplicaciones; Gateway centraliza las rutas; Pedido consulta Cliente y Plato con OpenFeign y aplica Circuit Breaker de Resilience4j cuando una dependencia falla.")])
    story.append(P("Matriz de verificación según la rúbrica del Word", "H2Custom"))
    rubric = [
        [cell("Criterio", True), cell("Resultado comprobado", True)],
        [cell("Arquitectura de microservicios"), cell("Implementados Cliente, Plato y Pedido en proyectos Maven separados, con puertos y configuración de bases propios.")],
        [cell("Persistencia y API REST"), cell("CRUD y validación HTTP comprobados en perfil demo con H2; las tres bases MySQL y el script SQL están configurados. MySQL no se ejecutó en este entorno.")],
        [cell("Eureka Server"), cell("El registro HTTP local devolvió los servicios Cliente, Plato y Pedido en estado disponible.")],
        [cell("API Gateway"), cell("Las rutas de negocio se probaron a través de localhost:8080, con CRUD y estados esperados.")],
        [cell("OpenFeign"), cell("La creación de Pedido consultó Cliente y Plato por sus nombres registrados y calculó el importe con el precio de Plato.")],
        [cell("Resilience4j"), cell("Al detener Cliente, POST /api/pedidos devolvió HTTP 503 con el mensaje del fallback, sin detener Pedido ni Gateway.")],
        [cell("Pruebas y sustentación"), cell("Se registraron pruebas HTTP locales y se adjuntó la colección Postman. Falta ejecutarla en Postman y tomar sus capturas; la sustentación oral sigue pendiente.")],
    ]
    table = Table(rubric, colWidths=[135, 333], repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("GRID", (0, 0), (-1, -1), 0.5, GRID), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    story.extend([table, Spacer(1, 7), P("Requisito de despliegue: Dockerfile y Docker Compose quedaron preparados, pero no se realizó un despliegue en nube. Para completarlo se debe elegir la plataforma, configurar secretos de MySQL y publicar los servicios.", "Callout"), PageBreak()])

    # Architecture
    story.extend([P("2. Arquitectura e integración", "H1Custom"), P("Las llamadas entran por el Gateway. Sus rutas usan lb://cliente-service, lb://plato-service y lb://pedido-service; el balanceador consulta Eureka para localizar instancias. Pedido usa Feign para obtener el cliente y el plato, pero persiste únicamente los IDs remotos y el precio consultado. No hay claves foráneas entre bases de distintos servicios.")])
    story.extend([architecture_diagram(), Spacer(1, 8)])
    arch_data = [
        [cell("Componente", True), cell("Puerto", True), cell("Función", True)],
        [cell("Eureka Server"), cell("8761"), cell("Registro y descubrimiento")],
        [cell("API Gateway"), cell("8080"), cell("Rutas centrales por nombre de servicio")],
        [cell("Cliente / Plato / Pedido"), cell("8081 / 8082 / 8083"), cell("CRUD REST y lógica de negocio separada")],
        [cell("MySQL"), cell("3306"), cell("Tres bases independientes: bd_cliente, bd_plato, bd_pedido")],
    ]
    at = Table(arch_data, colWidths=[118, 82, 268], repeatRows=1)
    at.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), BLUE), ("GRID", (0, 0), (-1, -1), 0.5, GRID), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    story.extend([at, P("Representación de datos", "H2Custom"), P("bd_cliente almacena identidad, correo y estado activo. bd_plato almacena código, nombre, precio y disponibilidad. bd_pedido guarda el pedido, estado, total y sus detalles; cada detalle conserva id_plato, nombre, cantidad, precio unitario y subtotal como una referencia remota y una copia del precio al momento de registrar la orden.") , PageBreak()])

    # Code snippets
    story.extend([P("3. Código clave y función", "H1Custom"), P("Gateway: rutas por descubrimiento", "H2Custom"), P("Estas rutas reciben las solicitudes de negocio en el puerto 8080 y las envían a las instancias registradas en Eureka.")])
    story.append(code("""spring:
  cloud:
    gateway:
      server:
        webflux:
          routes:
            - id: cliente-service
              uri: lb://cliente-service
              predicates: [Path=/api/clientes/**]
            - id: plato-service
              uri: lb://plato-service
              predicates: [Path=/api/platos/**]
            - id: pedido-service
              uri: lb://pedido-service
              predicates: [Path=/api/pedidos/**]"""))
    story.extend([P("OpenFeign: consulta por nombre de servicio", "H2Custom"), P("El cliente Feign no fija una dirección IP. Usa el nombre lógico cliente-service para que Spring Cloud lo resuelva con el registro y el balanceador.")])
    story.append(code("""@FeignClient(name = "cliente-service", path = "/api/clientes")
public interface ClienteFeignClient {
    @GetMapping("/{id}")
    ClienteRemotoResponse buscarPorId(@PathVariable Long id);
}"""))
    story.extend([P("Resilience4j: manejo alternativo", "H2Custom"), P("El fallback distingue un recurso inexistente de una dependencia no disponible. Si Cliente no responde, Pedido devuelve un HTTP 503 claro; un cliente inexistente se informa como 422.")])
    story.append(code("""@CircuitBreaker(name = "clienteService", fallbackMethod = "fallback")
public ClienteRemotoResponse buscar(Long id) {
    return cliente.buscarPorId(id);
}

private ClienteRemotoResponse fallback(Long id, Throwable error) {
    if (error instanceof FeignException.NotFound) {
        throw new ResponseStatusException(HttpStatus.UNPROCESSABLE_ENTITY,
                "No existe el cliente " + id + ".");
    }
    throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
            "El servicio Cliente no está disponible; Circuit Breaker ejecutó el fallback.", error);
}"""))
    story.extend([P("Lógica del pedido", "H2Custom"), P("Pedido valida que Cliente esté activo y que cada Plato esté disponible. Calcula subtotal = precio vigente × cantidad y total = suma de subtotales. El pedido no comparte una transacción distribuida con las otras bases: los datos remotos se consultan antes de guardar.") , PageBreak()])

    # Data and profiles
    story.extend([P("4. Persistencia, validación y perfiles", "H1Custom"), P("El script database/create-databases.sql crea las bases y tablas del dominio. Hibernate usa la estrategia de nombres de Spring para convertir propiedades Java como idCliente en columnas id_cliente. El detalle del pedido se relaciona por clave foránea local con su pedido; id_cliente e id_plato se conservan como IDs de servicios remotos.")])
    story.append(code("""CREATE DATABASE IF NOT EXISTS bd_cliente;
CREATE DATABASE IF NOT EXISTS bd_plato;
CREATE DATABASE IF NOT EXISTS bd_pedido;

-- Pedido conserva una referencia remota, no una FK a otra base
CREATE TABLE IF NOT EXISTS bd_pedido.pedidos (
  id_pedido BIGINT AUTO_INCREMENT PRIMARY KEY,
  estado VARCHAR(20) NOT NULL,
  fecha DATETIME(6) NOT NULL,
  id_cliente BIGINT NOT NULL,
  total DECIMAL(12,2) NOT NULL
);"""))
    story.extend([P("Validación de entrada", "H2Custom"), P("Los DTO usan Jakarta Validation: campos obligatorios, correo válido, límites de longitud, precio positivo y cantidades mayores que cero. Los controladores aplican @Valid y el manejador de errores construye respuestas JSON con estado, mensaje y ruta.")])
    story.append(code("""// ClienteRequest
@NotBlank @Size(max = 80) String nombres,
@NotBlank @Size(max = 80) String apellidos,
@NotBlank @Size(max = 20) String numeroDocumento,
@NotBlank @Email @Size(max = 120) String correo,
Boolean activo

// PedidoRequest
@NotNull @Positive Long idCliente,
@Size(max = 20) String estado,
@NotEmpty List<@Valid DetallePedidoRequest> detalles"""))
    story.extend([P("Ambientes", "H2Custom"), P("dev conecta a MySQL local y permite que Hibernate actualice el esquema. prod recibe DB_URL, DB_USERNAME y DB_PASSWORD por variables de entorno y valida el esquema existente. demo usa una base H2 independiente por servicio para probar sin el servidor MySQL; sus datos se pierden al detener el proceso.")])
    story.append(code("""# Ejemplo de inicio de Cliente para pruebas locales
$env:SPRING_PROFILES_ACTIVE='demo'
.\\mvnw.cmd -pl cliente-service spring-boot:run

# MySQL de desarrollo
DB_URL=jdbc:mysql://localhost:3306/bd_cliente
DB_USERNAME=root
DB_PASSWORD=<configurada localmente>"""))
    story.append(PageBreak())

    # Test results
    story.extend([P("5. Evidencia de pruebas funcionales", "H1Custom"), P("Se ejecutaron solicitudes HTTP reales contra localhost:8080 con Eureka y los servicios en ejecución. Los registros usaron datos de demostración sintéticos y se eliminaron al finalizar. Las verificaciones cubrieron el Gateway, Eureka, CRUD, validación, integración Feign y cálculos.")])
    table_data = [[cell("Operación", True), cell("Método", True), cell("HTTP", True)]]
    for item in results:
        table_data.append([cell(item.get("name", "")), cell(item.get("method", "")), cell(str(item.get("status", "")))])
    test_table = Table(table_data, colWidths=[315, 75, 78], repeatRows=1)
    test_table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), NAVY), ("GRID", (0, 0), (-1, -1), 0.45, GRID), ("VALIGN", (0, 0), (-1, -1), "TOP"), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    story.extend([test_table, Spacer(1, 7), P("La respuesta de pedido confirmó el precio obtenido desde Plato: dos unidades a S/ 50.00 produjeron S/ 100.00; luego tres unidades produjeron S/ 150.00. La colección Postman contiene las mismas comprobaciones para repetirlas en la aplicación.", "Callout"), P("Estas tablas son evidencia legible basada en las respuestas HTTP capturadas localmente, no una captura de pantalla de Postman. La ejecución de la colección en la interfaz de Postman y sus capturas quedan pendientes.", "SmallCustom"), PageBreak()])

    # Fallback evidence
    story.extend([P("6. Resiliencia y respuesta fallback", "H1Custom"), P("Se detuvo Cliente durante una prueba controlada, manteniendo activos Pedido, Eureka, Plato y Gateway. La solicitud POST /api/pedidos llegó por el Gateway. Pedido intentó consultar Cliente por Feign; al fallar la dependencia, Resilience4j activó el método alternativo y la API respondió HTTP 503 en JSON, sin una caída del servidor de pedidos.")])
    fb = Table([
        [P("Evidencia real de respuesta local", "CodeCaption")],
        [Preformatted("HTTP/1.1 503 Service Unavailable\nContent-Type: application/json\n\n" + json.dumps({"estado": fallback.get("estado"), "error": fallback.get("error"), "mensaje": fallback.get("mensaje"), "ruta": fallback.get("ruta")}, ensure_ascii=False, indent=2), ParagraphStyle("FallbackCode", fontName="Courier", fontSize=8, leading=11, textColor=TEXT))]
    ], colWidths=[468])
    fb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), LIGHT), ("BOX", (0, 0), (-1, -1), 0.8, TEAL), ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    story.extend([fb, Spacer(1, 10), P("Interpretación", "H2Custom"), P("El código 503 significa que el pedido no se pudo completar porque un servicio necesario no estaba disponible. El mensaje identifica el servicio caído y confirma que el fallback tomó el control. El 503 es intencional para comunicar una dependencia indisponible; no representa un error de compilación ni un cierre de Pedido.")])
    story.append(P("Pasos para repetir la prueba", "H2Custom"))
    for text in ["1. Inicia Eureka, Cliente, Plato, Pedido y API Gateway con el perfil demo.", "2. Espera a que los cuatro componentes de aplicación se registren en Eureka.", "3. Detén temporalmente Cliente y espera que su instancia deje de estar disponible.", "4. Ejecuta la colección Evaluacion04_CircuitBreaker_Fallback en Postman: POST /api/pedidos debe devolver 503 y el mensaje fallback.", "5. Inicia Cliente nuevamente; confirma su registro en Eureka."]:
        story.append(P(text))
    story.append(PageBreak())

    # Operations and pending work
    story.extend([P("7. Instalación, ejecución y despliegue", "H1Custom"), P("El proyecto es un reactor Maven con cinco módulos. Usa una terminal por proceso; inicia Eureka primero, después Cliente, Plato y Pedido, y finalmente Gateway. El README de la carpeta incluye comandos, rutas, perfiles y ejemplos para importar las colecciones.")])
    for cmd in [".\\mvnw.cmd -pl eureka-server spring-boot:run", "$env:SPRING_PROFILES_ACTIVE='demo'; .\\mvnw.cmd -pl cliente-service spring-boot:run", "$env:SPRING_PROFILES_ACTIVE='demo'; .\\mvnw.cmd -pl plato-service spring-boot:run", "$env:SPRING_PROFILES_ACTIVE='demo'; .\\mvnw.cmd -pl pedido-service spring-boot:run", ".\\mvnw.cmd -pl api-gateway spring-boot:run"]:
        story.append(code(cmd))
    story.extend([P("Preparación para despliegue", "H2Custom"), P("El repositorio contiene un Dockerfile multi-stage, docker-compose.yml, .dockerignore, .env.example y scripts de inicialización. Docker no está disponible en el equipo de ejecución usado para esta verificación; tampoco se hizo un despliegue externo. El archivo .env no debe publicarse: las contraseñas se configuran de forma privada en el entorno del proveedor.")])
    story.append(P("Pendientes para cerrar la entrega", "H2Custom"))
    for text in ["- Ejecutar la colección funcional y la de fallback desde Postman y adjuntar capturas de la interfaz.", "- Verificar el esquema y la conexión con MySQL 8 real; la verificación funcional actual usó H2 demo.", "- Desplegar Eureka, Gateway, servicios y MySQL en una plataforma compatible, y actualizar las URLs.", "- Preparar y realizar la sustentación individual según las indicaciones del curso."]:
        story.append(P(text))

    doc.build(story)
    print(OUTPUT)
    print(f"pages/results: report generated from {len(results)} local HTTP checks")


if __name__ == "__main__":
    main()

