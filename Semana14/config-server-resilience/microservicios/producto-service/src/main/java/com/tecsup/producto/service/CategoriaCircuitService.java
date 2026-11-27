package com.tecsup.producto.service;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;
import org.springframework.web.server.ResponseStatusException;
import io.github.resilience4j.circuitbreaker.annotation.CircuitBreaker;
@Service
public class CategoriaCircuitService {
  private final RestClient client;
  public CategoriaCircuitService(RestClient.Builder builder, @Value("${producto.url-categorias}") String baseUrl) { this.client=builder.baseUrl(baseUrl).build(); }
  @CircuitBreaker(name="categoriaService", fallbackMethod="categoriaFallback")
  public boolean disponible(Long id) { client.get().uri("/api/categorias/{id}",id).retrieve().toBodilessEntity(); return true; }
  private boolean categoriaFallback(Long id, Throwable error) { throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,"No se pudo validar la categoría; Circuit Breaker activado",error); }
}
