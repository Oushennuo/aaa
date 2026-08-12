package com.work.ordersserver.controller;

import org.springframework.cloud.openfeign.FeignClient;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;

@FeignClient("goods-server")
public interface GoodsFegin {
    @RequestMapping("updateGnum")
    public String updateGnum(@RequestParam("gid") Integer gid, @RequestParam("num") Integer num);

}
