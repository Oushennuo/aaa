package com.work.ordersserver.service.impl;

import com.work.ordersserver.dao.OrdersDao;
import com.work.ordersserver.pojo.Orders;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.List;

@Service
public class OrdersServiceImpl implements OrdersService {

    @Autowired
    OrdersDao odao;

    @Override
    public void insert(Orders o) {
        // 如果没有传入out_trade_no，自动生成一个
        if (o.getOut_trade_no() == null || o.getOut_trade_no().isEmpty()) {
            String no = LocalDateTime.now().format(DateTimeFormatter.ofPattern("yyMMddHHmmss"));
            no += (int)(Math.random()*9000+1000);
            o.setOut_trade_no(no);
        }
        odao.save(o);
    }

    @Override
    public void update(Orders o) {
        odao.save(o);
    }

    @Override
    public void delete(String oid) {
        odao.deleteById(oid);
    }

    @Override
    public Orders selectOne(String oid) {
        return odao.findById(oid).orElse(null);
    }

    @Override
    public void deleteList(List<Orders> ls) {
        odao.deleteInBatch(ls);
    }

    @Override
    public List<Orders> selectList() {
        return odao.findAll();
    }

    @Override
    public boolean exists(String out_trade_no) {
        return odao.existsById(out_trade_no);
    }
}