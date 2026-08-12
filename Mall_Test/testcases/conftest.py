import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from common.http_client import HttpClient
from common.db_helper import DBHelper
from config.settings import GOODS_BASE_URL, ORDERS_BASE_URL, DB_CONFIG
from common.logger import setup_logger

setup_logger()


@pytest.fixture(scope="session")
def goods_client():
    return HttpClient(GOODS_BASE_URL)


@pytest.fixture(scope="session")
def orders_client():
    return HttpClient(ORDERS_BASE_URL)


@pytest.fixture(scope="function")
def db():
    helper = DBHelper(DB_CONFIG)
    yield helper
    helper.close()


@pytest.fixture(scope="function")
def test_goods(db):
    goods_id = db.insert_goods("测试商品", "测试类型", 100.0, 10, "测试备注")
    yield goods_id
    db.delete_goods(goods_id)