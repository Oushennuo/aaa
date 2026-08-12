package com.work.jpademo;

import com.work.jpademo.dao.BumenDao;
import com.work.jpademo.pojo.Bumen;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;

@SpringBootTest
class JpademoApplicationTests {

    @Autowired
    private BumenDao bdao;
    @Test
    void contextLoads() {
        bdao.save(new Bumen(null,"技术部","北京",360));
        System.out.println(bdao.findById(1).get());
    }


}
