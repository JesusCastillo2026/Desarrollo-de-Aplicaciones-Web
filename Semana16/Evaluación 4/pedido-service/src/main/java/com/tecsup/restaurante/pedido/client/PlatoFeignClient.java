package com.tecsup.restaurante.pedido.client;

import com.tecsup.restaurante.pedido.dto.PlatoRemotoResponse;
import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;

@FeignClient(name = "plato-service", path = "/api/platos")
public interface PlatoFeignClient {
    @GetMapping("/{id}")
    PlatoRemotoResponse buscarPorId(@PathVariable("id") Long id);
}

