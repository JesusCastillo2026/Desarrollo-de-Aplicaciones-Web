package com.tecsup.pedido.service;
import org.springframework.stereotype.Service;
import io.github.resilience4j.circuitbreaker.annotation.CircuitBreaker;
@Service
public class ProductoCircuitService {
  private final ProductoBulkheadService bulkhead;
  public ProductoCircuitService(ProductoBulkheadService bulkhead) { this.bulkhead=bulkhead; }
  @CircuitBreaker(name="productoPedidoService", fallbackMethod="fallback")
  public boolean disponible(Long id) { return bulkhead.disponible(id); }
  private boolean fallback(Long id, Throwable error) { return false; }
}
