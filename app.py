from flask import Flask, render_template, request
import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Лабораторная работа №4 - Flask + Nginx</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background-color: #f0f0f0; }
            .container { max-width: 800px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
            h1 { color: #333; border-bottom: 2px solid #4CAF50; padding-bottom: 10px; }
            .info { background-color: #e8f5e9; padding: 15px; border-radius: 5px; margin: 20px 0; }
            .nav { margin: 20px 0; }
            .nav a { display: inline-block; margin-right: 15px; padding: 10px 15px; background-color: #4CAF50; color: white; text-decoration: none; border-radius: 5px; }
            .footer { margin-top: 30px; font-size: 0.9em; color: #666; text-align: center; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Лабораторная работа №4: Flask + Nginx + Gunicorn</h1>
            
            <div class="info">
                <p><strong>Студент:</strong> Ваше Имя</p>
                <p><strong>Группа:</strong> Ваша группа</p>
                <p><strong>Дата:</strong> ''' + datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S") + '''</p>
                <p><strong>Сервер:</strong> Ubuntu 20.04 + Nginx + Gunicorn</p>
            </div>
            
            <div class="nav">
                <a href="/">Главная</a>
                <a href="/about">О проекте</a>
                <a href="/info">Информация</a>
                <a href="/status">Статус</a>
            </div>
            
            <h2>Добро пожаловать на тестовый сервер!</h2>
            <p>Это Flask-приложение развернуто в рамках лабораторной работы по настройке веб-сервера.</p>
            
            <h3>Технологии:</h3>
            <ul>
                <li>Flask (веб-фреймворк на Python)</li>
                <li>Gunicorn (WSGI сервер)</li>
                <li>Nginx (обратный прокси и веб-сервер)</li>
                <li>Systemd (управление службами)</li>
                <li>UFW (фаервол)</li>
            </ul>
            
            <div class="footer">
                <p>© 2024 Учебный проект. Все права защищены.</p>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/about')
def about():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>О проекте - Лабораторная №4</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background-color: #f0f0f0; }
            .container { max-width: 800px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
            h1 { color: #333; border-bottom: 2px solid #2196F3; padding-bottom: 10px; }
            .back { margin-top: 20px; }
            .back a { color: #2196F3; text-decoration: none; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>О проекте</h1>
            <p>Этот проект создан для лабораторной работы №4 по дисциплине "Основы веб-технологий" или аналогичной.</p>
            
            <h2>Цели работы:</h2>
            <ol>
                <li>Установка и настройка веб-сервера Nginx</li>
                <li>Развертывание Flask-приложения</li>
                <li>Настройка Gunicorn как WSGI-сервера</li>
                <li>Настройка systemd для управления службами</li>
                <li>Конфигурация фаервола UFW</li>
                <li>Работа с nftables</li>
            </ol>
            
            <h2>Функциональность:</h2>
            <ul>
                <li>Создание веб-сервера на Flask</li>
                <li>Проксирование через Nginx</li>
                <li>Управление доступом через фаервол</li>
                <li>Автозапуск служб</li>
            </ul>
            
            <div class="back">
                <a href="/">← Вернуться на главную</a>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/info')
def info():
    return f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Информация о сервере</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; background-color: #f0f0f0; }}
            .container {{ max-width: 800px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }}
            h1 {{ color: #333; border-bottom: 2px solid #FF9800; padding-bottom: 10px; }}
            .server-info {{ background-color: #fff3e0; padding: 15px; border-radius: 5px; margin: 20px 0; }}
            .back {{ margin-top: 20px; }}
            .back a {{ color: #FF9800; text-decoration: none; }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Информация о сервере</h1>
            
            <div class="server-info">
                <p><strong>Время на сервере:</strong> {datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")}</p>
                <p><strong>Запрос от IP:</strong> {request.remote_addr}</p>
                <p><strong>User-Agent:</strong> {request.user_agent}</p>
                <p><strong>Путь запроса:</strong> {request.path}</p>
            </div>
            
            <h2>Конфигурация:</h2>
            <ul>
                <li>Порт Flask: 5000 (внутренний)</li>
                <li>Порт Nginx: 80 (внешний)</li>
                <li>Сокет Gunicorn: gunicorn.sock</li>
                <li>Пользователь: student</li>
            </ul>
            
            <div class="back">
                <a href="/">← Вернуться на главную</a>
            </div>
        </div>
    </body>
    </html>
    '''

@app.route('/status')
def status():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Статус сервера</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; background-color: #f0f0f0; }
            .container { max-width: 800px; margin: 0 auto; background-color: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
            h1 { color: #333; border-bottom: 2px solid #9C27B0; padding-bottom: 10px; }
            .status { background-color: #f3e5f5; padding: 15px; border-radius: 5px; margin: 20px 0; }
            .status-item { margin: 10px 0; padding: 8px; border-left: 4px solid #9C27B0; }
            .ok { color: #4CAF50; }
            .back { margin-top: 20px; }
            .back a { color: #9C27B0; text-decoration: none; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>Статус сервера</h1>
            
            <div class="status">
                <div class="status-item">
                    <strong>Flask приложение:</strong> <span class="ok">✓ Работает</span>
                </div>
                <div class="status-item">
                    <strong>Сервер Nginx:</strong> <span class="ok">✓ Работает</span>
                </div>
                <div class="status-item">
                    <strong>Служба Gunicorn:</strong> <span class="ok">✓ Активна</span>
                </div>
                <div class="status-item">
                    <strong>Фаервол UFW:</strong> <span class="ok">✓ Включен</span>
                </div>
            </div>
            
            <p>Все службы работают корректно. Сервер готов к работе.</p>
            
            <h2>Проверка:</h2>
            <p>Вы можете проверить работу служб командами:</p>
            <code>
                sudo systemctl status nginx<br>
                sudo systemctl status webapp
            </code>
            
            <div class="back">
                <a href="/">← Вернуться на главную</a>
            </div>
        </div>
    </body>
    </html>
    '''

if __name__ == '__main__':
    app.run(debug=True)
