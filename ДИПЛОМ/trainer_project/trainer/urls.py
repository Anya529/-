from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('levels/', views.levels, name='levels'),
    path('level/<int:level_id>/', views.level_detail, name='level_detail'),
    path('level/<int:level_id>/task/<int:task_id>/submit/', views.submit_answer, name='submit_answer'),
    path('task/<int:task_id>/block-programming/', views.block_programming_task, name='block_programming_task'),
    path('level/<int:level_id>/complete/', views.level_complete, name='level_complete'),
    path('rating/', views.rating, name='rating'),
]
