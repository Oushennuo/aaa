package com.work.ordersserver.service.impl;

import com.work.ordersserver.pojo.Orders;

import java.util.List;

public interface OrdersService {
    void insert(Orders o);
    void update(Orders o);
    void delete(String oid);
    void deleteList(List<Orders> ls);
    Orders selectOne(String oid);
    List<Orders> selectList();
    boolean exists(String out_trade_no);



}
