package com.tecsup.restaurante.plato;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.cloud.client.discovery.EnableDiscoveryClient;

@SpringBootApplication
@EnableDiscoveryClient
public class PlatoApplication {
    public static void main(String[] args) {
        SpringApplication.run(PlatoApplication.class, args);
    }
}
