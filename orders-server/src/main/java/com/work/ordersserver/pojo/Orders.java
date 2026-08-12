package com.work.ordersserver.pojo;

import lombok.Data;

import javax.persistence.Entity;
import javax.persistence.Id;
import javax.persistence.Transient;

@Entity
@Data
public class Orders {
    @Id
	/*商户订单号，必填*/
    private String out_trade_no;
    /*商品编号，必填*/
    private Integer gid;
    /*订单(商品)名称，必填*/
    private String subject;
    /*付款金额，必填*/
    private String total_amount;
    /*商品描述，可空*/
    private String body;
    /*超时时间参数*/
    @Transient
    private String timeout_express;
    /*快捷即时到账*/
    @Transient
    private String product_code;
    
    //订单信息
    //单价
    private Double gprice;
    //数量
    private Integer onum;
    //状态 未付款、已付款
    private String ostate;

    //接收支付宝回调参数
    //字符集
    @Transient
    private String charset;
    //交易方式
    @Transient
    private String method;
    //签名内容
    @Transient
    private String sign;
    //支付宝交易流水号
    private String trade_no;
    //应用ID
    @Transient
    private String auth_app_id;
    //应用ID
    @Transient
    private String app_id;
    //版本号
    @Transient
    private String version;
    //签名方式
    @Transient
    private String sign_type;
    //商户PID
    private String seller_id;
    //支付时间
    private String timestamp;
}
