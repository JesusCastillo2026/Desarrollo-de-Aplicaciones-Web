package com.tecsup.producto.service;
import com.tecsup.producto.dto.ProductoRequest;
import com.tecsup.producto.model.Producto;
import com.tecsup.producto.repository.ProductoRepository;
import java.util.List;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.web.server.ResponseStatusException;
@Service
public class ProductoService {
  private final ProductoRepository repo; private final CategoriaCircuitService categorias; private final long demoDelayMs;
  public ProductoService(ProductoRepository repo, CategoriaCircuitService categorias, @Value("${demo.delay-ms:0}") long demoDelayMs) { this.repo=repo; this.categorias=categorias; this.demoDelayMs=demoDelayMs; }
  public List<Producto> listar() { return repo.findAll(); }
  public Producto obtener(Long id) { retrasarSiConfigurado(); return repo.findById(id).orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND,"Producto no encontrado")); }
  private void retrasarSiConfigurado() { if (demoDelayMs <= 0) return; try { Thread.sleep(demoDelayMs); } catch (InterruptedException e) { Thread.currentThread().interrupt(); throw new IllegalStateException("Espera de demostración interrumpida",e); } }
  private void aplicar(Producto p, ProductoRequest d) { if (!categorias.disponible(d.categoriaId())) throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,"Categoría no disponible"); p.setNombre(d.nombre()); p.setPrecio(d.precio()); p.setStock(d.stock()); p.setCategoriaId(d.categoriaId()); }
  public Producto crear(ProductoRequest d) { Producto p=new Producto(); aplicar(p,d); return repo.save(p); }
  public Producto actualizar(Long id, ProductoRequest d) { Producto p=obtener(id); aplicar(p,d); return repo.save(p); }
  public void eliminar(Long id) { repo.delete(obtener(id)); }
}
