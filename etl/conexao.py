import pymysql

def conectar_banco():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='',
        database='db_tact_educacao',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )