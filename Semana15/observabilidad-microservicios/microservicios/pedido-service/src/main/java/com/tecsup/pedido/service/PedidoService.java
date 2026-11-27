package com.tecsup.pedido.service;
import com.tecsup.pedido.dto.PedidoRequest;
import com.tecsup.pedido.model.*;
import com.tecsup.pedido.repository.PedidoRepository;
import java.math.BigDecimal;
import java.util.*;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.web.server.ResponseStatusException;
@Service
public class PedidoService {
  private final PedidoRepository repo; private final ClienteCircuitService clientes; private final ProductoCircuitService productos;
  public PedidoService(PedidoRepository repo, ClienteCircuitService clientes, ProductoCircuitService productos) { this.repo=repo; this.clientes=clientes; this.productos=productos; }
  public List<Pedido> listar() { return repo.findAll(); }
  public Pedido obtener(Long id) { return repo.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND,"Pedido no encontrado")); }
  private Pedido nuevo(PedidoRequest d) {
    if (!clientes.disponible(d.idCliente())) throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,"Cliente no disponible luego de 3 intentos (Retry agotado)");
    Pedido p=new Pedido(); p.setFecha(d.fecha()); p.setIdCliente(d.idCliente()); BigDecimal total=BigDecimal.ZERO; List<DetallePedido> lines=new ArrayList<>();
    for (var x:d.detalles()) { if (!productos.disponible(x.idProducto())) throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,"Producto no disponible o capacidad Bulkhead alcanzada: "+x.idProducto()); DetallePedido line=new DetallePedido(); line.setIdProducto(x.idProducto()); line.setCantidad(x.cantidad()); line.setPrecio(x.precio()); line.setPedido(p); lines.add(line); total=total.add(x.precio().multiply(BigDecimal.valueOf(x.cantidad()))); }
    p.setDetalles(lines); p.setTotal(total); return p;
  }
  public Pedido crear(PedidoRequest d) { return repo.save(nuevo(d)); }
  public Pedido actualizar(Long id, PedidoRequest d) { Pedido old=obtener(id); Pedido n=nuevo(d); old.setFecha(n.getFecha()); old.setIdCliente(n.getIdCliente()); old.setTotal(n.getTotal()); old.getDetalles().clear(); for (DetallePedido line:n.getDetalles()) { line.setPedido(old); old.getDetalles().add(line); } return repo.save(old); }
  public void eliminar(Long id) { repo.delete(obtener(id)); }
}
