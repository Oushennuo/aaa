package com.work.goodsserver.service.impl;

import com.work.goodsserver.dao.GoodsDao;
import com.work.goodsserver.pojo.Goods;
import com.work.goodsserver.service.GoodsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

@Service
public class GoodsServiceimpl implements GoodsService {
    @Autowired
    GoodsDao gdao;
    @Override
    public void insert(Goods g) {
        gdao.save(g);
    }

    @Override
    public void update(Goods g) {
        gdao.save(g);
    }

    @Override
    public void delete(Integer gid) {
        gdao.deleteById(gid);
    }

    @Override
    public void deleteList(java.util.List<Goods> gs) {
        gdao.deleteInBatch(gs);

    }

    @Override
    public Goods selectOne(Integer gid) {
        return gdao.findById(gid).orElse(null);
    }

    @Override
    public java.util.List<Goods> selectList() {
        return gdao.findAll();

    }

    @Override
    public int updateGnum(Integer gid, Integer num) {
        if (gid == null || num == null) {
            return -1;
        }
        Goods g = gdao.findById(gid).orElse(null);
        if (g == null) {
            return -1;
        }
        if (num < 0 && g.getGnum() + num < 0) {
            return -2;
        }
        g.setGnum(g.getGnum() + num);
        gdao.save(g);
        return 1;
    }

    @Override
    public boolean checkStock(Integer gid, Integer num) {
        Goods g = gdao.findById(gid).orElse(null);
        if (g == null) {
            return false;
        }
        return g.getGnum() >= num;
    }}
