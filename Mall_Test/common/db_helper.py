import pymysql
import logging

logger = logging.getLogger(__name__)


class DBHelper:

    def __init__(self, config):
        self.conn = pymysql.connect(**config)
        self.conn.autocommit(True)
        logger.info(f"Database connected: {config.get('host')}:{config.get('port')}/{config.get('database')}")

    def get_stock(self, goods_id):
        sql = "SELECT gnum FROM goods WHERE gid = %s"
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql, (goods_id,))
            result = cursor.fetchone()
            return result[0] if result else None
        finally:
            cursor.close()

    def get_order_status(self, order_id):
        sql = "SELECT ostate FROM orders WHERE out_trade_no = %s"
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql, (order_id,))
            result = cursor.fetchone()
            return result[0] if result else None
        finally:
            cursor.close()

    def get_order(self, order_id):
        sql = "SELECT * FROM orders WHERE out_trade_no = %s"
        cursor = self.conn.cursor(pymysql.cursors.DictCursor)
        try:
            cursor.execute(sql, (order_id,))
            return cursor.fetchone()
        finally:
            cursor.close()

    def get_goods(self, goods_id):
        sql = "SELECT * FROM goods WHERE gid = %s"
        cursor = self.conn.cursor(pymysql.cursors.DictCursor)
        try:
            cursor.execute(sql, (goods_id,))
            return cursor.fetchone()
        finally:
            cursor.close()

    def insert_goods(self, gname, gtype, gprice, gnum, gbackup=""):
        sql = "INSERT INTO goods (gname, gtype, gprice, gnum, gbackup) VALUES (%s, %s, %s, %s, %s)"
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql, (gname, gtype, gprice, gnum, gbackup))
            return cursor.lastrowid
        finally:
            cursor.close()

    def delete_goods(self, goods_id):
        sql = "DELETE FROM goods WHERE gid = %s"
        cursor = self.conn.cursor()
        try:
            cursor.execute(sql, (goods_id,))
            return cursor.rowcount
        finally:
            cursor.close()

    def close(self):
        self.conn.close()
        logger.info("Database connection closed")