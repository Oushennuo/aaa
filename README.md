# 微服务商城系统 Mall Demo

> 基于 Spring Boot + Spring Cloud Alibaba（Nacos）的商品/订单微服务 + Python 接口自动化测试体系

---

## 一、项目简介

本项目是一个电商/商城微服务 Demo，包含商品服务、订单服务两个核心微服务，配合**商品/订单服务接口自动化测试体系（Pytest+Allure+Jenkins）**，可作为后端微服务开发与软件测试实践的综合学习项目。

| 模块 | 技术栈 | 端口 | 说明 |
|------|--------|------|------|
| **goods-server** | Spring Boot 2.3 + Spring Cloud Alibaba Nacos + Spring Data JPA + MySQL | 8261 | 商品服务（CRUD + 库存扣减/恢复） |
| **orders-server** | Spring Boot 2.3 + Spring Cloud Alibaba Nacos + OpenFeign + 支付宝 SDK | 8361 | 订单服务（CRUD + 跨服务扣库存 + 支付宝支付） |
| **recv / send** | Spring Boot 2.3 + Nacos + OpenFeign | — | 示例的 feign 调用方/提供方服务（学习用途） |
| **jpademo** | Spring Boot 2.3 + Spring Data JPA | — | JPA 学习独立 Demo |
| **shoppingclient** | 纯 HTML/CSS/JS（静态前端） | — | 商城前端静态页面，调用后端 REST 接口 |
| **Mall_Test** | Python 3 + Requests + Pytest + Allure + Jenkins + PyMySQL | — | 四层分层接口自动化测试框架 |

---

## 二、架构特点

```
            ┌─────────────────────┐
            │   shoppingclient    │  静态前端（HTML/CSS/JS）
            └──────────┬──────────┘
                       │ HTTP
        ┌──────────────┼──────────────┐
        ▼              ▼               │
┌───────────────┐  ┌───────────────┐   │
│ goods-server  │  │ orders-server │   │
│   :8261       │  │   :8361       │   │
└───────┬───────┘  └───────┬───────┘   │
        │  OpenFeign(扣库存)  │         │
        │◄───────────────────┘         │
        │                              │
        │  服务注册/发现               │
        ▼                              ▼
   ┌──────────┐                  ┌──────────┐
   │  MySQL   │  :3309/shopping  │  Nacos   │
   └──────────┘                  └──────────┘
        ▲
        │ PyMySQL 直连校验
  ┌───────────────┐
  │  Mall_Test    │  Pytest 自动化 / Apifox 手工调试
  └───────┬───────┘
          │ Allure 报告
          ▼
  ┌───────────────┐
  │    Jenkins    │  CI 自动回归
  └───────────────┘
```

### 关键技术点

- **服务注册发现**：Nacos（通过 Spring Cloud Alibaba 2.2.3）
- **服务间调用**：Spring Cloud OpenFeign（订单服务调用商品服务 `updateGnum` 扣减/恢复库存）
- **持久层**：Spring Data JPA（MySQL 5.x 驱动，ddl-auto=update 自动建表）
- **支付能力**：Alipay SDK v4.16.2（沙箱环境，支付宝扫码支付）
- **自动化测试**：四层分层框架（common/config/data/testcases）、PyMySQL 三方闭环断言、Jenkinsfile Pipeline as Code

---

## 三、目录结构

