package com.work.ordersserver;

import com.work.ordersserver.service.impl.OrdersService;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;

@SpringBootTest
class OrdersServerApplicationTests {
    @Autowired
    OrdersService os;
    @Test
    void contextLoads() {
        System.out.println(os.selectOne("2606260845093041"));
    }

}
