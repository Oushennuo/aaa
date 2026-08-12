import allure
import pytest
from data.goods_data import get_add_goods_data, get_update_goods_data


@allure.feature("商品服务接口")
class TestGoods:

    @allure.story("新增商品")
    @pytest.mark.parametrize("gname, gtype, gprice, gnum", [
        ("电子产品-手机", "电子产品", 2999.0, 50),
        ("服装-T恤", "服装", 99.0, 200),
        ("食品-零食", "食品", 19.9, 500),
        ("图书-技术书籍", "图书", 69.0, 100),
    ], ids=["手机", "T恤", "零食", "技术书籍"])
    def test_add_goods(self, goods_client, db, gname, gtype, gprice, gnum):
        goods_data = {
            "gname": gname,
            "gtype": gtype,
            "gprice": gprice,
            "gnum": gnum
        }
        res = goods_client.post("/insert", json=goods_data)
        assert res.status_code == 200, f"新增商品失败，状态码：{res.status_code}"
        assert res.text == "1", f"新增商品返回结果错误：{res.text}"

    @allure.story("查询商品列表")
    def test_select_goods_list(self, goods_client):
        res = goods_client.get("/selectList")
        assert res.status_code == 200
        assert isinstance(res.json(), list)

    @allure.story("查询单个商品")
    def test_select_one_goods(self, goods_client, test_goods):
        res = goods_client.get("/selectOne", params={"gid": test_goods})
        assert res.status_code == 200
        assert res.json()["gid"] == test_goods

    @allure.story("更新商品")
    @pytest.mark.parametrize("update_fields", [
        {"gname": "更新后的商品名称"},
        {"gtype": "更新后的类型"},
        {"gprice": 199.0},
        {"gname": "完整更新名称", "gtype": "完整更新类型", "gprice": 299.0},
    ], ids=["仅更新名称", "仅更新类型", "仅更新价格", "完整更新"])
    def test_update_goods(self, goods_client, test_goods, update_fields):
        update_data = {"gid": test_goods}
        update_data.update(update_fields)
        res = goods_client.post("/update", json=update_data)
        assert res.status_code == 200, f"更新商品失败，状态码：{res.status_code}"
        assert res.text == "1", f"更新商品返回结果错误：{res.text}"

        goods_info = goods_client.get("/selectOne", params={"gid": test_goods}).json()
        for key, value in update_fields.items():
            assert goods_info[key] == value, f"字段{key}更新失败，预期{value}，实际{goods_info[key]}"

    @allure.story("删除商品")
    def test_delete_goods(self, goods_client, db):
        goods_id = db.insert_goods("待删除商品", "测试", 50.0, 5)

        res = goods_client.get("/delete", params={"gid": goods_id})
        assert res.status_code == 200
        assert res.text == "1"

        goods = db.get_goods(goods_id)
        assert goods is None

    @allure.story("扣减库存")
    @pytest.mark.parametrize("deduct_num", [1, 5, 10], ids=["扣减1件", "扣减5件", "扣减10件"])
    def test_deduct_stock(self, goods_client, test_goods, db, deduct_num):
        stock_before = db.get_stock(test_goods)
        assert stock_before >= deduct_num, f"库存不足，当前库存{stock_before}，需要扣减{deduct_num}"

        res = goods_client.get("/updateGnum", params={"gid": test_goods, "num": -deduct_num})
        assert res.status_code == 200
        assert res.text == "1"

        stock_after = db.get_stock(test_goods)
        assert stock_after == stock_before - deduct_num, f"库存扣减失败，预期{stock_before - deduct_num}，实际{stock_after}"

    @allure.story("恢复库存")
    @pytest.mark.parametrize("restore_num", [1, 5, 10], ids=["恢复1件", "恢复5件", "恢复10件"])
    def test_restore_stock(self, goods_client, test_goods, db, restore_num):
        stock_before = db.get_stock(test_goods)

        res = goods_client.get("/updateGnum", params={"gid": test_goods, "num": restore_num})
        assert res.status_code == 200
        assert res.text == "1"

        stock_after = db.get_stock(test_goods)
        assert stock_after == stock_before + restore_num, f"库存恢复失败，预期{stock_before + restore_num}，实际{stock_after}"