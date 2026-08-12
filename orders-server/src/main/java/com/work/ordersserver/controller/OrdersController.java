package com.work.ordersserver.controller;

import com.alibaba.fastjson.JSON;
import com.alipay.api.AlipayApiException;
import com.alipay.api.AlipayClient;
import com.alipay.api.DefaultAlipayClient;
import com.alipay.api.internal.util.AlipaySignature;
import com.alipay.api.request.AlipayTradePagePayRequest;
import com.work.ordersserver.pojo.AlipayConfig;
import com.work.ordersserver.pojo.Orders;
import com.work.ordersserver.service.impl.OrdersService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.servlet.ModelAndView;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

@RestController
@CrossOrigin
public class OrdersController {

    @Autowired
    OrdersService os;
    @Autowired
    private AlipayConfig config;
    @Autowired
    GoodsFegin gf;
    @RequestMapping("pay")
    public String pay(@RequestBody Orders order) {
        //1、创建阿里支付客户端工具
        AlipayClient client = new DefaultAlipayClient(
                config.getGatewayUrl(),
                config.getApp_id(),
                config.getMerchant_private_key(),
                config.getFormat(),
                config.getCharset(),
                config.getAlipay_public_key(),
                config.getSign_type() );
        //2、设置请求参数
        AlipayTradePagePayRequest alipayRequest = new AlipayTradePagePayRequest();
        //页面跳转同步通知页面路径
        alipayRequest.setReturnUrl(config.getReturn_url());
        //服务器异步通知页面路径
        alipayRequest.setNotifyUrl(config.getNotify_url());
        //封装参数
        order.setTimeout_express(config.getTimeout_express());
        order.setProduct_code(config.getProduct_code());
        alipayRequest.setBizContent(JSON.toJSONString(order));
        String result="";
        try {
            //3、请求支付宝进行付款，并获取支付页面
            result  = client.pageExecute(alipayRequest).getBody();
        } catch (AlipayApiException e) {
            e.printStackTrace();
        }
        //返回付款信息
        return result;
    }


    @RequestMapping("/returnUrl")//同步回调
    public ModelAndView returnUrlMethod(Orders order, ModelAndView mv) throws Exception {
        // 获取支付宝GET过来反馈信息
        Map params = (Map) JSON.parse(JSON.toJSONString(order));
        System.out.println(params);//查看参数都有哪些
        // 调用SDK验证（支付宝公钥）
        boolean signVerified = AlipaySignature.rsaCheckV1(params, config.getAlipay_public_key(), config.getCharset(), config.getSign_type());
        // 验证签名通过
        if(signVerified){
            Orders temp = os.selectOne(order.getOut_trade_no());
            if (temp == null) {
                mv.setViewName("redirect:http://127.0.0.1:8849/shoppingclient/fail.html?"+order.getOut_trade_no());
                return mv;
            }
            temp.setOstate("已付款");
            temp.setSeller_id(order.getSeller_id());
            temp.setTimestamp(order.getTimestamp());
            temp.setTrade_no(order.getOut_trade_no());
            os.update(temp);
            mv.setViewName("redirect:http://127.0.0.1:8849/shoppingclient/index.html?"+order.getOut_trade_no());
        }else{
            //跳转到提示页面（失败的提示页面）
            mv.setViewName("redirect:http://127.0.0.1:8849/shoppingclient/fail.html?"+order.getOut_trade_no());
        }
        return mv;
    }


@RequestMapping("/insert")
    public String insert (@RequestBody Orders o){
        if (o.getOut_trade_no() != null && os.exists(o.getOut_trade_no())) {
            return "订单号重复";
        }
        String result = gf.updateGnum(o.getGid(), -o.getOnum());
        if ("库存不足".equals(result)) {
            return "库存不足";
        } else if ("商品不存在".equals(result)) {
            return "商品不存在";
        }
        os.insert(o);
        return "1";
    }
    @RequestMapping("/update")
    public String update(@RequestBody Orders o){
        os.update(o);
        return "1";
    }
    @RequestMapping("/delete")
    public String delete(String oid){
        System.out.println("删除订单："+oid);
        Orders o = os.selectOne(oid);
        if (o == null) {
            return "订单不存在";
        }
        gf.updateGnum(o.getGid(), o.getOnum());
        os.delete(oid);
        return "1";
    }
    @RequestMapping("/deleteList")
    public String deleteList(@RequestBody ArrayList<Orders> ls){
        os.deleteList(ls);
        return "1";
    }
    @RequestMapping("/selectOne")
    public Object selectOne(String oid){
        Orders order = os.selectOne(oid);
        if (order == null) {
            return "订单不存在";
        }
        return order;
    }
    @RequestMapping("/selectList")
    public List selectList(String oid){
        return os.selectList();
    }
}
