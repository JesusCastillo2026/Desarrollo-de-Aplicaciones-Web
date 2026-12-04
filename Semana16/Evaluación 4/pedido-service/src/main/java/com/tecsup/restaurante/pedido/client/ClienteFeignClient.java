package com.tecsup.restaurante.pedido.client;

import com.tecsup.restaurante.pedido.dto.ClienteRemotoResponse;
import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;

@FeignClient(name = "cliente-service", path = "/api/clientes")
public interface ClienteFeignClient {
    @GetMapping("/{id}")
    ClienteRemotoResponse buscarPorId(@PathVariable("id") Long id);
}

