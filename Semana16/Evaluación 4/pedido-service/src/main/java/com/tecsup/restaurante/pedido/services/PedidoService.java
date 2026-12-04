package com.tecsup.restaurante.pedido.services;

import java.math.BigDecimal;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Set;

import com.tecsup.restaurante.pedido.dto.ClienteRemotoResponse;
import com.tecsup.restaurante.pedido.dto.DetallePedidoRequest;
import com.tecsup.restaurante.pedido.dto.PedidoRequest;
import com.tecsup.restaurante.pedido.dto.PedidoResponse;
import com.tecsup.restaurante.pedido.dto.PlatoRemotoResponse;
import com.tecsup.restaurante.pedido.model.DetallePedido;
import com.tecsup.restaurante.pedido.model.Pedido;
import com.tecsup.restaurante.pedido.repository.PedidoRepository;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

@Service
@Transactional
public class PedidoService {
    private static final Set<String> ESTADOS = Set.of(
            "REGISTRADO", "EN_PREPARACION", "LISTO", "ENTREGADO", "CANCELADO");

    private final PedidoRepository repository;
    private final ClienteCircuitService clientes;
    private final PlatoCircuitService platos;

    public PedidoService(PedidoRepository repository, ClienteCircuitService clientes, PlatoCircuitService platos) {
        this.repository = repository;
        this.clientes = clientes;
        this.platos = platos;
    }

    @Transactional(readOnly = true)
    public List<PedidoResponse> listar() {
        return repository.findAll().stream().map(PedidoResponse::from).toList();
    }

    @Transactional(readOnly = true)
    public PedidoResponse buscar(Long id) {
        return PedidoResponse.from(obtener(id));
    }

    public PedidoResponse crear(PedidoRequest request) {
        verificarCliente(request.idCliente());
        Pedido pedido = new Pedido();
        pedido.setIdCliente(request.idCliente());
        pedido.setEstado(normalizarEstado(request.estado(), "REGISTRADO"));
        actualizarDetalles(pedido, request.detalles());
        return PedidoResponse.from(repository.save(pedido));
    }

    public PedidoResponse actualizar(Long id, PedidoRequest request) {
        Pedido pedido = obtener(id);
        verificarCliente(request.idCliente());
        pedido.setIdCliente(request.idCliente());
        pedido.setEstado(normalizarEstado(request.estado(), pedido.getEstado()));
        actualizarDetalles(pedido, request.detalles());
        return PedidoResponse.from(repository.save(pedido));
    }

    public void eliminar(Long id) {
        repository.delete(obtener(id));
    }

    private void actualizarDetalles(Pedido pedido, List<DetallePedidoRequest> solicitudes) {
        Set<Long> platosUnicos = new HashSet<>();
        pedido.getDetalles().clear();
        BigDecimal total = BigDecimal.ZERO;
        for (DetallePedidoRequest solicitud : solicitudes) {
            if (!platosUnicos.add(solicitud.idPlato())) {
                throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                        "Cada plato debe aparecer una sola vez; ajuste su cantidad en el detalle.");
            }
            PlatoRemotoResponse plato = obtenerPlato(solicitud.idPlato());
            if (!plato.disponible()) {
                throw new ResponseStatusException(HttpStatus.CONFLICT,
                        "El plato " + plato.nombre() + " no está disponible.");
            }
            BigDecimal subtotal = plato.precio().multiply(BigDecimal.valueOf(solicitud.cantidad()));
            DetallePedido detalle = new DetallePedido();
            detalle.setIdPlato(plato.idPlato());
            detalle.setNombrePlato(plato.nombre());
            detalle.setCantidad(solicitud.cantidad());
            detalle.setPrecioUnitario(plato.precio());
            detalle.setSubtotal(subtotal);
            pedido.addDetalle(detalle);
            total = total.add(subtotal);
        }
        pedido.setTotal(total);
    }

    private void verificarCliente(Long idCliente) {
        ClienteRemotoResponse cliente = clientes.buscar(idCliente);
        if (!cliente.activo()) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "El cliente está inactivo.");
        }
    }

    private PlatoRemotoResponse obtenerPlato(Long idPlato) {
        return platos.buscar(idPlato);
    }

    private Pedido obtener(Long id) {
        return repository.findById(id).orElseThrow(() ->
                new ResponseStatusException(HttpStatus.NOT_FOUND, "No existe el pedido " + id + "."));
    }

    private String normalizarEstado(String estado, String valorPorDefecto) {
        if (estado == null || estado.isBlank()) return valorPorDefecto;
        String normalizado = estado.trim().toUpperCase(Locale.ROOT);
        if (!ESTADOS.contains(normalizado)) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                    "Estado inválido. Use REGISTRADO, EN_PREPARACION, LISTO, ENTREGADO o CANCELADO.");
        }
        return normalizado;
    }
}

