import pymysql

class DBHelper:
    def __init__(self, host, user, password, database, port=3306):
        self.connection = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
            cursorclass=pymysql.cursors.DictCursor
        )

    def execute_query(self, sql):
        """执行查询SQL，返回结果"""
        with self.connection.cursor() as cursor:
            cursor.execute(sql)
            return cursor.fetchall()

    def execute_update(self, sql):
        """执行更新（增、删、改）SQL，返回影响行数"""
        with self.connection.cursor() as cursor:
            affected_rows = cursor.execute(sql)
            self.connection.commit()
            return affected_rows

    def close(self):
        """关闭数据库连接"""
        self.connection.close()