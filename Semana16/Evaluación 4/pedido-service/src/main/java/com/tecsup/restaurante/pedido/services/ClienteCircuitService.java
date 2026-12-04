package com.tecsup.restaurante.pedido.services;

import com.tecsup.restaurante.pedido.client.ClienteFeignClient;
import com.tecsup.restaurante.pedido.dto.ClienteRemotoResponse;
import feign.FeignException;
import io.github.resilience4j.circuitbreaker.annotation.CircuitBreaker;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.web.server.ResponseStatusException;

@Service
public class ClienteCircuitService {
    private final ClienteFeignClient cliente;

    public ClienteCircuitService(ClienteFeignClient cliente) {
        this.cliente = cliente;
    }

    @CircuitBreaker(name = "clienteService", fallbackMethod = "fallback")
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
    }
}