```
aaa/
├── goods-server/            # 商品服务 (Spring Boot)
│   └── src/main/java/com/work/goodsserver/
│       ├── contronller/        # Controller（7 个接口）
│       ├── service/            # Service 接口 + ServiceImpl
│       ├── dao/                # JpaRepository DAO
│       └── pojo/Goods.java     # 商品实体（gid/gname/gtype/gprice/gnum/gbackup）
├── orders-server/           # 订单服务 (Spring Boot + OpenFeign + Alipay)
│   └── src/main/java/com/work/ordersserver/
│       ├── controller/OrdersController.java  # 8 个接口
│       ├── controller/GoodsFegin.java        # Feign 接口（扣库存）
│       ├── service/impl/                     # 订单 Service + ServiceImpl
│       └── pojo/                             # Orders + AlipayConfig
├── recv/  send/  jpademo/      # 学习用 Demo
├── shoppingclient/            # 静态前端页面（index.html/goodsmain.html/ordersmain.html）
├── Mall_Test/                 # 接口自动化测试项目
│   ├── common/                   # 工具层（HttpClient/DBHelper/Logger）
│   ├── config/                   # 配置层（环境 URL、DB 配置）
│   ├── data/                     # 数据驱动层（goods/order 测试数据）
│   ├── testcases/                # 用例层（3 个文件、21 个函数、38 条用例）
│   │   ├── test_goods.py         # 商品 CRUD + 库存
│   │   ├── test_order.py         # 订单 CRUD
│   │   └── test_business.py      # 核心链路 + 异常场景
│   ├── reports/  logs/           # 运行产物（.gitignore 忽略）
│   ├── run.py                    # 交互式运行入口
│   ├── pytest.ini                # Pytest 配置
│   ├── Jenkinsfile               # Jenkins 声明式 Pipeline
│   ├── openapi_goods.json        # 商品服务 OpenAPI 定义
│   └── openapi_orders.json       # 订单服务 OpenAPI 定义
├── pom.xml                      # 根 Maven 聚合 POM（skip=true，仅版本管理）
└── .gitignore                   # Java/Python/IDE/报告/日志 全量忽略
```

---

## 四、环境要求

| 软件 | 版本要求 | 备注 |
|------|---------|------|
| JDK | 1.8 (8) | Maven 配置的 maven.compiler.source/target=1.8 |
| Maven | 3.6+ | 建议 3.8.x |
| Python | 3.8+ | Mall_Test 用，Jenkinsfile 中配置为 3.8 |
| MySQL | 5.7.x / 8.x（开启兼容模式） | 项目使用 mysql-connector-java:5.1.46 |
| Nacos | 1.x / 2.x | 默认单机模式即可，端口 8848 |

---

## 五、快速启动

### 5.1 1. 准备 MySQL

```sql
CREATE DATABASE shopping DEFAULT CHARSET utf8mb4 COLLATE utf8mb4_general_ci;
-- 用户名默认 root，密码默认为空（见各服务 application.yml，可自行修改）
-- 首次启动会自动建表（spring.jpa.hibernate.ddl-auto=update）
```

### 5.2 2. 启动 Nacos

