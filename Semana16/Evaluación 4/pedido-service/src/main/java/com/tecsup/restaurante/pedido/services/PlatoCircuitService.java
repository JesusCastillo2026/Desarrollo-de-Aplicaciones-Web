package com.tecsup.restaurante.pedido.services;

import com.tecsup.restaurante.pedido.client.PlatoFeignClient;
import com.tecsup.restaurante.pedido.dto.PlatoRemotoResponse;
import feign.FeignException;
import io.github.resilience4j.circuitbreaker.annotation.CircuitBreaker;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.web.server.ResponseStatusException;

@Service
public class PlatoCircuitService {
    private final PlatoFeignClient plato;

    public PlatoCircuitService(PlatoFeignClient plato) {
        this.plato = plato;
    }

    @CircuitBreaker(name = "platoService", fallbackMethod = "fallback")
    public PlatoRemotoResponse buscar(Long id) {
        return plato.buscarPorId(id);
    }

    private PlatoRemotoResponse fallback(Long id, Throwable error) {
        if (error instanceof FeignException.NotFound) {
            throw new ResponseStatusException(HttpStatus.UNPROCESSABLE_ENTITY,
                    "No existe el plato " + id + ".");
        }
        throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "El servicio Plato no está disponible; Circuit Breaker ejecutó el fallback.", error);
    }
}

