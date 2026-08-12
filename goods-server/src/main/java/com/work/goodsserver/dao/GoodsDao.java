package com.work.goodsserver.dao;

import org.springframework.data.jpa.repository.JpaRepository;
import com.work.goodsserver.pojo.Goods;

public interface GoodsDao extends JpaRepository<Goods, Integer> {
}
