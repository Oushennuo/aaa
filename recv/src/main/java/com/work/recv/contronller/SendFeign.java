package com.work.recv.contronller;

import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;

@FeignClient("send-server")
public interface SendFeign {
    @RequestMapping("insert")
    public String insert(@RequestParam("sid") String sid);
}
