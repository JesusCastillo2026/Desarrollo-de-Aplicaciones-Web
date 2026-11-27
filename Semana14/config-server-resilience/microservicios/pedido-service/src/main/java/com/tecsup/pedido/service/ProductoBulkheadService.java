package com.tecsup.pedido.service;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;
import io.github.resilience4j.bulkhead.annotation.Bulkhead;
@Service
public class ProductoBulkheadService {
  private final RestClient client;
  public ProductoBulkheadService(RestClient.Builder builder,@Value("${pedido.url-productos}") String url) { client=builder.baseUrl(url).build(); }
  @Bulkhead(name="productoLookup", fallbackMethod="fallback")
  public boolean disponible(Long id) { client.get().uri("/api/productos/{id}",id).retrieve().toBodilessEntity(); return true; }
  private boolean fallback(Long id, Throwable error) { throw new IllegalStateException("Producto no respondió o el Bulkhead está lleno",error); }
}
