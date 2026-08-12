package com.work.send.controller;

import lombok.extern.slf4j.Slf4j;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.time.LocalDateTime;

@RestController
@Slf4j //lombok提供，日志输出
public class SendController {
    @RequestMapping("insert")
    public String insert(String sid){
        log.info(LocalDateTime.now()+"~"+sid);
        return LocalDateTime.now()+"~"+sid;
    }
}
