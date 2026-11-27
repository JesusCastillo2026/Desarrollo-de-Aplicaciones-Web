package com.tecsup.pedido.service;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;
import io.github.resilience4j.retry.annotation.Retry;
@Service
public class ClienteRetryService {
  private final RestClient client;
  public ClienteRetryService(RestClient.Builder builder,@Value("${pedido.url-clientes}") String url) { client=builder.baseUrl(url).build(); }
  @Retry(name="clienteLookup", fallbackMethod="fallback")
  public boolean disponible(Long id) { client.get().uri("/api/clientes/{id}",id).retrieve().toBodilessEntity(); return true; }
  private boolean fallback(Long id, Throwable error) { throw new IllegalStateException("Cliente no respondió luego de 3 intentos",error); }
}
