# Mall_Test · 商城接口自动化测试项目

> 基于 Pytest + Requests + Allure + Jenkins 的四层分层接口自动化框架
> 目标服务：goods-server（端口 8261）、orders-server（端口 8361）

---

## 一、技术栈

| 维度 | 技术 | 版本 |
|------|------|------|
| 语言 | Python | 3.8+ |
| HTTP 请求 | requests | 2.31.0 |
| 测试框架 | Pytest | 7.4.0 |
| 可视化报告 | Allure Pytest | 2.13.2 |
| 数据库校验 | PyMySQL | 1.1.0 |
| CI | Jenkins | Pipeline as Code（Jenkinsfile） |

---

## 二、框架分层结构

```
Mall_Test/
├── common/              # 1. 工具层
│   ├── __init__.py
│   ├── http_client.py      # 基于 requests.Session 封装的 HTTP 客户端（自定义 headers、超时、日志）
│   ├── db_helper.py        # PyMySQL 封装（get_goods / get_stock / get_order / 等 6 个方法）
│   └── logger.py           # logging 配置
├── config/              # 2. 配置层
│   ├── paths.py            # 项目相对路径常量
│   └── settings.py         # 环境切换（DEV_CONFIG / PROD_CONFIG），支持 os.getenv 注入敏感信息
├── data/                # 3. 数据驱动层
│   ├── goods_data.py       # 商品接口参数化数据（新增/更新/扣减/恢复等多组）
│   └── order_data.py       # 订单接口参数化数据（新增/更新/删除等多组）
├── testcases/           # 4. 用例层
│   ├── conftest.py         # Fixture：goods_client / orders_client（session级）、db / test_goods（function级）
│   ├── test_goods.py       # 商品 CRUD + 库存扣减恢复（17 条用例）
│   ├── test_order.py       # 订单 CRUD（12 条用例）
│   └── test_business.py    # 核心业务链路 + 异常场景（9 条用例）
├── reports/   logs/     # 运行产物（.gitignore 忽略，不在仓库中）
├── run.py               # 交互式运行入口（菜单：1-全部/2-商品/3-订单/4-业务/5-生成报告）
├── pytest.ini           # Pytest 配置（用例发现规则、allure 命令、编码）
├── requirements.txt     # 依赖列表
├── Jenkinsfile          # Jenkins 声明式 Pipeline（见下文）
├── openapi_goods.json   # 商品服务 OpenAPI 定义（可导入 Apifox）
└── openapi_orders.json  # 订单服务 OpenAPI 定义（可导入 Apifox）
```

设计原则：**数据驱动、分层解耦、通用能力下沉到 common、断言聚焦在用例层**。

---

## 三、用例统计

按 Pytest 口径（参数化展开后）共 **38 条用例**：

| 测试文件 | 测试函数数 | 参数化展开后用例数 | 主要覆盖 |
|----------|-----------|-------------------|---------|
| test_goods.py | 7 | 17 | 商品 CRUD（新增4、更新4、扣减3、恢复3、列表、详情、删除） |
| test_order.py | 5 | 12 | 订单 CRUD（新增4、删除3、更新3、列表、详情） |
| test_business.py | 9 | 9 | 7 步下单支付删单链路、库存不足、重复订单号、删不存在订单、查不存在商品、删不存在商品、缺字段、扣超库存、扣不存在商品 |
| **合计** | **21** | **38** | — |

### 核心业务链路用例（TestCoreBusiness.test_order_pay_delete_flow）

这是项目中最具代表性的端到端链路，覆盖跨服务数据一致性：

```
1. POST /goods/insert  新增商品 → 断言 200 + "1"
2. POST /orders/insert 下单（onum=1）→ 断言返回"1"
3. DB 查库存 → 断言 stock_before - stock_after == onum
4. DB 查订单 → 断言订单存在且 ostate == "未付款"
5. POST /orders/update 模拟支付回调（ostate="已付款"）→ 断言"1"
6. GET /orders/selectOne → 断言 ostate == "已付款"
7. GET /orders/delete 删单 → 断言"1" + DB 库存恢复到初始值
```

---

## 四、快速开始

### 4.1 安装依赖

```bash
cd Mall_Test
pip install -r requirements.txt
# 国内加速：pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### 4.2 配置

默认是 **dev 环境**，指向本机 goods-server:8261 / orders-server:8361 / MySQL localhost:3309/shopping root 空密码。如生产/测试环境可通过环境变量切换：

```bash
# Windows PowerShell
$env:TEST_ENV="prod"
$env:DB_HOST="10.0.0.12"
$env:DB_PORT="3306"
$env:DB_USER="test_user"
$env:DB_PASSWORD="your-strong-password"
```

生产配置（PROD_CONFIG）所有敏感字段均走 `os.getenv`，**不会硬编码在代码里**，符合安全规范。

### 4.3 运行测试

**方式一：交互式菜单（Windows）**

```bash
cd Mall_Test
python run.py
# 输入 1-5 选择运行模式
```

**方式二：直接运行 Pytest**

```bash
# 全部用例 + Allure 原始结果
cd Mall_Test
pytest testcases/ -v --alluredir=reports/allure-results --tb=short

