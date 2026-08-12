import random
import string
import time


def generate_order_no():
    timestamp = str(int(time.time()))
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
    return f"ORD{timestamp}{random_str}"


def get_insert_order_data(goods_id, gprice, onum=1):
    return {
        "out_trade_no": generate_order_no(),
        "gid": goods_id,
        "subject": "测试订单",
        "total_amount": str(gprice * onum),
        "body": "测试订单描述",
        "gprice": gprice,
        "onum": onum,
        "ostate": "未付款"
    }