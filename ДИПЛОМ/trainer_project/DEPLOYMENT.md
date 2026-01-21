# 🚀 Развертывание проекта

## Локальное развертывание (Windows, Mac, Linux)

### Шаг 1: Подготовка окружения

```bash
# Убедитесь, что Python установлен
python --version

# Создайте виртуальное окружение (рекомендуется)
python -m venv venv

# Активируйте виртуальное окружение
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### Шаг 2: Установка зависимостей

```bash
pip install -r requirements.txt
```

### Шаг 3: Инициализация БД

```bash
# Создайте миграции
python manage.py makemigrations

# Примените миграции
python manage.py migrate
```

### Шаг 4: Создание администратора

```bash
python manage.py createsuperuser
```

Введите:
- Username: `admin`
- Email: `admin@example.com`
- Password: `admin123456`

### Шаг 5: Заполнение демо-данных

```bash
python manage.py seed_demo
```

### Шаг 6: Запуск сервера

```bash
python manage.py runserver
```

Откройте браузер: http://127.0.0.1:8000/

---

## Развертывание на Heroku

### Подготовка

1. Установите Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli

2. Создайте аккаунт на Heroku: https://www.heroku.com/

3. Войдите в Heroku:
```bash
heroku login
```

### Конфигурация для Heroku

1. Создайте файл `Procfile`:
```
web: gunicorn config.wsgi
```

2. Обновите `requirements.txt`:
```bash
pip install gunicorn whitenoise
pip freeze > requirements.txt
```

3. Обновите `config/settings.py`:
```python
# Добавьте в MIDDLEWARE
MIDDLEWARE = [
    'whitenoise.middleware.WhiteNoiseMiddleware',
    ...
]

# Измените DEBUG
DEBUG = False

# Добавьте ALLOWED_HOSTS
ALLOWED_HOSTS = ['your-app-name.herokuapp.com', 'localhost']

# Используйте PostgreSQL вместо SQLite
import dj_database_url
DATABASES = {
    'default': dj_database_url.config(
        default='sqlite:///db.sqlite3',
        conn_max_age=600
    )
}
```

### Развертывание

```bash
# Создайте приложение на Heroku
heroku create your-app-name

# Добавьте PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Примените миграции
heroku run python manage.py migrate

# Создайте суперпользователя
heroku run python manage.py createsuperuser

# Заполните демо-данные
heroku run python manage.py seed_demo

# Разверните приложение
git push heroku main
```

---

## Развертывание на PythonAnywhere

### Подготовка

1. Зарегистрируйтесь на https://www.pythonanywhere.com/

2. Загрузите файлы проекта

### Конфигурация

1. Создайте веб-приложение через веб-интерфейс

2. Установите зависимости:
```bash
pip install -r requirements.txt
```

3. Примените миграции:
```bash
python manage.py migrate
```

4. Создайте суперпользователя:
```bash
python manage.py createsuperuser
```

5. Заполните демо-данные:
```bash
python manage.py seed_demo
```

6. Обновите WSGI файл для указания на ваш проект

---

## Развертывание на DigitalOcean

### Подготовка

1. Создайте droplet с Ubuntu 20.04

2. Подключитесь по SSH:
```bash
ssh root@your_server_ip
```

### Установка зависимостей

```bash
# Обновите систему
apt update && apt upgrade -y

# Установите Python и pip
apt install python3 python3-pip python3-venv -y

# Установите PostgreSQL (опционально)
apt install postgresql postgresql-contrib -y

# Установите Nginx
apt install nginx -y

# Установите Gunicorn
pip3 install gunicorn
```

### Развертывание приложения

```bash
# Создайте директорию
mkdir /var/www/trainer
cd /var/www/trainer

# Загрузите проект (через git или SCP)
git clone your-repo-url .

# Создайте виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# Установите зависимости
pip install -r requirements.txt

# Примените миграции
python manage.py migrate

# Создайте суперпользователя
python manage.py createsuperuser

# Заполните демо-данные
python manage.py seed_demo

# Соберите статические файлы
python manage.py collectstatic --noinput
```

### Конфигурация Nginx

Создайте файл `/etc/nginx/sites-available/trainer`:

```nginx
server {
    listen 80;
    server_name your_domain.com;

    location /static/ {
        alias /var/www/trainer/static/;
    }

    location /media/ {
        alias /var/www/trainer/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Активируйте сайт:
```bash
ln -s /etc/nginx/sites-available/trainer /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

### Запуск Gunicorn

```bash
cd /var/www/trainer
gunicorn config.wsgi:application --bind 127.0.0.1:8000
```

---

## Развертывание с Docker

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DEBUG=False
      - SECRET_KEY=your-secret-key
    volumes:
      - ./db.sqlite3:/app/db.sqlite3
    command: >
      sh -c "python manage.py migrate &&
             python manage.py seed_demo &&
             gunicorn config.wsgi:application --bind 0.0.0.0:8000"
```

Запуск:
```bash
docker-compose up
```

---

## Переменные окружения

Создайте файл `.env`:

```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1,your-domain.com
DATABASE_URL=sqlite:///db.sqlite3
```

Обновите `config/settings.py`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

DEBUG = os.getenv('DEBUG', 'False') == 'True'
SECRET_KEY = os.getenv('SECRET_KEY')
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', 'localhost').split(',')
```

---

## Резервное копирование БД

### SQLite

```bash
# Создайте резервную копию
cp db.sqlite3 db.sqlite3.backup

# Восстановите из резервной копии
cp db.sqlite3.backup db.sqlite3
```

### PostgreSQL

```bash
# Создайте резервную копию
pg_dump -U username dbname > backup.sql

# Восстановите из резервной копии
psql -U username dbname < backup.sql
```

---

## Мониторинг и логирование

### Логирование в Django

Обновите `config/settings.py`:

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': '/var/log/django/error.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
```

### Мониторинг производительности

```bash
# Установите инструменты мониторинга
pip install django-debug-toolbar
pip install django-extensions
```

---

## Обновление проекта

```bash
# Получите последние изменения
git pull origin main

# Установите новые зависимости
pip install -r requirements.txt

# Примените новые миграции
python manage.py migrate

# Соберите статические файлы
python manage.py collectstatic --noinput

# Перезагрузите приложение
systemctl restart gunicorn
```

---

## Проверка здоровья приложения

```bash
# Проверьте конфигурацию
python manage.py check

# Запустите тесты
python manage.py test trainer

# Проверьте статические файлы
python manage.py collectstatic --dry-run
```

---

## Решение проблем при развертывании

### Проблема: "ModuleNotFoundError: No module named 'trainer'"

**Решение:** Убедитесь, что PYTHONPATH правильно установлен:
```bash
export PYTHONPATH=/path/to/project:$PYTHONPATH
```

### Проблема: "Static files not found"

**Решение:** Соберите статические файлы:
```bash
python manage.py collectstatic --noinput
```

### Проблема: "Database is locked"

**Решение:** Используйте PostgreSQL вместо SQLite для production

### Проблема: "Permission denied"

**Решение:** Проверьте права доступа:
```bash
chmod -R 755 /var/www/trainer
```

---

## Производственные рекомендации

✅ Используйте PostgreSQL вместо SQLite
✅ Установите DEBUG = False
✅ Используйте переменные окружения для чувствительных данных
✅ Настройте HTTPS/SSL
✅ Используйте Gunicorn или uWSGI
✅ Используйте Nginx как reverse proxy
✅ Настройте логирование
✅ Регулярно делайте резервные копии
✅ Используйте CDN для статических файлов
✅ Мониторьте производительность

---

**Готово к развертыванию!** 🚀
