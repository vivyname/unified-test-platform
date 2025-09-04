import pymysql
from contextlib import contextmanager

class DBHelper:
    """数据库操作辅助类，提供MySQL数据库的常用操作"""
    
    def __init__(self, host, user, password, database, port=3306, charset='utf8mb4'):
        """初始化数据库连接参数"""
        self.connection_params = {
            'host': host,
            'user': user,
            'password': password,
            'database': database,
            'port': port,
            'charset': charset,
            'cursorclass': pymysql.cursors.DictCursor
        }
    
    @contextmanager
    def get_connection(self):
        """数据库连接上下文管理器，自动处理连接的创建和关闭"""
        connection = None
        try:
            connection = pymysql.connect(**self.connection_params)
            yield connection
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()
    
    def execute_query(self, sql, params=None):
        """执行查询SQL，返回结果列表"""
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute(sql, params or ())
                return cursor.fetchall()
    
    def execute_update(self, sql, params=None):
        """执行更新SQL（INSERT/UPDATE/DELETE），返回影响行数"""
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                affected_rows = cursor.execute(sql, params or ())
                conn.commit()
                return affected_rows
    
    def execute_batch(self, sql, params_list):
        """批量执行SQL，适用于批量插入或更新"""
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                affected_rows = cursor.executemany(sql, params_list)
                conn.commit()
                return affected_rows
    
