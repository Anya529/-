# 📁 Структура проекта Тренажёра по информатике

## Основные директории

```
trainer_project/
│
├── config/                          # Конфигурация Django проекта
│   ├── __init__.py
│   ├── settings.py                 # Главные настройки (БД, приложения, язык)
│   ├── urls.py                     # Главные маршруты проекта
│   ├── asgi.py
│   └── wsgi.py
│
├── trainer/                         # Основное приложение тренажёра
│   │
│   ├── models.py                   # Модели БД:
│   │                               # - UserProfile (профиль ученика)
│   │                               # - Level (уровень обучения)
│   │                               # - Task (задание)
│   │                               # - TaskOption (вариант ответа)
│   │                               # - Result (результат прохождения)
│   │
│   ├── views.py                    # Представления (логика приложения):
│   │                               # - home() - главная страница
│   │                               # - register() - регистрация
│   │                               # - login_view() - вход
│   │                               # - levels() - список уровней
│   │                               # - level_detail() - прохождение уровня
│   │                               # - submit_answer() - проверка ответа
│   │                               # - rating() - глобальный рейтинг
│   │
│   ├── forms.py                    # Формы:
│   │                               # - RegisterForm (регистрация)
│   │                               # - LoginForm (вход)
│   │
│   ├── admin.py                    # Админ-панель Django:
│   │                               # - UserProfileAdmin
│   │                               # - LevelAdmin
│   │                               # - TaskAdmin
│   │                               # - TaskOptionAdmin
│   │                               # - ResultAdmin
│   │
│   ├── urls.py                     # Маршруты приложения
│   │
│   ├── tests.py                    # Тесты (21 тест):
│   │                               # - Тесты моделей
│   │                               # - Тесты аутентификации
│   │                               # - Тесты прохождения уровней
│   │                               # - Тесты рейтинга
│   │
│   ├── signals.py                  # Сигналы Django:
│   │                               # - Автоматическое создание профиля
│   │
│   ├── apps.py                     # Конфигурация приложения
│   │
│   ├── migrations/                 # Миграции БД
│   │   └── 0001_initial.py
│   │
│   ├── management/                 # Кастомные команды Django
│   │   └── commands/
│   │       └── seed_demo.py        # Команда заполнения БД демо-данными
│   │
│   └── templates/trainer/          # HTML шаблоны
│       ├── base.html               # Базовый шаблон (навигация, стили)
│       ├── landing.html            # Главная страница (для неавторизованных)
│       ├── register.html           # Форма регистрации
│       ├── login.html              # Форма входа
│       ├── home.html               # Домашняя страница (для авторизованных)
│       ├── levels.html             # Список всех уровней
│       ├── level_detail.html       # Прохождение уровня (интерактивное)
│       ├── level_complete.html     # Результаты после уровня
│       ├── profile.html            # Личный кабинет ученика
│       └── rating.html             # Глобальный рейтинг
│
├── db.sqlite3                      # База данных SQLite (создается автоматически)
│
├── manage.py                       # Главный скрипт управления Django
│
├── requirements.txt                # Зависимости проекта
│
├── README.md                       # Полная документация
│
├── QUICK_START.md                  # Быстрый старт за 5 минут
│
└── PROJECT_STRUCTURE.md            # Этот файл
```

## Модели БД

### UserProfile
```python
- user (OneToOneField) - связь с User
- avatar (ImageField) - аватар пользователя
- total_score (IntegerField) - общий счёт
- current_level (IntegerField) - текущий уровень
- created_at (DateTimeField) - дата создания
- updated_at (DateTimeField) - дата обновления
```

### Level
```python
- title (CharField) - название уровня
- description (TextField) - описание
- difficulty (IntegerField) - сложность (1-5)
- order (IntegerField) - порядок
- icon (CharField) - эмодзи-иконка
- created_at (DateTimeField) - дата создания
```

### Task
```python
- level (ForeignKey) - уровень
- text (TextField) - текст задания
- task_type (CharField) - тип (choice, input, convert_base, logic_chain, error_find)
- correct_answer (CharField) - правильный ответ
- points (IntegerField) - очки за выполнение
- hint (TextField) - подсказка
- explanation (TextField) - объяснение решения
- order (IntegerField) - порядок в уровне
```

