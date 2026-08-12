package com.work.jpademo.dao;

import com.work.jpademo.pojo.Bumen;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository //可省略
public interface BumenDao extends JpaRepository<Bumen, Integer> {
    //默认增删改查基础方法
    //按属性查询方法
    List<Bumen> daddr(String daddr);
}
