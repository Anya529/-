# 📚 Примеры использования

## Примеры заданий в системе

### Пример 1: Задание с выбором ответа

**Уровень:** Базовые алгоритмы
**Вопрос:** Что такое алгоритм?
**Тип:** choice

**Варианты ответов:**
- ✅ Четкая последовательность шагов для решения задачи
- ❌ Случайный набор команд
- ❌ Компьютерная программа

**Правильный ответ:** Четкая последовательность шагов для решения задачи
**Очки:** 10

---

### Пример 2: Задание с вводом числа

**Уровень:** Двоичная система счисления
**Вопрос:** Переведи число 25 в двоичную систему счисления
**Тип:** input

**Подсказка:** 25 = 16 + 8 + 1
**Правильный ответ:** 11001
**Объяснение:** 25 в двоичной системе = 11001 (1×2⁴ + 1×2³ + 0×2² + 0×2¹ + 1×2⁰ = 16 + 8 + 0 + 0 + 1 = 25)
**Очки:** 25

---

### Пример 3: Задание на логику

**Уровень:** Логические операции
**Вопрос:** Если A=истина и B=ложь, то A И B = ?
**Тип:** choice

**Варианты ответов:**
- ❌ Истина
- ✅ Ложь

**Объяснение:** A И B = ложь, потому что B=ложь. Для И нужны оба условия верны.
**Очки:** 15

---

## Использование через Django Shell

### Создание нового уровня

```python
from trainer.models import Level

level = Level.objects.create(
    title='Новый уровень',
    description='Описание нового уровня',
    difficulty=2,
    order=8,
    icon='🎯'
)
```

### Добавление задания

```python
from trainer.models import Task

task = Task.objects.create(
    level=level,
    text='Вопрос?',
    task_type='choice',
    correct_answer='1',
    points=20,
    hint='Подсказка',
    explanation='Объяснение',
    order=1
)
```

### Добавление вариантов ответа

```python
from trainer.models import TaskOption

TaskOption.objects.create(
    task=task,
    text='Правильный ответ',
    is_correct=True,
    order=1
)

TaskOption.objects.create(
    task=task,
    text='Неправильный ответ',
    is_correct=False,
    order=2
)
```

### Просмотр результатов пользователя

```python
from django.contrib.auth.models import User
from trainer.models import Result

user = User.objects.get(username='demo_user1')
results = Result.objects.filter(user=user)

for result in results:
    print(f"{result.level.title}: {result.score} очков")
```

### Получение рейтинга

```python
from django.contrib.auth.models import User
from django.db.models import Sum

rankings = User.objects.annotate(
    total_score=Sum('profile__total_score')
).order_by('-total_score')

for i, user in enumerate(rankings, 1):
    print(f"{i}. {user.username}: {user.total_score} очков")
```

---

## Примеры HTTP запросов

### Регистрация пользователя

```bash
curl -X POST http://127.0.0.1:8000/register/ \
  -d "username=newuser&email=user@example.com&password1=pass123456&password2=pass123456"
```

### Вход в систему

```bash
curl -X POST http://127.0.0.1:8000/login/ \
  -d "username=demo_user1&password=demo123456"
```

### Получение списка уровней

```bash
curl http://127.0.0.1:8000/levels/
```

### Отправка ответа на задание

```bash
curl -X POST http://127.0.0.1:8000/level/1/task/1/submit/ \
  -d "answer=11001&csrfmiddlewaretoken=TOKEN"
```

---

## Примеры тестирования

### Запуск всех тестов

```bash
python manage.py test trainer
```

### Запуск конкретного теста

```bash
python manage.py test trainer.tests.UserProfileModelTest.test_profile_creation
```

### Запуск тестов с подробным выводом

```bash
python manage.py test trainer --verbosity=2
```

### Запуск тестов с покрытием кода

```bash
pip install coverage
coverage run --source='trainer' manage.py test trainer
coverage report
```

---

## Примеры администрирования

### Добавление уровня через админ-панель

1. Перейдите на http://127.0.0.1:8000/admin/
2. Войдите с логином `admin` и паролем `admin123456`
3. Нажмите на "Уровни"
4. Нажмите "Добавить уровень"
5. Заполните форму:
   - Название: "Новый уровень"
   - Описание: "Описание"
   - Сложность: "Средне"
   - Порядок: "8"
   - Эмодзи-иконка: "🎯"
6. Нажмите "Сохранить"

### Добавление задания

1. В админ-панели нажмите на "Задания"
2. Нажмите "Добавить задание"
3. Выберите уровень
4. Заполните данные задания
5. Добавьте варианты ответов (если тип = choice)
6. Сохраните

### Просмотр статистики

1. В админ-панели нажмите на "Результаты"
2. Смотрите результаты пользователей по уровням

---

## Примеры кастомизации

### Изменение цветов интерфейса

Отредактируйте `trainer/templates/trainer/base.html`:

```css
:root {
    --primary: #6366f1;      /* Основной цвет */
    --secondary: #ec4899;    /* Вторичный цвет */
    --success: #10b981;      /* Цвет успеха */
    --warning: #f59e0b;      /* Цвет предупреждения */
    --danger: #ef4444;       /* Цвет опасности */
}
```

### Добавление нового типа задания

1. Отредактируйте `trainer/models.py` - добавьте новый тип в `TASK_TYPE_CHOICES`
2. Отредактируйте `trainer/templates/trainer/level_detail.html` - добавьте новый шаблон
3. Отредактируйте `trainer/views.py` - добавьте логику проверки

### Изменение количества очков

Отредактируйте `trainer/models.py` в модели `Task`:

```python
points = models.IntegerField(
    default=10,  # Измените это значение
    validators=[MinValueValidator(1), MaxValueValidator(100)],
    verbose_name='Очки за выполнение'
)
```

---

## Примеры расширения функциональности

### Добавление системы достижений

```python
# trainer/models.py
class Achievement(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50)
    requirement_score = models.IntegerField()
    
    def __str__(self):
        return self.title

class UserAchievement(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)
    earned_at = models.DateTimeField(auto_now_add=True)
```

### Добавление системы комментариев

```python
# trainer/models.py
class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    task = models.ForeignKey(Task, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
```

### Добавление уведомлений

```python
# trainer/models.py
class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
```

---

## Полезные команды

### Экспорт данных

```bash
# Экспорт в JSON
python manage.py dumpdata trainer > data.json

# Импорт из JSON
python manage.py loaddata data.json
```

### Создание резервной копии БД

```bash
# Windows
copy db.sqlite3 db.sqlite3.backup

# Linux/Mac
cp db.sqlite3 db.sqlite3.backup
```

### Очистка БД

```bash
python manage.py flush
```

---

**Удачи в разработке!** 🚀
