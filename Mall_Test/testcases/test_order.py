import allure
import pytest
from data.order_data import get_insert_order_data


@allure.feature("订单服务接口")
class TestOrder:

    @allure.story("创建订单")
    @pytest.mark.parametrize("gprice, onum", [
        (100.0, 1),
        (200.0, 2),
        (50.0, 5),
        (999.0, 10),
    ], ids=["单价100买1件", "单价200买2件", "单价50买5件", "单价999买10件"])
    def test_create_order(self, orders_client, goods_client, db, gprice, onum):
        goods_id = db.insert_goods("订单测试商品", "测试", gprice, onum + 5)

        stock_before = db.get_stock(goods_id)
        order_data = get_insert_order_data(goods_id, gprice, onum)

        res = orders_client.post("/insert", json=order_data)
        assert res.status_code == 200, f"创建订单失败，状态码：{res.status_code}"
        assert res.text == "1", f"创建订单返回结果错误：{res.text}"

        stock_after = db.get_stock(goods_id)
        assert stock_after == stock_before - onum, f"库存扣减失败，预期{stock_before - onum}，实际{stock_after}"

        order_info = db.get_order(order_data["out_trade_no"])
        assert order_info is not None, f"订单不存在，订单号：{order_data['out_trade_no']}"
        assert order_info["ostate"] == "未付款", f"订单状态错误，预期'未付款'，实际'{order_info['ostate']}'"

        db.delete_goods(goods_id)

    @allure.story("查询订单")
    def test_select_order(self, orders_client, db):
        goods_id = db.insert_goods("查询订单商品", "测试", 50.0, 5)
        order_data = get_insert_order_data(goods_id, 50.0, 1)
        orders_client.post("/insert", json=order_data)

        res = orders_client.get("/selectOne", params={"oid": order_data["out_trade_no"]})
        assert res.status_code == 200
        assert res.json()["out_trade_no"] == order_data["out_trade_no"]

        db.delete_goods(goods_id)

    @allure.story("订单列表")
    def test_order_list(self, orders_client):
        res = orders_client.get("/selectList")
        assert res.status_code == 200
        assert isinstance(res.json(), list)

    @allure.story("删除订单")
    @pytest.mark.parametrize("onum", [1, 3, 5], ids=["删除1件订单", "删除3件订单", "删除5件订单"])
    def test_delete_order(self, orders_client, db, onum):
        goods_id = db.insert_goods("删除订单商品", "测试", 80.0, onum + 5)
        order_data = get_insert_order_data(goods_id, 80.0, onum)
        orders_client.post("/insert", json=order_data)

        stock_before_delete = db.get_stock(goods_id)

        res = orders_client.get("/delete", params={"oid": order_data["out_trade_no"]})
        assert res.status_code == 200, f"删除订单失败，状态码：{res.status_code}"
        assert res.text == "1", f"删除订单返回结果错误：{res.text}"

        order_info = db.get_order(order_data["out_trade_no"])
        assert order_info is None, f"订单未被删除，订单号：{order_data['out_trade_no']}"

        stock_after_delete = db.get_stock(goods_id)
        assert stock_after_delete == stock_before_delete + onum, f"库存恢复失败，预期{stock_before_delete + onum}，实际{stock_after_delete}"

        db.delete_goods(goods_id)

    @allure.story("更新订单")
    @pytest.mark.parametrize("ostate", ["已付款", "已取消", "已发货"], ids=["更新为已付款", "更新为已取消", "更新为已发货"])
    def test_update_order(self, orders_client, db, ostate):
        goods_id = db.insert_goods("更新订单商品", "测试", 60.0, 5)
        order_data = get_insert_order_data(goods_id, 60.0, 1)
        orders_client.post("/insert", json=order_data)

        update_data = {
            "out_trade_no": order_data["out_trade_no"],
            "ostate": ostate
        }
        res = orders_client.post("/update", json=update_data)
        assert res.status_code == 200, f"更新订单失败，状态码：{res.status_code}"
        assert res.text == "1", f"更新订单返回结果错误：{res.text}"

        order_info = db.get_order(order_data["out_trade_no"])
        assert order_info["ostate"] == ostate, f"订单状态更新失败，预期'{ostate}'，实际'{order_info['ostate']}'"

        db.delete_goods(goods_id)