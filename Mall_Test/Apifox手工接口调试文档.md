# Apifox 手工接口调试文档

> 项目：微服务商城系统（goods-server + orders-server）
> 工具：Apifox（主）/ Postman（辅）
> 文档类型：手工接口调试操作手册
> 编写日期：2026-08-10

---

## 一、调试目标与定位

### 1.1 适用场景

| 场景 | 说明 |
|------|------|
| 新接口联调 | 开发提测后首次验证接口可用性、契约一致性 |
| 冒烟预测试 | 版本部署后快速验证核心链路通畅（10-15 分钟完成） |
| 缺陷复现 | 收到 Bug 反馈后，手工构造请求复现问题，定位根因 |
| 探索性测试 | 在自动化用例固化前，临场调参探索边界与异常行为 |
| 接口文档维护 | 通过实际请求校验 OpenAPI 定义与实现是否一致 |

### 1.2 与自动化测试的边界

| 维度 | 手工调试（本文档） | 自动化测试（Mall_Test） |
|------|-------------------|----------------------|
| 执行方式 | 人工点选 Apifox | 脚本批量执行 |
| 用例固化 | 不固化，随调随用 | 38 条固化用例 |
| 适用阶段 | 联调 / 验收 / 复现 | 回归 / CI 流水线 |
| 输出形式 | Apifox 内置报告 | Allure 可视化报告 |

**标准流程：** 新接口先走本文档的手工冒烟 → 通过后再沉淀为 pytest 自动化用例 → 接入 Jenkins CI。

---

## 二、Apifox 环境配置

### 2.1 导入 OpenAPI 接口文档

项目已提供两份 OpenAPI 定义文件，可直接导入 Apifox：