# 只跑商品
pytest testcases/test_goods.py -v

# 只跑核心业务链路
pytest testcases/test_business.py::TestCoreBusiness -v

# 生成并查看 Allure 报告（需要先安装 Allure CLI：https://allurereport.org/docs/install/）
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

---

## 五、Jenkins CI 集成

项目根包含声明式 Pipeline 文件 `Jenkinsfile`，定义了 7 个阶段：

| 阶段 | 说明 |
|------|------|
| 拉取代码 | `git branch: 'main', url: 'https://github.com/your-repo/mall-test.git'` （**请替换为真实仓库地址**） |
| 环境准备 | 输出 python/pip 版本 |
| 安装依赖 | `pip install -r requirements.txt -i <清华源>` |
| 运行测试 | `pytest testcases/ -v --alluredir=...`，always 段：出 Allure 报告 + 收集 JUnit 结果 |
| 生成报告 | `allure generate ...` 并 archiveArtifacts 归档报告 |
| Post Success/Failure | 成功打印信息；失败则调用 emailext 发邮件通知（默认 `test@example.com`，请替换） |
| Always | `cleanWs()` 清理工作空间 |

### Jenkins 配置要点

1. **插件**：Pipeline、Allure Jenkins Plugin、Email Extension Plugin、Git Parameter
2. **JDK**：JDK 8 以上（Allure 需要）
3. **工具配置**：全局工具里配置 `Allure Commandline`（2.13.2）、`Python 3.8`
4. **邮件**：系统配置里 Jenkins Location / Extended E-mail Notification 填 SMTP 服务器、用户名、授权码
5. **Pipeline from SCM**：新建 Pipeline 项目，"Pipeline" Tab 选择 "Pipeline script from SCM"，指向本仓库，脚本路径为 `Mall_Test/Jenkinsfile`

---

## 六、手工接口调试（Apifox）

详细操作手册见 [Apifox手工接口调试文档.md](Apifox手工接口调试文档.md)，包含：

- OpenAPI 文档导入流程
- 环境变量配置（goods:8261 / orders:8361 / MySQL 3309）
- 15 个接口参数合法性验证 + 10 个异常值场景
- 返回码对照表（跨服务契约不一致问题已标注）
- 下单扣库存、支付回调、删单恢复库存 3 条业务链路
- 10 条冒烟预测试用例 + Apifox 测试场景编排建议

**快速上手步骤：**

1. Apifox 新建项目 → 导入数据 → OpenAPI → 选择 `Mall_Test/openapi_goods.json`
2. 再导入一次 `Mall_Test/openapi_orders.json`
3. 环境管理 → 新建 dev-goods、dev-orders 环境 → 填好 `GOODS_BASE_URL`、`ORDERS_BASE_URL`
4. 按"冒烟预测试 10 条用例"顺序执行即可完成版本准入

---

## 七、测试资产文档

| 文档 | 路径 | 说明 |
|------|------|------|
| 整体接口测试报告 | [接口测试报告.md](接口测试报告.md) | 手工 + 自动化完整报告（含架构、协同、总结） |
| Apifox 手工调试手册 | [Apifox手工接口调试文档.md](Apifox手工接口调试文档.md) | 见上文第六节 |
| 黑盒/白盒测试体现说明 | [黑盒与白盒测试体现说明.md](黑盒与白盒测试体现说明.md) | 项目中黑盒、广义白盒、灰盒测试方法分类、代码分支映射表 |

---

## 八、测试方法体现

| 方法 | 体现 |
|------|------|
| **黑盒测试** | Apifox 手工调试（等价类/边界值/错误推测）、自动化接口请求-响应断言 |
| **广义白盒测试** | 通过阅读 Controller/ServiceImpl 代码，按 return 分支设计用例，15 条代码分支覆盖 13 条（覆盖率 87%）；PyMySQL 直连 DB 做三方闭环断言（接口↔DB↔读接口） |
| **灰盒测试** | 主体是 HTTP 黑盒 + DB 内部状态校验白盒相结合 |
| **数据驱动** | `data/goods_data.py`、`data/order_data.py` 数据与逻辑分离，`@pytest.mark.parametrize` 多参数组合覆盖 |
| **场景法** | `test_business.py` 中 7 步端到端链路，模拟用户真实下单流程 |
| **CI/CD** | Jenkinsfile Pipeline as Code，main 分支合并自动触发回归、出报告、失败发邮件 |
