package com.work.recv.contronller;

import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.time.LocalDateTime;

@RestController
@Slf4j
public class RecvController {
    @Autowired
    private SendFeign sf;
    @RequestMapping("update")
    public String update(String sid){
        log.info(LocalDateTime.now()+"==="+sid);
        return sf.insert(sid);
    }

    @RequestMapping("insert")
    public String insert(String sid){
        log.info(LocalDateTime.now()+"---"+sid);
        return LocalDateTime.now()+"---"+sid;
    }
}
