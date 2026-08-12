import random
import string


def generate_random_string(length=10):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def get_add_goods_data():
    return {
        "gname": f"测试商品_{generate_random_string()}",
        "gtype": "电子产品",
        "gprice": round(random.uniform(10.0, 1000.0), 2),
        "gnum": random.randint(1, 100),
        "gbackup": "测试数据"
    }


def get_update_goods_data(gid):
    return {
        "gid": gid,
        "gname": f"更新商品_{generate_random_string()}",
        "gtype": "日用品",
        "gprice": round(random.uniform(10.0, 1000.0), 2),
        "gnum": random.randint(1, 100),
        "gbackup": "更新后备注"
    }