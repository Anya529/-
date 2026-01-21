from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from trainer.models import Level, Task, TaskOption, UserProfile, BlockCommand


class Command(BaseCommand):
    help = 'Заполняет БД демонстрационными уровнями и заданиями'

    def handle(self, *args, **options):
        self.stdout.write('Начинаю заполнение БД...')

        # Очистка старых данных (опционально)
        Level.objects.all().delete()

        # Уровень 1: Графические операторы
        level1 = Level.objects.create(
            title='Графические операторы',
            description='Научись рисовать фигуры с помощью команд блочного программирования.',
            difficulty=1,
            order=1,
            icon='🎨'
        )

        # Задание 1: Рисование прямоугольника
        task1 = Task.objects.create(
            level=level1,
            text='Нарисуйте прямоугольник размером 100x50 пикселей. Используйте команды из правой панели.',
            task_type='block_programming',
            correct_answer='',  # Проверка будет по результату рисования
            points=30,
            hint='Прямоугольник имеет 4 стороны: две длинные (100 пикселей) и две короткие (50 пикселей).',
            explanation='Для рисования прямоугольника нужно опустить перо, нарисовать 4 стороны с поворотами на 90°, затем поднять перо.',
            order=1
        )

        # Создание команд для задания (добавим больше команд для разнообразия)
        commands_data = [
            # ('move', 'Переместиться в начало', 'move_to_start', {'x': 50, 'y': 50}, 1),
            # ('move', 'Вперед на 100 пикселей', 'move_forward', {'distance': 100}, 2),
            # ('move', 'Вперед на 50 пикселей', 'move_forward', {'distance': 50}, 3),
            # ('turn', 'Повернуть вправо на 90°', 'turn_right', {'angle': 90}, 4),
            # ('turn', 'Повернуть влево на 90°', 'turn_left', {'angle': 90}, 5),
            # ('draw', 'Опустить перо', 'pen_down', {}, 6),
            # ('draw', 'Поднять перо', 'pen_up', {}, 7),
            ('move', 'Переместиться в начало', 'move_to_start', {'x': 50, 'y': 50}, 1),
            ('move', 'Вперед на 50 пикселей', 'move_forward', {'distance': 100}, 2),
            ('turn', 'Повернуть вправо на 90°', 'turn_right', {'angle': 90}, 3),
            ('turn', 'Повернуть влево на 90°', 'turn_left', {'angle': 90}, 4),
            ('draw', 'Опустить перо', 'pen_down', {}, 5),
            ('draw', 'Поднять перо', 'pen_up', {}, 6),
        ]

        for cmd_type, cmd_text, cmd_code, params, order in commands_data:
            BlockCommand.objects.create(
                task=task1,
                command_type=cmd_type,
                command_text=cmd_text,
                command_code=cmd_code,
                parameters=params,
                order=order
            )

        

        # Уровень 3: Циклы
        level3 = Level.objects.create(
            title='Циклы (повторения)',
            description='Научись использовать циклы для повторения действий.',
            difficulty=2,
            order=3,
            icon='🔄'
        )

        Task.objects.create(
            level=level3,
            text='Что такое цикл в алгоритме?',
            task_type='choice',
            correct_answer='1',
            points=10,
            hint='Цикл - это повторение.',
            explanation='Цикл - это повторение одного или нескольких действий несколько раз.',
            order=1
        )
        task3_1 = Task.objects.latest('id')
        TaskOption.objects.create(task=task3_1, text='Повторение действий несколько раз', is_correct=True, order=1)
        TaskOption.objects.create(task=task3_1, text='Одно действие', is_correct=False, order=2)
        TaskOption.objects.create(task=task3_1, text='Условие', is_correct=False, order=3)

        Task.objects.create(
            level=level3,
            text='Сколько раз выполнится действие в цикле "Повтори 5 раз: прыгни"?',
            task_type='input',
            correct_answer='5',
            points=15,
            hint='Посчитай количество повторений.',
            explanation='Цикл выполнится 5 раз, поэтому ты прыгнешь 5 раз.',
            order=2
        )

        # Уровень 4: Двоичная система счисления
        level4 = Level.objects.create(
            title='Двоичная система счисления',
            description='Научись переводить числа в двоичную систему.',
            difficulty=3,
            order=4,
            icon='🔢'
        )

        Task.objects.create(
            level=level4,
            text='Переведи число 5 в двоичную систему счисления.',
            task_type='input',
            correct_answer='101',
            points=20,
            hint='5 = 4 + 1 = 2² + 2⁰',
            explanation='5 в двоичной системе = 101 (1×2² + 0×2¹ + 1×2⁰ = 4 + 0 + 1 = 5)',
            order=1
        )

        Task.objects.create(
            level=level4,
            text='Переведи число 10 в двоичную систему счисления.',
            task_type='input',
            correct_answer='1010',
            points=20,
            hint='10 = 8 + 2 = 2³ + 2¹',
            explanation='10 в двоичной системе = 1010 (1×2³ + 0×2² + 1×2¹ + 0×2⁰ = 8 + 0 + 2 + 0 = 10)',
            order=2
        )

        Task.objects.create(
            level=level4,
            text='Переведи число 25 в двоичную систему счисления.',
            task_type='input',
            correct_answer='11001',
            points=25,
            hint='25 = 16 + 8 + 1',
            explanation='25 в двоичной системе = 11001 (1×2⁴ + 1×2³ + 0×2² + 0×2¹ + 1×2⁰ = 16 + 8 + 0 + 0 + 1 = 25)',
            order=3
        )

        # Уровень 5: Восьмеричная система счисления
        level5 = Level.objects.create(
            title='Восьмеричная система счисления',
            description='Научись переводить числа в восьмеричную систему.',
            difficulty=3,
            order=5,
            icon='8️⃣'
        )

        Task.objects.create(
            level=level5,
            text='Переведи число 8 в восьмеричную систему счисления.',
            task_type='input',
            correct_answer='10',
            points=20,
            hint='8 в восьмеричной = 10 (1×8¹ + 0×8⁰)',
            explanation='8 в восьмеричной системе = 10',
            order=1
        )

        Task.objects.create(
            level=level5,
            text='Переведи число 64 в восьмеричную систему счисления.',
            task_type='input',
            correct_answer='100',
            points=20,
            hint='64 = 8²',
            explanation='64 в восьмеричной системе = 100 (1×8² + 0×8¹ + 0×8⁰ = 64)',
            order=2
        )

        # Уровень 6: Шестнадцатеричная система счисления
        level6 = Level.objects.create(
            title='Шестнадцатеричная система счисления',
            description='Научись переводить числа в шестнадцатеричную систему.',
            difficulty=4,
            order=6,
            icon='🔤'
        )

        Task.objects.create(
            level=level6,
            text='Переведи число 16 в шестнадцатеричную систему счисления.',
            task_type='input',
            correct_answer='10',
            points=20,
            hint='16 в шестнадцатеричной = 10 (1×16¹ + 0×16⁰)',
            explanation='16 в шестнадцатеричной системе = 10',
            order=1
        )

        Task.objects.create(
            level=level6,
            text='Переведи число 255 в шестнадцатеричную систему счисления.',
            task_type='input',
            correct_answer='FF',
            points=25,
            hint='255 = 15×16 + 15 = F×16 + F',
            explanation='255 в шестнадцатеричной системе = FF (15×16 + 15 = 240 + 15 = 255)',
            order=2
        )

        # Уровень 7: Логические операции
        level7 = Level.objects.create(
            title='Логические операции',
            description='Научись работать с логическими операциями И, ИЛИ, НЕ.',
            difficulty=3,
            order=7,
            icon='⚙️'
        )

        Task.objects.create(
            level=level7,
            text='Что такое логическая операция И (AND)?',
            task_type='choice',
            correct_answer='1',
            points=10,
            hint='И - это когда оба условия верны.',
            explanation='И (AND) - это операция, которая верна только если оба условия верны.',
            order=1
        )
        task7_1 = Task.objects.latest('id')
        TaskOption.objects.create(task=task7_1, text='Верна, если оба условия верны', is_correct=True, order=1)
        TaskOption.objects.create(task=task7_1, text='Верна, если одно из условий верно', is_correct=False, order=2)
        TaskOption.objects.create(task=task7_1, text='Всегда верна', is_correct=False, order=3)

        Task.objects.create(
            level=level7,
            text='Если A=истина и B=ложь, то A И B = ?',
            task_type='choice',
            correct_answer='2',
            points=15,
            hint='И верна только если оба условия верны.',
            explanation='A И B = ложь, потому что B=ложь. Для И нужны оба условия верны.',
            order=2
        )
        task7_2 = Task.objects.latest('id')
        TaskOption.objects.create(task=task7_2, text='Истина', is_correct=False, order=1)
        TaskOption.objects.create(task=task7_2, text='Ложь', is_correct=True, order=2)

        # Создание демо-пользователей
        if not User.objects.filter(username='demo_user1').exists():
            user1 = User.objects.create_user(
                username='demo_user1',
                email='demo1@example.com',
                password='demo123456'
            )
            profile1 = user1.profile
            profile1.total_score = 150
            profile1.save()
            self.stdout.write(self.style.SUCCESS(f'Создан пользователь: {user1.username}'))

        if not User.objects.filter(username='demo_user2').exists():
            user2 = User.objects.create_user(
                username='demo_user2',
                email='demo2@example.com',
                password='demo123456'
            )
            profile2 = user2.profile
            profile2.total_score = 200
            profile2.save()
            self.stdout.write(self.style.SUCCESS(f'Создан пользователь: {user2.username}'))

        if not User.objects.filter(username='demo_user3').exists():
            user3 = User.objects.create_user(
                username='demo_user3',
                email='demo3@example.com',
                password='demo123456'
            )
            profile3 = user3.profile
            profile3.total_score = 100
            profile3.save()
            self.stdout.write(self.style.SUCCESS(f'Создан пользователь: {user3.username}'))

        self.stdout.write(self.style.SUCCESS('БД успешно заполнена демонстрационными данными!'))
        self.stdout.write(self.style.SUCCESS('Создано 7 уровней с заданиями'))
        self.stdout.write(self.style.SUCCESS('Создано 3 демо-пользователя'))
