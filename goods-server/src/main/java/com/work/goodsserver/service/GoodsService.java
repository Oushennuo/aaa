package com.work.goodsserver.service;

import com.work.goodsserver.pojo.Goods;

import java.util.List;

public interface GoodsService {
    void insert(Goods g);
    void update(Goods g);
     void delete(Integer gid);
     void deleteList(List<Goods> gs);
     Goods selectOne(Integer gid);
     List<Goods> selectList();
     int updateGnum(Integer gid, Integer num);
     boolean checkStock(Integer gid, Integer num);
}
