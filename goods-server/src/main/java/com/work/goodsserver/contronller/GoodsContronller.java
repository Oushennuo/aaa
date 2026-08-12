package com.work.goodsserver.contronller;

import com.work.goodsserver.pojo.Goods;
import com.work.goodsserver.service.GoodsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.ArrayList;
import java.util.List;

@RestController
@CrossOrigin
public class GoodsContronller {

    @Autowired
    GoodsService gs;

    @RequestMapping("/insert")
    public String insert(@RequestBody Goods g){
        gs.insert(g);
        return "1";
    }

    @RequestMapping("/update")
    public String update(@RequestBody Goods g){
        gs.update(g);
        return "1";
    }

    @RequestMapping("/delete")
    public String delete(Integer gid){
        Goods goods = gs.selectOne(gid);
        if (goods == null) {
            return "商品不存在";
        }
        gs.delete(gid);
        return "1";
    }

    @RequestMapping("/deleteList")
    public String deleteList(@RequestBody ArrayList<Goods> ls){
        this.gs.deleteList(ls);
        return "1";
    }

    @RequestMapping("/selectOne")
    public ResponseEntity<?> selectOne(Integer gid){
        Goods goods = gs.selectOne(gid);
        if (goods == null) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND).body("商品不存在");
        }
        return ResponseEntity.ok(goods);
    }

    @RequestMapping("/selectList")
    public List selectList(){
        return gs.selectList();
    }

    @RequestMapping("/updateGnum")
    public String updateGnum(Integer gid, Integer num){
        int result = gs.updateGnum(gid, num);
        if (result == -1) {
            return "商品不存在";
        } else if (result == -2) {
            return "库存不足";
        }
        return "1";
    }
}