package com.work.ordersserver.pojo;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;

import java.io.Serializable;

@ConfigurationProperties(prefix="alipayconfig", ignoreUnknownFields=false)
@Data
public class AlipayConfig implements Serializable {
   
    // 应用ID
    private String app_id;
    //商户私钥
    private String merchant_private_key;
    //支付宝公钥
    private String alipay_public_key;
    //服务器异步通知页面路径
    private String notify_url;
    //页面跳转同步通知页面路径
    private String return_url;
    //签名方式
    private String sign_type;
    //字符编码格式
    private String charset;
    //支付宝网关
    private String gatewayUrl;
    //格式
    private String format;
    //日志路径
    private String log_path;

    /*超时时间参数*/
    private String timeout_express;
    /*快捷即时到账*/
    private String product_code;
}