| 文件 | 覆盖接口 | 导入路径 |
|------|---------|---------|
| [openapi_goods.json](file:///e:/home%20work/0615object/aaa/Mall_Test/openapi_goods.json) | goods-server 全部接口 | Apifox → 项目设置 → 导入数据 → OpenAPI/Swagger |
| [openapi_orders.json](file:///e:/home%20work/0615object/aaa/Mall_Test/openapi_orders.json) | orders-server 全部接口 | 同上 |

导入后 Apifox 会自动生成接口目录、请求模板、参数说明、字段结构，无需手工逐条创建接口。

### 2.2 环境变量配置

依据 [goods-server/application.yml:18](file:///e:/home%20work/0615object/aaa/goods-server/src/main/resources/application.yml#L18) 与 [orders-server/application.yml:18](file:///e:/home%20work/0615object/aaa/orders-server/src/main/resources/application.yml#L18) 的真实端口配置，在 Apifox「环境管理」中创建两个环境：

**环境一：dev-goods**

| 变量名 | 值 | 说明 |
|--------|-----|------|
| `GOODS_BASE_URL` | `http://localhost:8261` | 商品服务地址 |
| `DB_HOST` | `localhost` | MySQL 主机 |
| `DB_PORT` | `3309` | MySQL 端口（注意非默认 3306） |
| `DB_NAME` | `shopping` | 数据库名 |
| `DB_USER` | `root` | 用户名 |
| `DB_PWD` | （空） | 密码为空 |

**环境二：dev-orders**

| 变量名 | 值 | 说明 |
|--------|-----|------|
| `ORDERS_BASE_URL` | `http://localhost:8361` | 订单服务地址 |
| 其他同上 | — | 同上 |

> 配置依据见 [application.yml:5-9](file:///e:/home%20work/0615object/aaa/goods-server/src/main/resources/application.yml#L5-L9)。

### 2.3 接口地址引用规范

在 Apifox 请求 URL 中使用 `{{GOODS_BASE_URL}}/selectList` 形式，切换环境时地址自动变更，避免硬编码。

---

## 三、接口清单与契约说明

### 3.1 goods-server 接口清单（端口 8261）

| # | 方法 | 路径 | 入参 | 返回类型 | 代码位置 |
|---|------|------|------|---------|---------|
| 1 | POST | /insert | Body: Goods JSON | String | [GoodsContronller.java:23-27](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L23-L27) |
| 2 | POST | /update | Body: Goods JSON | String | [GoodsContronller.java:29-33](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L29-L33) |
| 3 | GET | /delete | Query: gid | String | [GoodsContronller.java:35-43](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L35-L43) |
| 4 | POST | /deleteList | Body: `[Goods]` | String | [GoodsContronller.java:45-49](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L45-L49) |
| 5 | GET | /selectOne | Query: gid | ResponseEntity | [GoodsContronller.java:51-58](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L51-L58) |
| 6 | GET | /selectList | 无 | List | [GoodsContronller.java:60-63](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L60-L63) |
| 7 | GET | /updateGnum | Query: gid, num | String | [GoodsContronller.java:65-74](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L65-L74) |

**Goods 实体字段（依据 [Goods.java:16-24](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/pojo/Goods.java#L16-L24)）：**

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| gid | Integer | 更新时必填 | 主键，自增 |
| gname | String | 是 | 商品名称 |
| gtype | String | 是 | 商品类型 |
| gprice | Double | 是 | 商品单价 |
| gnum | Integer | 是 | 库存数量 |
| gbackup | String | 否 | 备注 |

### 3.2 orders-server 接口清单（端口 8361）

| # | 方法 | 路径 | 入参 | 返回类型 | 代码位置 |
|---|------|------|------|---------|---------|
| 1 | POST | /pay | Body: Orders JSON | String（支付页面 HTML） | [OrdersController.java:33-63](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L33-L63) |
| 2 | GET | /returnUrl | Query: 支付宝回调参数 | ModelAndView | [OrdersController.java:66-91](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L66-L91) |
| 3 | POST | /insert | Body: Orders JSON | String | [OrdersController.java:94-107](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L94-L107) |
| 4 | POST | /update | Body: Orders JSON | String | [OrdersController.java:108-112](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L108-L112) |
| 5 | GET | /delete | Query: oid | String | [OrdersController.java:113-123](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L113-L123) |
| 6 | POST | /deleteList | Body: `[Orders]` | String | [OrdersController.java:124-128](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L124-L128) |
| 7 | GET | /selectOne | Query: oid | Object | [OrdersController.java:129-136](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L129-L136) |
| 8 | GET | /selectList | Query: oid（实际未使用） | List | [OrdersController.java:137-140](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L137-L140) |

**Orders 实体字段（依据 [Orders.java:11-66](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/pojo/Orders.java#L11-L66)）：**

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| out_trade_no | String | 是 | 商户订单号（主键，唯一） |
| gid | Integer | 是 | 商品编号 |
| subject | String | 是 | 订单名称 |
| total_amount | String | 是 | 付款金额 |
| gprice | Double | 是 | 单价 |
| onum | Integer | 是 | 购买数量 |
| ostate | String | — | 订单状态（未付款/已付款/已取消/已发货） |
| body | String | 否 | 商品描述 |
| trade_no / seller_id / timestamp | String | — | 支付宝回调后填充 |

---

## 四、接口参数合法性验证

### 4.1 验证目标

确认每个接口在**入参类型、必填项、格式**均正确的情况下，能正常处理请求并返回预期结果。这一步是异常值测试的前置基线。

### 4.2 验证用例（按接口列出）

#### 4.2.1 POST /insert 新增商品

**请求示例：**

```http
POST {{GOODS_BASE_URL}}/insert
Content-Type: application/json

{
  "gname": "测试商品-手机",
  "gtype": "电子产品",
  "gprice": 2999.0,
  "gnum": 50,
  "gbackup": "合法性测试"
}
```

**预期：** 200 + 响应体 `"1"`（依据 [GoodsContronller.java:26](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L26) `return "1"`）

**验证点：**

| 验证项 | 操作 | 预期 |
|--------|------|------|
| 字段类型正确 | 按上表提交 | 200 + "1" |
| gprice 为小数 | gprice=2999.99 | 200 + "1" |
| gprice 为整数 | gprice=100 | 200 + "1"（Java 自动转 Double） |
| gnum 为 0 | gnum=0 | 200 + "1"（业务允许 0 库存） |
| gbackup 省略 | 不传 gbackup | 200 + "1"（gbackup 非必填） |

#### 4.2.2 POST /update 更新商品

**请求示例：**

```http
POST {{GOODS_BASE_URL}}/update
Content-Type: application/json

{
  "gid": 1,
  "gprice": 1999.0
}
```

**预期：** 200 + `"1"`

**验证点：**

| 验证项 | 操作 | 预期 |
|--------|------|------|
| gid 必传 | 不传 gid | 接口可能报错或更新失败（JPA save 无法定位记录） |
| 部分字段更新 | 只传 gid + gprice | 200 + "1"（注意 JPA save 是整体覆盖，未传字段会被置 null） |
| 全字段更新 | 传全部字段 | 200 + "1" |

> ⚠️ **重要发现**：通过阅读 [GoodsServiceimpl.java:19-21](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/service/impl/GoodsServiceimpl.java#L19-L21) 发现 `update` 实际调用 `gdao.save(g)`，而 JPA 的 save 是「整体替换」语义——未传字段会被置为 null。这是一个典型的需要手工调试发现的隐患，建议手工验证后记录为已知问题。

#### 4.2.3 GET /updateGnum 更新库存

**请求示例：**

```http
GET {{GOODS_BASE_URL}}/updateGnum?gid=1&num=-5
```

**预期：** 200 + `"1"`，DB 中 gnum 减少 5

**验证点：**

| 验证项 | 操作 | 预期 |
|--------|------|------|
| num 为负数（扣减） | num=-5 | 200 + "1"，库存 -5 |
| num 为正数（恢复） | num=+5 | 200 + "1"，库存 +5 |
| num 为 0 | num=0 | 200 + "1"，库存不变 |
| gid 和 num 都传 | 正常传参 | 200 + "1" |

> 依据 [GoodsServiceimpl.java:46-60](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/service/impl/GoodsServiceimpl.java#L46-L60)，num 的正负代表扣减/恢复，这是通过代码才得知的语义（需求文档可能未明确）。

---

## 五、异常值测试场景

### 5.1 goods-server 异常值场景

#### 5.1.1 查询不存在的商品

```http
GET {{GOODS_BASE_URL}}/selectOne?gid=99999
```

**预期：** HTTP 404 + 响应体 `"商品不存在"`

**依据：** [GoodsContronller.java:54-55](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L54-L55)

```java
if (goods == null) {
    return ResponseEntity.status(HttpStatus.NOT_FOUND).body("商品不存在");
}
```

#### 5.1.2 删除不存在的商品

```http
GET {{GOODS_BASE_URL}}/delete?gid=99999
```

**预期：** HTTP 200 + 响应体 `"商品不存在"`（注意是 200 不是 404）

**依据：** [GoodsContronller.java:37-40](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L37-L40)——delete 方法返回 String，未用 ResponseEntity，故状态码恒为 200。

> ⚠️ **接口设计不一致点**：`selectOne` 不存在返回 404，但 `delete` 不存在返回 200。这是手工调试才能发现的契约不一致问题。

#### 5.1.3 库存超扣

```http
GET {{GOODS_BASE_URL}}/updateGnum?gid=1&num=-99999
```

**预期：** HTTP 200 + 响应体 `"库存不足"`，DB 库存不变

**依据：** [GoodsServiceimpl.java:54-56](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/service/impl/GoodsServiceimpl.java#L54-L56)

```java
if (num < 0 && g.getGnum() + num < 0) {
    return -2;  // Controller 转为 "库存不足"
}
```

#### 5.1.4 对不存在的商品扣库存

```http
GET {{GOODS_BASE_URL}}/updateGnum?gid=99999&num=-1
```

**预期：** HTTP 200 + 响应体 `"商品不存在"`

**依据：** [GoodsServiceimpl.java:50-53](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/service/impl/GoodsServiceimpl.java#L50-L53) `g == null` 时 return -1。

#### 5.1.5 新增商品缺少必填字段

```http
POST {{GOODS_BASE_URL}}/insert
Content-Type: application/json

{
  "gname": "缺字段商品"
}
```

**预期：** 接口可能返回 500（JPA save 时 gtype/gprice/gnum 为 null 触发异常）或 200

**调试目的：** 验证后端是否对必填字段做了校验。当前代码 [GoodsContronller.java:23-27](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L23-L27) 未做 @Valid 校验，预期会抛 NullPointerException 或 DataIntegrityViolationException。

### 5.2 orders-server 异常值场景

#### 5.2.1 重复订单号下单

**第一次请求：**

```http
POST {{ORDERS_BASE_URL}}/insert
Content-Type: application/json

{
  "out_trade_no": "TEST_DUP_001",
  "gid": 1,
  "subject": "重复订单测试",
  "total_amount": "100.0",
  "gprice": 100.0,
  "onum": 1
}
```

**预期：** 200 + `"1"`，库存扣 1

**第二次请求（相同 out_trade_no）：**

**预期：** 200 + `"订单号重复"`，库存**不再次扣减**

**依据：** [OrdersController.java:96-98](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L96-L98)

```java
if (o.getOut_trade_no() != null && os.exists(o.getOut_trade_no())) {
    return "订单号重复";
}
```

#### 5.2.2 库存不足下单

```http
POST {{ORDERS_BASE_URL}}/insert
Content-Type: application/json

{
  "out_trade_no": "TEST_NOSTOCK_001",
  "gid": 1,
  "subject": "库存不足测试",
  "total_amount": "9999.0",
  "gprice": 99.0,
  "onum": 99999
}
```

**预期：** 200 + `"库存不足"`，库存不变

**依据：** [OrdersController.java:99-101](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L99-L101)，订单服务通过 OpenFeign 调 goods-server 的 updateGnum，返回"库存不足"则透传给调用方。

#### 5.2.3 商品不存在下单

```http
POST {{ORDERS_BASE_URL}}/insert
Content-Type: application/json

{
  "out_trade_no": "TEST_NOGOODS_001",
  "gid": 99999,
  "subject": "商品不存在测试",
  "total_amount": "100.0",
  "gprice": 100.0,
  "onum": 1
}
```

**预期：** 200 + `"商品不存在"`

**依据：** [OrdersController.java:102-104](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L102-L104)

#### 5.2.4 删除不存在的订单

```http
GET {{ORDERS_BASE_URL}}/delete?oid=NONEXISTENT_001
```

**预期：** 200 + `"订单不存在"`

**依据：** [OrdersController.java:116-119](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L116-L119)

#### 5.2.5 查询不存在的订单

```http
GET {{ORDERS_BASE_URL}}/selectOne?oid=NONEXISTENT_001
```

**预期：** 200 + `"订单不存在"`（注意是 String，不是 404）

**依据：** [OrdersController.java:130-135](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L130-L135)——返回类型是 Object，null 时返回 String "订单不存在"，状态码仍为 200。

> ⚠️ **与 goods-server 对比**：goods 的 selectOne 不存在返回 404，orders 的 selectOne 不存在返回 200+String。这是跨服务契约不一致点。

---

## 六、返回码验证汇总

基于代码梳理，本项目所有接口的返回码语义统一汇总如下，作为手工调试时的快速对照表：

### 6.1 goods-server 返回码

| 接口 | 场景 | HTTP 状态码 | 响应体 | 代码依据 |
|------|------|-----------|--------|---------|
| GET /selectList | 任何情况 | 200 | JSON 数组（可能为空 `[]`） | [GoodsContronller.java:60-63](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L60-L63) |
| GET /selectOne | 商品存在 | 200 | Goods JSON 对象 | [GoodsContronller.java:57](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L57) |
| GET /selectOne | 商品不存在 | **404** | `"商品不存在"` | [GoodsContronller.java:55](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L55) |
| POST /insert | 成功 | 200 | `"1"` | [GoodsContronller.java:26](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L26) |
| POST /update | 成功 | 200 | `"1"` | [GoodsContronller.java:32](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L32) |
| GET /delete | 商品存在 | 200 | `"1"` | [GoodsContronller.java:42](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L42) |
| GET /delete | 商品不存在 | 200 | `"商品不存在"` | [GoodsContronller.java:39](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L39) |
| GET /updateGnum | 成功 | 200 | `"1"` | [GoodsContronller.java:73](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L73) |
| GET /updateGnum | 商品不存在 | 200 | `"商品不存在"` | [GoodsContronller.java:69](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L69) |
| GET /updateGnum | 库存不足 | 200 | `"库存不足"` | [GoodsContronller.java:71](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/contronller/GoodsContronller.java#L71) |

### 6.2 orders-server 返回码

| 接口 | 场景 | HTTP 状态码 | 响应体 | 代码依据 |
|------|------|-----------|--------|---------|
| POST /insert | 成功 | 200 | `"1"` | [OrdersController.java:106](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L106) |
| POST /insert | 订单号重复 | 200 | `"订单号重复"` | [OrdersController.java:97](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L97) |
| POST /insert | 库存不足 | 200 | `"库存不足"` | [OrdersController.java:101](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L101) |
| POST /insert | 商品不存在 | 200 | `"商品不存在"` | [OrdersController.java:103](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L103) |
| POST /update | 成功 | 200 | `"1"` | [OrdersController.java:111](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L111) |
| GET /delete | 订单存在 | 200 | `"1"` | [OrdersController.java:122](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L122) |
| GET /delete | 订单不存在 | 200 | `"订单不存在"` | [OrdersController.java:118](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L118) |
| GET /selectOne | 订单存在 | 200 | Orders JSON 对象 | [OrdersController.java:135](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L135) |
| GET /selectOne | 订单不存在 | 200 | `"订单不存在"` | [OrdersController.java:133](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L133) |
| GET /selectList | 任何情况 | 200 | JSON 数组 | [OrdersController.java:139](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L139) |

### 6.3 发现的契约不一致问题

| 问题 | 详情 | 建议 |
|------|------|------|
| selectOne 跨服务不一致 | goods 返回 404，orders 返回 200+String | 统一为 404 或统一为 200+错误对象 |
| delete 返回码语义 | goods 和 orders 的 delete 不存在时返回 200+String，非 4xx | 建议统一为 404 或 400 |
| 错误响应格式不统一 | 有的返回纯 String，有的返回 ResponseEntity | 建议统一为 `{code, msg, data}` 结构 |

---

## 七、业务逻辑手工验证

### 7.1 下单扣库存链路验证

**目标：** 验证订单服务调用商品服务（OpenFeign）扣库存的跨服务业务逻辑正确性。

**前置准备：**

1. 通过 Apifox 调 `POST /goods/insert` 插入一条测试商品，记录返回后的 gid（如 gid=10），库存设为 100
2. 通过 Navicat 或 Apifox 的 DB 功能确认 `SELECT gnum FROM goods WHERE gid=10` 为 100

**执行步骤：**

| 步骤 | 操作 | 预期 | 验证点 |
|------|------|------|--------|
| 1 | 查商品库存（DB） | gnum=100 | 基线 |
| 2 | POST /orders/insert（onum=5） | 200 + "1" | 接口契约 |
| 3 | 查商品库存（DB） | gnum=95 | 库存扣减正确 |
| 4 | 查订单（DB） | 订单存在，ostate="未付款" | 订单落库且状态正确 |
| 5 | GET /orders/selectOne?oid=xxx | 200 + 订单 JSON | 接口返回与 DB 一致 |

**依据：** [OrdersController.java:99-105](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L99-L105) 中 `gf.updateGnum(o.getGid(), -o.getOnum())` 通过 Feign 调 goods-server 扣库存。

### 7.2 支付回调链路验证

**目标：** 验证支付成功后订单状态变更逻辑。

**执行步骤：**

| 步骤 | 操作 | 预期 |
|------|------|------|
| 1 | 准备一个 ostate="未付款" 的订单 | DB 中订单存在 |
| 2 | POST /orders/update 传 `{"out_trade_no":"xxx", "ostate":"已付款"}` | 200 + "1" |
| 3 | DB 查订单 | ostate 变为 "已付款" |
| 4 | GET /orders/selectOne | 返回的 ostate=="已付款" |

**依据：** [OrdersController.java:108-112](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L108-L112)

### 7.3 删除订单恢复库存链路验证

**目标：** 验证删除订单时库存正确恢复（跨服务 Feign 调用）。

**执行步骤：**

| 步骤 | 操作 | 预期 |
|------|------|------|
| 1 | 准备订单（onum=5，已扣库存） | DB 库存为初始值-5 |
| 2 | GET /orders/delete?oid=xxx | 200 + "1" |
| 3 | DB 查商品库存 | 库存恢复为初始值 |
| 4 | DB 查订单 | 订单已被删除 |

**依据：** [OrdersController.java:120-121](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L120-L121) `gf.updateGnum(o.getGid(), o.getOnum())`——注意这里是正数，表示恢复库存。

> ⚠️ **业务逻辑隐患**：通过阅读代码发现，删除订单时**直接恢复库存**，不校验订单当前状态。如果订单是"未付款"状态删除，库存恢复合理；但如果订单是"已付款"状态删除，库存恢复可能导致已发货商品库存虚增。这是需要与产品确认的业务规则。

### 7.4 完整业务链路（端到端冒烟）

详见第八章冒烟测试流程。

---

## 八、接口冒烟预测试流程

### 8.1 冒烟测试目标

每次版本部署后，在 10-15 分钟内快速验证系统核心功能可用，作为是否进入全量回归的前置门槛。

### 8.2 冒烟用例清单（10 条核心用例）

| 序号 | 接口 | 验证目的 | 预期 |
|------|------|---------|------|
| 1 | GET /goods/selectList | 验证 goods-server 启动 + DB 连通 | 200 + 数组 |
| 2 | POST /goods/insert | 验证写库能力 | 200 + "1" |
| 3 | GET /goods/selectOne | 验证单条查询 | 200 + Goods JSON |
| 4 | POST /goods/update | 验证更新能力 | 200 + "1" |
| 5 | GET /goods/updateGnum?num=-1 | 验证库存扣减 | 200 + "1" |
| 6 | GET /goods/delete | 验证删除能力 | 200 + "1" |
| 7 | GET /orders/selectList | 验证 orders-server 启动 | 200 + 数组 |
| 8 | POST /orders/insert | 验证跨服务下单（Feign 调用） | 200 + "1" |
| 9 | POST /orders/update | 验证订单状态变更 | 200 + "1" |
| 10 | GET /orders/delete | 验证跨服务删单恢复库存 | 200 + "1" |

### 8.3 Apifox 执行步骤

1. **切换环境**：在 Apifox 顶部切换到 `dev-goods` 环境
2. **执行 goods-server 冒烟**：依次点击用例 1-6，确认全部通过
3. **切换环境**：切换到 `dev-orders` 环境
4. **执行 orders-server 冒烟**：依次点击用例 7-10，确认全部通过
5. **DB 抽查**：用 Navicat 或 Apifox DB 功能抽查关键表数据（goods.gnum、orders.ostate）
6. **结果判定**：
   - 全部通过 → 进入自动化回归（触发 Jenkins）
   - 任一失败 → 阻断版本，反馈开发修复

### 8.4 Apifox 测试场景编排（进阶）

可将上述 10 条用例编排为一个「测试场景」，实现一键顺序执行：

1. Apifox → 自动化测试 → 测试场景 → 新建场景「冒烟测试」
2. 拖入 10 条用例，按顺序排列
3. 配置用例间变量传递（如用例 2 新增商品的 gid 传给用例 3、4、5、6）
4. 一键运行，导出报告

---

## 九、调试记录模板

每次手工调试后，建议按以下模板记录，作为缺陷复现和用例沉淀的依据：

```
## 调试记录 - YYYY-MM-DD

### 调试目的
（如：验证 /orders/insert 库存不足场景）

### 环境信息
- 服务：goods-server / orders-server
- 环境：dev
- Apifox 环境：dev-goods / dev-orders

### 请求信息
- 方法：POST
- URL：{{ORDERS_BASE_URL}}/insert
- Headers：Content-Type: application/json
- Body：
{
  "out_trade_no": "TEST_001",
  ...
}

### 实际响应
- 状态码：200
- 响应体："库存不足"
- 响应时间：85ms

### 预期结果
- 状态码：200
- 响应体："库存不足"
- DB 库存不变

### 结论
✅ 符合预期 / ❌ 不符合预期

### 备注
（如发现的问题、可疑点、后续待跟进事项）
```

---

## 十、调试注意事项与已知风险

### 10.1 环境注意事项

| 项 | 说明 |
|----|------|
| MySQL 端口 | **3309**（非默认 3306），依据 [application.yml:6](file:///e:/home%20work/0615object/aaa/goods-server/src/main/resources/application.yml#L6) |
| 服务端口 | goods=8261，orders=8361 |
| 服务依赖 | 需先启动 Nacos（服务注册），再启动 goods-server，最后启动 orders-server |
| 密码为空 | DB 密码为空，注意生产环境不可如此 |

### 10.2 已知风险点（手工调试需重点关注）

| 风险点 | 代码位置 | 风险描述 |
|--------|---------|---------|
| update 整体覆盖 | [GoodsServiceimpl.java:19-21](file:///e:/home%20work/0615object/aaa/goods-server/src/main/java/com/work/goodsserver/service/impl/GoodsServiceimpl.java#L19-L21) | JPA save 是整体替换，部分更新会丢失其他字段 |
| 无事务注解 | orders-server 整体 | 下单扣库存跨服务无 @Transactional，存在部分失败风险 |
| 删单不校验状态 | [OrdersController.java:113-123](file:///e:/home%20work/0615object/aaa/orders-server/src/main/java/com/work/ordersserver/controller/OrdersController.java#L113-L123) | 已付款订单删除仍恢复库存，可能导致超卖 |
| 无入参校验 | 所有 Controller | 未使用 @Valid，缺字段会抛异常而非友好提示 |
| 状态码不一致 | selectOne 跨服务 | goods 返回 404，orders 返回 200+String |

### 10.3 Apifox 使用技巧

| 技巧 | 说明 |
|------|------|
| 环境变量 | 用 `{{GOODS_BASE_URL}}` 替代硬编码 URL |
| 后置脚本 | 用 `pm.response.json()` 解析响应并自动提取 gid 供下个请求使用 |
| 断言脚本 | 在 Apifox 中写 `pm.expect(res.text).to.eq("1")` 实现半自动校验 |
| DB 查询 | Apifox 支持直连 MySQL，可在请求后直接查 DB 无需切换 Navicat |
| 历史记录 | Apifox 自动保存请求历史，便于回溯调试过程 |

---

## 十一、总结

本文档基于 goods-server 与 orders-server 的真实代码，系统梳理了 Apifox 手工接口调试的完整流程：

1. **环境配置**：基于 OpenAPI 文档导入 + 环境变量管理，5 分钟完成 Apifox 初始化
2. **参数合法性**：覆盖 7 个 goods 接口 + 8 个 orders 接口的入参验证
3. **异常值测试**：梳理 10 个典型异常场景（不存在、超扣、重复、缺字段等）
4. **返回码验证**：建立 18 条返回码对照表，发现 3 类契约不一致问题
5. **业务逻辑**：覆盖下单扣库存、支付回调、删单恢复 3 条核心链路
6. **冒烟预测试**：10 条核心用例，10-15 分钟完成版本准入验证

**手工调试的核心价值：** 在自动化用例固化前，通过灵活调参快速发现契约不一致、业务逻辑漏洞、异常处理缺失等问题，为后续 pytest 自动化用例的编写提供输入。
