from flask import Flask, request, redirect, render_template
from flask_login import current_user, logout_user, login_user,
from Controllers.UserController import UserController


@application.route('/', methods=['POST', 'GET'])
def home():
    title = "Вход"
    message = ''

    # Проверка метода
    if request.method == 'POST':
        login = request.form.get('login')
        password = request.form.get('password')
        if UsersController.auth(login, password):
            # Создает сессию для пользователя который прошел аутентификацию
            user = UsersController.show_login(login)
            login_user(user)
            print(user)
            print(type(user.role_id))
            if current_user.role_id.id == 1:
                return redirect('/vhod')
            elif current_user.role_id.id == 2:
                return redirect('/vhod2')
        else:
            message = 'Не верный логин или пароль'
    return render_template('index.html',
                           title=title,
                           message=message
                           )


@application.route('/registracia', methods=['POST', 'GET'])
def registration_site():
    title = 'Регистрация'
    message = ''
    if request.method == 'POST':
        print('1223')
        login = request.form.get('login')
        password = request.form.get('password')
        password1 = request.form.get('password1')
        print('3333')
        if UsersController.registration(login, password):
            print('1233')
            user = UsersController.show_login(login)
            if password == password1:
                print("1243")
                UsersController.auth(login, password)
                login_user(user)
                return redirect('/vhod')
                # Получаем пользователя
            else:
                message = 'Пароли не совпадают'
        else:
            message = 'Ошибка авторизации после регистрации'
        # else:
        #     message = 'Такой логин уже существует'

    return render_template('registration.html', title=title, message=message)


if __name__ == "__main__":
    application.run(debug=True)