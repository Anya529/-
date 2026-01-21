from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from django.db.models import Sum, Q
from .models import UserProfile, Level, Task, TaskOption, Result, BlockCommand
from .forms import RegisterForm, LoginForm



def home(request):
    """Главная страница"""
    if request.user.is_authenticated:
        profile = request.user.profile
        levels = Level.objects.all()
        completed_levels = Result.objects.filter(user=request.user, is_completed=True).values_list('level_id', flat=True)
        
        context = {
            'profile': profile,
            'levels': levels,
            'completed_levels': completed_levels,
            'total_users': User.objects.count(),
        }
        return render(request, 'trainer/home.html', context)
    return render(request, 'trainer/landing.html')


def register(request):
    """Регистрация пользователя"""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'trainer/register.html', {'form': form})


def login_view(request):
    """Вход в систему"""
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                form.add_error(None, 'Неверное имя пользователя или пароль')
    else:
        form = LoginForm()
    return render(request, 'trainer/login.html', {'form': form})


def logout_view(request):
    """Выход из системы"""
    logout(request)
    return redirect('home')


@login_required
def profile(request):
    """Личный кабинет"""
    profile = request.user.profile
    results = Result.objects.filter(user=request.user).select_related('level')
    total_score = results.aggregate(Sum('score'))['score__sum'] or 0
    completed_count = results.filter(is_completed=True).count()
    
    context = {
        'profile': profile,
        'results': results,
        'total_score': total_score,
        'completed_count': completed_count,
        'total_levels': Level.objects.count(),
    }
    return render(request, 'trainer/profile.html', context)


@login_required
def levels(request):
    """Список уровней"""
    levels = Level.objects.all()
    completed_levels = Result.objects.filter(user=request.user, is_completed=True).values_list('level_id', flat=True)
    
    context = {
        'levels': levels,
        'completed_levels': completed_levels,
    }
    return render(request, 'trainer/levels.html', context)


@login_required
def level_detail(request, level_id):
    """Прохождение уровня"""
    level = get_object_or_404(Level, id=level_id)
    tasks = level.tasks.all().order_by('order')
    
    if not tasks.exists():
        return redirect('levels')
    
    context = {
        'level': level,
        'tasks': tasks,
        'task_count': tasks.count(),
    }
    return render(request, 'trainer/level_detail.html', context)


@login_required
def block_programming_task(request, task_id):
    """Задание с блочным программированием"""
    task = get_object_or_404(Task, id=task_id, task_type='block_programming')
    block_commands = task.block_commands.all().order_by('order')
    
    context = {
        'level': task.level,
        'task': task,
        'block_commands': block_commands,
    }
    return render(request, 'trainer/block_programming.html', context)


@login_required
@require_http_methods(["POST"])
def submit_answer(request, level_id, task_id):
    """Проверка ответа на задание"""
    level = get_object_or_404(Level, id=level_id)
    task = get_object_or_404(Task, id=task_id, level=level)
    
    answer = request.POST.get('answer', '').strip()
    
    is_correct = False
    if task.task_type == 'choice':
        is_correct = answer == str(task.correct_answer)
    else:
        is_correct = answer.lower() == task.correct_answer.lower()
    
    response = {
        'is_correct': is_correct,
        'correct_answer': task.correct_answer,
        'explanation': task.explanation,
        'hint': task.hint,
        'points': task.points if is_correct else 0,
    }
    
    return JsonResponse(response)


@login_required
def level_complete(request, level_id):
    """Завершение уровня и сохранение результата"""
    level = get_object_or_404(Level, id=level_id)
    
    score = int(request.GET.get('score', 0))
    
    result, created = Result.objects.get_or_create(
        user=request.user,
        level=level,
        defaults={'score': score, 'is_completed': True}
    )
    
    if not created and score > result.score:
        result.score = score
        result.is_completed = True
        result.save()
    
    profile = request.user.profile
    profile.total_score += score
    profile.current_level = max(profile.current_level, level.order + 1)
    profile.save()
    
    rankings = User.objects.annotate(
        total_score=Sum('profile__total_score')
    ).order_by('-total_score')[:10]
    
    user_rank = 1
    for i, u in enumerate(rankings, 1):
        if u.id == request.user.id:
            user_rank = i
            break
    
    context = {
        'level': level,
        'score': score,
        'rankings': rankings,
        'user_rank': user_rank,
    }
    return render(request, 'trainer/level_complete.html', context)


@login_required
def rating(request):
    """Глобальный рейтинг"""
    rankings = User.objects.annotate(
        total_score=Sum('profile__total_score')
    ).order_by('-total_score')
    
    user_rank = 1
    for i, u in enumerate(rankings, 1):
        if u.id == request.user.id:
            user_rank = i
            break
    
    context = {
        'rankings': rankings,
        'user_rank': user_rank,
    }
    return render(request, 'trainer/rating.html', context)
