package com.tecsup.pedido.service;
import org.springframework.stereotype.Service;
import io.github.resilience4j.circuitbreaker.annotation.CircuitBreaker;
@Service
public class ClienteCircuitService {
  private final ClienteRetryService retry;
  public ClienteCircuitService(ClienteRetryService retry) { this.retry=retry; }
  @CircuitBreaker(name="clienteService", fallbackMethod="fallback")
  public boolean disponible(Long id) { return retry.disponible(id); }
  private boolean fallback(Long id, Throwable error) { return false; }
}
