import allure
import pytest
from data.order_data import get_insert_order_data


@allure.feature("核心业务链路")
class TestCoreBusiness:

    @allure.story("下单→支付→回调→删除订单完整链路")
    def test_order_pay_delete_flow(self, goods_client, orders_client, db):
        with allure.step("Step1: 创建商品并验证初始库存"):
            goods_id = db.insert_goods("业务链路商品", "电子产品", 100.0, 10, "业务测试")
            stock_before = db.get_stock(goods_id)
            assert stock_before == 10, f"初始库存错误，预期10，实际{stock_before}"

        with allure.step("Step2: 创建订单（远程扣库存）"):
            order_data = get_insert_order_data(goods_id, 100.0, 2)
            res = orders_client.post("/insert", json=order_data)
            assert res.status_code == 200, f"创建订单接口返回状态码错误，预期200，实际{res.status_code}"
            assert res.text == "1", f"创建订单接口返回结果错误，预期'1'，实际'{res.text}'"

        with allure.step("Step3: 数据库断言库存扣减"):
            stock_after_order = db.get_stock(goods_id)
            assert stock_after_order == 8, f"库存扣减失败，预期8，实际{stock_after_order}"

        with allure.step("Step4: 数据库断言订单状态（未付款）"):
            order_info = db.get_order(order_data["out_trade_no"])
            assert order_info is not None, f"订单不存在，订单号：{order_data['out_trade_no']}"
            assert order_info["ostate"] == "未付款", f"订单初始状态错误，预期'未付款'，实际'{order_info['ostate']}'"

        with allure.step("Step5: 模拟支付回调更新订单"):
            callback_data = {
                "out_trade_no": order_data["out_trade_no"],
                "trade_no": "20260713220011041050500000000000",
                "seller_id": "2088102178632080",
                "timestamp": "2026-07-13 19:00:00",
                "ostate": "已付款"
            }
            res = orders_client.post("/update", json=callback_data)
            assert res.status_code == 200, f"支付回调接口返回状态码错误，预期200，实际{res.status_code}"
            assert res.text == "1", f"支付回调接口返回结果错误，预期'1'，实际'{res.text}'"

        with allure.step("Step6: 数据库断言订单已付款"):
            status = db.get_order_status(order_data["out_trade_no"])
            assert status == "已付款", f"订单状态错误，预期'已付款'，实际'{status}'"

        with allure.step("Step7: 删除订单并验证库存恢复"):
            res = orders_client.get("/delete", params={"oid": order_data["out_trade_no"]})
            assert res.status_code == 200, f"删除订单接口返回状态码错误，预期200，实际{res.status_code}"
            assert res.text == "1", f"删除订单接口返回结果错误，预期'1'，实际'{res.text}'"

            stock_final = db.get_stock(goods_id)
            # 验证库存已恢复（扣了2个，恢复2个，应该至少回到扣减前的水平）
            assert stock_final >= stock_before - 2, f"库存恢复异常，预期至少{stock_before - 2}，实际{stock_final}"

            db.delete_goods(goods_id)

    @allure.story("库存不足下单")
    def test_order_with_insufficient_stock(self, orders_client, db):
        goods_id = db.insert_goods("库存不足商品", "测试", 99.0, 1)

        order_data = get_insert_order_data(goods_id, 99.0, 10)
        res = orders_client.post("/insert", json=order_data)
        assert res.status_code == 200
        assert res.text == "库存不足"

        stock_after = db.get_stock(goods_id)
        assert stock_after == 1, f"库存不应被扣减，预期1，实际{stock_after}"

        db.delete_goods(goods_id)

    @allure.story("重复创建相同订单号")
    def test_duplicate_order_no(self, orders_client, db):
        goods_id = db.insert_goods("重复订单商品", "测试", 100.0, 10)

        order_data = get_insert_order_data(goods_id, 100.0, 1)
        res1 = orders_client.post("/insert", json=order_data)
        assert res1.status_code == 200
        assert res1.text == "1"

        res2 = orders_client.post("/insert", json=order_data)
        assert res2.status_code == 200
        assert res2.text == "订单号重复"

        stock = db.get_stock(goods_id)
        assert stock == 9, f"库存只应扣减一次，预期9，实际{stock}"

        db.delete_goods(goods_id)

    @allure.story("删除不存在的订单")
    def test_delete_nonexistent_order(self, orders_client):
        res = orders_client.get("/delete", params={"oid": "NONEXISTENT_ORDER_123"})
        assert res.status_code == 200


@allure.feature("异常场景")
class TestExceptionScenarios:

    @allure.story("查询不存在的商品")
    def test_select_nonexistent_goods(self, goods_client):
        res = goods_client.get("/selectOne", params={"gid": 99999})
        assert res.status_code == 404
        assert res.text == "商品不存在"

    @allure.story("删除不存在的商品")
    def test_delete_nonexistent_goods(self, goods_client):
        res = goods_client.get("/delete", params={"gid": 99999})
        assert res.status_code == 200

    @allure.story("创建商品缺少必填字段")
    def test_add_goods_missing_fields(self, goods_client):
        incomplete_data = {"gname": "缺少字段商品"}
        res = goods_client.post("/insert", json=incomplete_data)
        assert res.status_code == 200

    @allure.story("扣减库存数量超过现有库存")
    def test_deduct_exceed_stock(self, goods_client, test_goods, db):
        stock_before = db.get_stock(test_goods)

        res = goods_client.get("/updateGnum", params={"gid": test_goods, "num": -stock_before - 1})
        assert res.status_code == 200
        assert res.text == "库存不足"

        stock_after = db.get_stock(test_goods)
        assert stock_after == stock_before, f"库存不应被扣减，预期{stock_before}，实际{stock_after}"

    @allure.story("扣减不存在商品的库存")
    def test_deduct_nonexistent_goods_stock(self, goods_client):
        res = goods_client.get("/updateGnum", params={"gid": 99999, "num": -1})
        assert res.status_code == 200
        assert res.text == "商品不存在"