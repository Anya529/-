from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from .models import UserProfile, Level, Task, TaskOption, Result


class UserProfileModelTest(TestCase):
    """Тесты модели UserProfile"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.profile = self.user.profile
        self.profile.total_score = 100
        self.profile.current_level = 2
        self.profile.save()
    
    def test_profile_creation(self):
        """Тест создания профиля"""
        self.assertEqual(self.profile.user.username, 'testuser')
        self.assertEqual(self.profile.total_score, 100)
        self.assertEqual(self.profile.current_level, 2)
    
    def test_profile_str(self):
        """Тест строкового представления профиля"""
        self.assertEqual(str(self.profile), 'testuser - 100 очков')


class LevelModelTest(TestCase):
    """Тесты модели Level"""
    
    def setUp(self):
        self.level = Level.objects.create(
            title='Тестовый уровень',
            description='Описание тестового уровня',
            difficulty=2,
            order=1,
            icon='🎯'
        )
    
    def test_level_creation(self):
        """Тест создания уровня"""
        self.assertEqual(self.level.title, 'Тестовый уровень')
        self.assertEqual(self.level.difficulty, 2)
        self.assertEqual(self.level.order, 1)
    
    def test_level_str(self):
        """Тест строкового представления уровня"""
        self.assertEqual(str(self.level), 'Уровень 1: Тестовый уровень')


class TaskModelTest(TestCase):
    """Тесты модели Task"""
    
    def setUp(self):
        self.level = Level.objects.create(
            title='Тестовый уровень',
            description='Описание',
            difficulty=1,
            order=1
        )
        self.task = Task.objects.create(
            level=self.level,
            text='Что такое алгоритм?',
            task_type='choice',
            correct_answer='1',
            points=10,
            hint='Это последовательность действий',
            explanation='Алгоритм - это четкая последовательность шагов'
        )
    
    def test_task_creation(self):
        """Тест создания задания"""
        self.assertEqual(self.task.text, 'Что такое алгоритм?')
        self.assertEqual(self.task.task_type, 'choice')
        self.assertEqual(self.task.points, 10)
    
    def test_task_str(self):
        """Тест строкового представления задания"""
        self.assertIn('Тестовый уровень', str(self.task))


class TaskOptionModelTest(TestCase):
    """Тесты модели TaskOption"""
    
    def setUp(self):
        self.level = Level.objects.create(
            title='Уровень',
            description='Описание',
            difficulty=1,
            order=1
        )
        self.task = Task.objects.create(
            level=self.level,
            text='Вопрос',
            task_type='choice',
            correct_answer='1',
            points=10
        )
        self.option = TaskOption.objects.create(
            task=self.task,
            text='Правильный ответ',
            is_correct=True,
            order=1
        )
    
    def test_option_creation(self):
        """Тест создания варианта ответа"""
        self.assertEqual(self.option.text, 'Правильный ответ')
        self.assertTrue(self.option.is_correct)


class ResultModelTest(TestCase):
    """Тесты модели Result"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        
        self.level = Level.objects.create(
            title='Уровень',
            description='Описание',
            difficulty=1,
            order=1
        )
        
        self.result = Result.objects.create(
            user=self.user,
            level=self.level,
            score=50,
            is_completed=True
        )
    
    def test_result_creation(self):
        """Тест создания результата"""
        self.assertEqual(self.result.user.username, 'testuser')
        self.assertEqual(self.result.score, 50)
        self.assertTrue(self.result.is_completed)
    
    def test_result_str(self):
        """Тест строкового представления результата"""
        self.assertIn('testuser', str(self.result))
        self.assertIn('50', str(self.result))


class AuthenticationTest(TestCase):
    """Тесты аутентификации"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_register_page(self):
        """Тест страницы регистрации"""
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trainer/register.html')
    
    def test_login_page(self):
        """Тест страницы входа"""
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trainer/login.html')
    
    def test_user_login(self):
        """Тест входа пользователя"""
        response = self.client.post(reverse('login'), {
            'username': 'testuser',
            'password': 'testpass123'
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(response.wsgi_request.user.is_authenticated)
    
    def test_user_logout(self):
        """Тест выхода пользователя"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('logout'))
        self.assertEqual(response.status_code, 302)


class LevelProgressTest(TestCase):
    """Тесты прохождения уровней"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.profile = self.user.profile
        
        self.level = Level.objects.create(
            title='Тестовый уровень',
            description='Описание',
            difficulty=1,
            order=1
        )
        
        self.task = Task.objects.create(
            level=self.level,
            text='Вопрос',
            task_type='choice',
            correct_answer='1',
            points=20
        )
        
        TaskOption.objects.create(
            task=self.task,
            text='Правильный ответ',
            is_correct=True,
            order=1
        )
    
    def test_level_detail_page(self):
        """Тест страницы уровня"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('level_detail', args=[self.level.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trainer/level_detail.html')
    
    def test_submit_correct_answer(self):
        """Тест отправки правильного ответа"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(
            reverse('submit_answer', args=[self.level.id, self.task.id]),
            {'answer': '1'}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['is_correct'])
        self.assertEqual(data['points'], 20)
    
    def test_submit_incorrect_answer(self):
        """Тест отправки неправильного ответа"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.post(
            reverse('submit_answer', args=[self.level.id, self.task.id]),
            {'answer': '2'}
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertFalse(data['is_correct'])
        self.assertEqual(data['points'], 0)
    
    def test_level_completion(self):
        """Тест завершения уровня"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(
            reverse('level_complete', args=[self.level.id]) + '?score=20'
        )
        self.assertEqual(response.status_code, 200)
        
        # Проверка, что результат сохранен
        result = Result.objects.filter(user=self.user, level=self.level).first()
        self.assertIsNotNone(result)
        self.assertEqual(result.score, 20)


class RatingTest(TestCase):
    """Тесты рейтинга"""
    
    def setUp(self):
        self.client = Client()
        
        # Создание нескольких пользователей с разными очками
        for i in range(3):
            user = User.objects.create_user(
                username=f'user{i}',
                password='testpass123'
            )
            profile = user.profile
            profile.total_score = (i + 1) * 100
            profile.save()
    
    def test_rating_page(self):
        """Тест страницы рейтинга"""
        user = User.objects.first()
        self.client.login(username=user.username, password='testpass123')
        response = self.client.get(reverse('rating'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trainer/rating.html')
    
    def test_rating_ordering(self):
        """Тест сортировки рейтинга"""
        user = User.objects.first()
        self.client.login(username=user.username, password='testpass123')
        response = self.client.get(reverse('rating'))
        
        # Проверка, что пользователи отсортированы по очкам
        rankings = response.context['rankings']
        for i in range(len(rankings) - 1):
            self.assertGreaterEqual(
                rankings[i].total_score,
                rankings[i + 1].total_score
            )


class ProfileTest(TestCase):
    """Тесты профиля пользователя"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
        self.profile = self.user.profile
        self.profile.total_score = 150
        self.profile.save()
    
    def test_profile_page(self):
        """Тест страницы профиля"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'trainer/profile.html')
    
    def test_profile_data(self):
        """Тест данных профиля"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get(reverse('profile'))
        # total_score вычисляется из результатов, поэтому проверяем профиль
        self.assertIn('profile', response.context)
