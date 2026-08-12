package com.work.ordersserver.dao;

import com.work.ordersserver.pojo.Orders;
import org.springframework.data.jpa.repository.JpaRepository;

public interface OrdersDao extends JpaRepository<Orders, String> {
}
