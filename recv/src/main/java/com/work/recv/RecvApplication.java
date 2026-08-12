package com.work.recv;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.cloud.openfeign.EnableFeignClients;


@SpringBootApplication
@EnableFeignClients//***启用Feign调用微服务***

public class RecvApplication {

    public static void main(String[] args) {
        SpringApplication.run(RecvApplication.class, args);
    }

}
