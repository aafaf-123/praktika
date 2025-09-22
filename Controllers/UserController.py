from Models.User import *
from bcrypt import hashpw, gensalt, checkpw


class UsersController:
    #Метод вывода всех записей таблицы Роли
    @classmethod
    def get(cls):
        return Users.select()

    @classmethod
    def show(cls, id):
        return Users.get_or_none(id)

    @classmethod
    def show_login(cls,login):
        return Users.get_or_none(Users.login==login)

    @classmethod
    def add(cls, login, password, role_id):
        Users.create(login=login,
                     password=password,
                     role_id=role_id)

    @classmethod
    def update(cls, id, **filds):
        for key, value in filds.items():
            Users.update({key: value}).where(Users.id == id).execute()

    @classmethod
    def delete(cls,id):
        Users.delete().where(Users.id == id).execute()

    @classmethod
    def registration(cls,login,password,role_id=1):
        hash_password = hashpw(password.encode('utf-8'),gensalt())
        Users.create(login=login,password=hash_password,role_id=role_id)

    #метод проверки логина и пароля - аунтификация
    @classmethod
    def auth(cls,login,password):
        #проверить логин
        if Users.get_or_none(Users.login == login) != None:
            hspassword = Users.get_or_none(Users.login == login).password

            # if Users.get_or_none(Users.login == login).password == password:
            if checkpw(password.encode('utf-8'),hspassword.encode('utf-8')):
                return True
        return False

if __name__ == '__main__':
    for row in UsersController.get():
        print(row.id, row.login, row.password, row.role_id)