### TaskOption
```python
- task (ForeignKey) - задание
- text (CharField) - текст варианта
- is_correct (BooleanField) - правильный ли ответ
- order (IntegerField) - порядок
```

### Result
```python
- user (ForeignKey) - пользователь
- level (ForeignKey) - уровень
- score (IntegerField) - полученные очки
- completed_at (DateTimeField) - дата прохождения
- is_completed (BooleanField) - завершено ли
```

## Маршруты (URLs)

| URL | Представление | Описание |
|-----|---------------|---------|
| `/` | home() | Главная страница |
| `/register/` | register() | Регистрация |
| `/login/` | login_view() | Вход |
| `/logout/` | logout_view() | Выход |
| `/profile/` | profile() | Личный кабинет |
| `/levels/` | levels() | Список уровней |
| `/level/<id>/` | level_detail() | Прохождение уровня |
| `/level/<id>/task/<id>/submit/` | submit_answer() | Проверка ответа |
| `/level/<id>/complete/` | level_complete() | Результаты |
| `/rating/` | rating() | Рейтинг |
| `/admin/` | Django admin | Админ-панель |

## Уровни обучения

1. **Базовые алгоритмы** 🤖
   - Введение в понятие алгоритма
   - 3 задания

2. **Ветвления (условия)** 🌳
   - Условные операторы "если-то"
   - 2 задания

3. **Циклы (повторения)** 🔄
   - Повторение действий
   - 2 задания

4. **Двоичная система счисления** 🔢
   - Перевод чисел в двоичную систему
   - 3 задания

5. **Восьмеричная система счисления** 8️⃣
   - Перевод чисел в восьмеричную систему
   - 2 задания

6. **Шестнадцатеричная система счисления** 🔤
   - Перевод чисел в шестнадцатеричную систему
   - 2 задания

7. **Логические операции** ⚙️
   - Операции И, ИЛИ, НЕ
   - 2 задания

## Типы заданий

- **choice** - Выбор ответа из вариантов
- **input** - Ввод числа или текста
- **convert_base** - Конвертер систем счисления
- **logic_chain** - Логическая цепочка
- **error_find** - Поиск ошибки в коде

## Технологический стек

### Backend
- **Django 4.2.11** - веб-фреймворк
- **SQLite** - база данных
- **Python 3.8+** - язык программирования

### Frontend
- **HTML5** - структура
- **CSS3** - стили
- **Bootstrap 5** - фреймворк для верстки
- **JavaScript** - интерактивность
- **Font Awesome 6.4** - иконки

### Дополнительно
- **Pillow** - обработка изображений
- **django-crispy-forms** - красивые формы
- **crispy-bootstrap5** - интеграция Bootstrap

## Ключевые особенности

✅ **Полностью готовый проект** - запускается "из коробки"
✅ **Демо-данные** - 7 уровней с заданиями
✅ **Тесты** - 21 тест для проверки функциональности
✅ **Админ-панель** - удобное управление контентом
✅ **Современный UI** - яркий и дружелюбный интерфейс
✅ **Рейтинг** - глобальная таблица лидеров
✅ **Система очков** - геймификация обучения
✅ **Подсказки** - помощь при решении заданий

## Команды управления

```bash
# Создание миграций
python manage.py makemigrations

# Применение миграций
python manage.py migrate

# Создание суперпользователя
python manage.py createsuperuser

# Заполнение демо-данных
python manage.py seed_demo

# Запуск сервера
python manage.py runserver

# Запуск тестов
python manage.py test trainer

# Интерактивная оболочка
python manage.py shell

# Сбор статических файлов
python manage.py collectstatic
```

## Безопасность

- ✅ CSRF защита
- ✅ SQL injection защита (ORM)
- ✅ XSS защита (шаблоны Django)
- ✅ Хеширование паролей
- ✅ Аутентификация пользователей

## Производительность

- ✅ Кэширование запросов
- ✅ Оптимизированные SQL запросы
- ✅ Минимизированный CSS/JS
- ✅ Статические файлы через CDN

---

**Проект готов к использованию в образовательных целях!** 🎓
