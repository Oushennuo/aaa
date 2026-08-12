import os

ENV = os.getenv("TEST_ENV", "dev")

DEV_CONFIG = {
    "GOODS_BASE_URL": "http://localhost:8261",
    "ORDERS_BASE_URL": "http://localhost:8361",
    "DB_CONFIG": {
        "host": "localhost",
        "port": 3309,
        "user": "root",
        "password": "",
        "database": "shopping",
        "charset": "utf8"
    }
}

PROD_CONFIG = {
    "GOODS_BASE_URL": "http://prod-goods-server:8261",
    "ORDERS_BASE_URL": "http://prod-orders-server:8361",
    "DB_CONFIG": {
        "host": os.getenv("DB_HOST", "prod-mysql"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "test"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": "shopping",
        "charset": "utf8"
    }
}

CONFIG = DEV_CONFIG if ENV == "dev" else PROD_CONFIG

GOODS_BASE_URL = CONFIG["GOODS_BASE_URL"]
ORDERS_BASE_URL = CONFIG["ORDERS_BASE_URL"]
DB_CONFIG = CONFIG["DB_CONFIG"]

TIMEOUT = 10

LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"