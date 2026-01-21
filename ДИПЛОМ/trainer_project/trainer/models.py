from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator


class UserProfile(models.Model):
    """Профиль пользователя с прогрессом и очками"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    total_score = models.IntegerField(default=0)
    current_level = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-total_score']
        verbose_name = 'Профиль пользователя'
        verbose_name_plural = 'Профили пользователей'

    def __str__(self):
        return f"{self.user.username} - {self.total_score} очков"


class Level(models.Model):
    """Уровень (урок) тренажёра"""
    DIFFICULTY_CHOICES = [
        (1, 'Очень легко'),
        (2, 'Легко'),
        (3, 'Средне'),
        (4, 'Сложно'),
        (5, 'Очень сложно'),
    ]

    title = models.CharField(max_length=200, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    difficulty = models.IntegerField(
        choices=DIFFICULTY_CHOICES,
        default=1,
        verbose_name='Сложность'
    )
    order = models.IntegerField(default=1, verbose_name='Порядок')
    icon = models.CharField(
        max_length=50,
        default='🎯',
        verbose_name='Эмодзи-иконка'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']
        verbose_name = 'Уровень'
        verbose_name_plural = 'Уровни'

    def __str__(self):
        return f"Уровень {self.order}: {self.title}"


class Task(models.Model):
    """Задание в уровне"""
    TASK_TYPE_CHOICES = [
        ('choice', 'Выбор ответа'),
        ('input', 'Ввод числа/текста'),
        ('convert_base', 'Конвертер систем счисления'),
        ('logic_chain', 'Логическая цепочка'),
        ('error_find', 'Найти ошибку'),
        ('block_programming', 'Блочное программирование'),
    ]

    level = models.ForeignKey(Level, on_delete=models.CASCADE, related_name='tasks', verbose_name='Уровень')
    text = models.TextField(verbose_name='Текст задания')
    task_type = models.CharField(
        max_length=20,
        choices=TASK_TYPE_CHOICES,
        default='choice',
        verbose_name='Тип задания'
    )
    correct_answer = models.CharField(max_length=500, verbose_name='Правильный ответ')
    points = models.IntegerField(
        default=10,
        validators=[MinValueValidator(1), MaxValueValidator(100)],
        verbose_name='Очки за выполнение'
    )
    hint = models.TextField(blank=True, verbose_name='Подсказка')
    explanation = models.TextField(blank=True, verbose_name='Объяснение решения')
    order = models.IntegerField(default=1, verbose_name='Порядок в уровне')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['level', 'order']
        verbose_name = 'Задание'
        verbose_name_plural = 'Задания'

    def __str__(self):
        return f"{self.level.title} - Задание {self.order}"


class TaskOption(models.Model):
    """Вариант ответа для задания с выбором"""
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='options', verbose_name='Задание')
    text = models.CharField(max_length=500, verbose_name='Текст варианта')
    is_correct = models.BooleanField(default=False, verbose_name='Правильный ответ?')
    order = models.IntegerField(default=1, verbose_name='Порядок')

    class Meta:
        ordering = ['task', 'order']
        verbose_name = 'Вариант ответа'
        verbose_name_plural = 'Варианты ответов'

    def __str__(self):
        return f"{self.task} - {self.text[:50]}"


class Result(models.Model):
    """Результат прохождения уровня пользователем"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='results', verbose_name='Пользователь')
    level = models.ForeignKey(Level, on_delete=models.CASCADE, related_name='results', verbose_name='Уровень')
    score = models.IntegerField(default=0, verbose_name='Полученные очки')
    completed_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата прохождения')
    is_completed = models.BooleanField(default=False, verbose_name='Завершено?')

    class Meta:
        ordering = ['-completed_at']
        unique_together = ['user', 'level']
        verbose_name = 'Результат'
        verbose_name_plural = 'Результаты'

    def __str__(self):
        return f"{self.user.username} - {self.level.title} ({self.score} очков)"


class BlockCommand(models.Model):
    """Команда для блочного программирования"""
    COMMAND_TYPES = [
        ('move', 'Движение'),
        ('draw', 'Рисование'),
        ('turn', 'Поворот'),
        ('color', 'Цвет'),
        ('repeat', 'Повторение'),
    ]
    
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='block_commands', verbose_name='Задание')
    command_type = models.CharField(max_length=20, choices=COMMAND_TYPES, verbose_name='Тип команды')
    command_text = models.CharField(max_length=100, verbose_name='Текст команды')
    command_code = models.CharField(max_length=50, verbose_name='Код команды')
    parameters = models.JSONField(default=dict, blank=True, verbose_name='Параметры команды')
    order = models.IntegerField(default=1, verbose_name='Порядок в списке')
    is_available = models.BooleanField(default=True, verbose_name='Доступна для выбора')
    
    class Meta:
        ordering = ['task', 'order']
        verbose_name = 'Команда блочного программирования'
        verbose_name_plural = 'Команды блочного программирования'
    
    def __str__(self):
        return f"{self.command_text} ({self.command_code})"
