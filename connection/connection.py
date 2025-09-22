from peewee import *
#функция подключения к БД
def connect():
    mysql_db = MySQLDatabase('AbaE1234_TP',
                             user='AbaE1234_AbaE1',
                             password='111111',
                             host='10.11.13.118',
                             port=3306)
    return mysql_db

if __name__ == "__main__":
    print(connect().connect())