参考 [Nacos 官方文档](https://nacos.io/zh-cn/docs/quick-start.html)，本地单机启动：

```bash
# Linux/Mac
sh startup.sh -m standalone
# Windows
cmd startup.cmd -m standalone
```

访问 http://localhost:8848/nacos （默认账号密码 nacos/nacos），确认启动成功。

> ⚠️ **必须先启动 Nacos**，否则 goods-server/orders-server 启动时会因无法注册而失败。

### 5.3 3. 启动商品服务 goods-server

```bash
cd goods-server
mvn clean spring-boot:run
# 或 mvn clean package -DskipTests 后 java -jar target/goods-server-0.0.1-SNAPSHOT.jar
```

验证：浏览器访问 http://localhost:8261/selectList ，返回 `[]` 或已有的商品数组。

### 5.4 4. 启动订单服务 orders-server

```bash
cd orders-server
# ⚠️ 先修改 src/main/resources/alipay.properties，填入你自己的沙箱 app_id / 私钥 / 公钥
mvn clean spring-boot:run
```

验证：浏览器访问 http://localhost:8361/selectList ，返回 `[]` 或已有的订单数组。

---

## 六、接口清单

### 商品服务 goods-server（端口 8261）

| 方法 | 路径 | 说明 | 成功返回 |
|------|------|------|---------|
| POST | `/insert` | 新增商品 | `"1"` |
| POST | `/update` | 更新商品 | `"1"` |
| GET  | `/delete` | 删除商品（?gid=） | `"1"` 或 `"商品不存在"` |
| POST | `/deleteList` | 批量删除商品 | `"1"` |
| GET  | `/selectOne` | 查询单个商品（?gid=） | Goods JSON / 404 "商品不存在" |
| GET  | `/selectList` | 查询全部商品 | JSON 数组（空时为 `[]`） |
| GET  | `/updateGnum` | 更新库存（?gid=&num=，正=恢复/负=扣减） | `"1"`/`"库存不足"`/`"商品不存在"` |

### 订单服务 orders-server（端口 8361）

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/insert` | 下单（会跨服务 Feign 调用 goods-server /updateGnum 扣库存） |
| POST | `/update` | 更新订单（修改状态等） |
| GET  | `/delete` | 删除订单（会跨服务调用 goods-server /updateGnum 恢复库存） |
| POST | `/deleteList` | 批量删订单 |
| GET  | `/selectOne` | 查询单条订单 |
| GET  | `/selectList` | 查询全部订单 |
| POST | `/pay` | 发起支付宝支付（返回支付页面 HTML） |
| GET  | `/returnUrl` | 支付宝同步回调跳转地址 |

详细定义见 Mall_Test 下的 [openapi_goods.json](Mall_Test/openapi_goods.json) 和 [openapi_orders.json](Mall_Test/openapi_orders.json)，可直接导入 Apifox 使用。

---

## 七、运行自动化测试

详见 [Mall_Test/README.md](Mall_Test/README.md) 子模块说明。

---

## 八、上传 GitHub 须知

### 8.1 初始化 Git 并推送（Windows PowerShell）

```powershell
# 1. 在项目根目录初始化仓库
cd "e:\home work\0615object\aaa"
git init
git checkout -b main

# 2. 添加所有文件（.gitignore 已配置好，会自动忽略 target/pycache/报告/崩溃日志等）
git add -A

# 3. 确认敏感文件没有被添加（最关键一步！）
git status
# 请确认以下文件未出现在待提交列表：
#   - orders-server/src/main/resources/alipay.properties 里只有占位符，没有真实私钥
#   - 根目录没有 hs_err_pid*.log / replay_pid*.log
#   - goods-server/target / orders-server/target 没有被包含
#   - Mall_Test/.pytest_cache / Mall_Test/logs / Mall_Test/reports 没有被包含

# 4. 提交
git commit -m "init: 微服务商城系统 + 接口自动化测试框架"

# 5. 在 GitHub 新建空仓库（例如：yourname/mall-microservice-demo），然后关联并推送
git remote add origin https://github.com/<yourname>/<your-repo>.git
git push -u origin main
```

### 8.2 本地覆盖敏感信息

由于公开仓库中 `alipay.properties` 已替换为占位符，本地需要手动填入真实密钥才能跑支付功能：

```
# 编辑 orders-server/src/main/resources/alipay.properties，将以下三项替换为自己的沙箱值：
alipayconfig.app_id = <你的沙箱APPID>
alipayconfig.merchant_private_key = <你的应用私钥PKCS8>
alipayconfig.alipay_public_key = <支付宝公钥>
```

> 建议：本地修改后不要提交，或使用 `git update-index --assume-unchanged` 命令忽略该文件的本地变更：
> ```bash
> git update-index --assume-unchanged orders-server/src/main/resources/alipay.properties
> ```

---

## 九、测试资产与文档

项目中包含多份测试相关文档（均位于 Mall_Test/ 目录）：

| 文档 | 说明 |
|------|------|
| [Mall_Test/README.md](Mall_Test/README.md) | 自动化测试框架使用说明 |
| [Mall_Test/接口测试报告.md](Mall_Test/接口测试报告.md) | 手工 + 自动化接口测试总结报告 |
| [Mall_Test/Apifox手工接口调试文档.md](Mall_Test/Apifox手工接口调试文档.md) | Apifox 手工接口调试操作手册（参数/异常/返回码/业务逻辑/冒烟） |
| [Mall_Test/黑盒与白盒测试体现说明.md](Mall_Test/黑盒与白盒测试体现说明.md) | 项目中黑盒、白盒、灰盒测试方法分类说明 |

---

## 十、常见问题

| 问题 | 解决 |
|------|------|
| goods-server / orders-server 启动失败，报 `could not register to nacos` | 先启动 Nacos（单机模式），检查 8848 端口是否开放 |
| 数据库连接失败 `Communications link failure` | 确认 MySQL 端口 3309，可在 application.yml 里改成 3306；确认数据库 `shopping` 已创建；确认密码为空或与 yml 一致 |
| MySQL 驱动报 `Unknown system variable 'query_cache_size'` | 将 application.yml 中的 driver-class-name 改为 `com.mysql.cj.jdbc.Driver` 并把驱动升到 8.x |
| orders-server 支付报签名错误 | 检查 alipay.properties 中三条密钥（app_id、merchant_private_key、alipay_public_key）格式是否完整；注意是"PKCS8 格式应用私钥"，不是应用公钥 |
| 前端页面跨域 | 两个服务 resources/static/index.html 都已内置，直接访问 `http://localhost:8261` 和 `http://localhost:8361` 即可 |
