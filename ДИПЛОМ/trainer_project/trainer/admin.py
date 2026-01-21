from django.contrib import admin
from .models import UserProfile, Level, Task, TaskOption, Result, BlockCommand


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_score', 'current_level', 'created_at')
    list_filter = ('created_at', 'current_level')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Основная информация', {
            'fields': ('user', 'avatar')
        }),
        ('Прогресс', {
            'fields': ('total_score', 'current_level')
        }),
        ('Даты', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class TaskInline(admin.TabularInline):
    model = Task
    extra = 1
    fields = ('text', 'task_type', 'points', 'order')


class TaskOptionInline(admin.TabularInline):
    model = TaskOption
    extra = 1
    fields = ('text', 'is_correct', 'order')


class BlockCommandInline(admin.TabularInline):
    model = BlockCommand
    extra = 1
    fields = ('command_type', 'command_text', 'command_code', 'order', 'is_available')


@admin.register(Level)
class LevelAdmin(admin.ModelAdmin):
    list_display = ('order', 'title', 'difficulty', 'icon')
    list_filter = ('difficulty', 'created_at')
    search_fields = ('title', 'description')
    inlines = [TaskInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'description', 'icon')
        }),
        ('Параметры', {
            'fields': ('order', 'difficulty')
        }),
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('level', 'order', 'task_type', 'points')
    list_filter = ('level', 'task_type', 'created_at')
    search_fields = ('text', 'correct_answer')
    inlines = [TaskOptionInline, BlockCommandInline]
    fieldsets = (
        ('Основная информация', {
            'fields': ('level', 'text', 'task_type', 'order')
        }),
        ('Ответы', {
            'fields': ('correct_answer', 'points')
        }),
        ('Помощь', {
            'fields': ('hint', 'explanation'),
            'classes': ('collapse',)
        }),
    )


@admin.register(TaskOption)
class TaskOptionAdmin(admin.ModelAdmin):
    list_display = ('task', 'text', 'is_correct', 'order')
    list_filter = ('is_correct', 'task__level')
    search_fields = ('text', 'task__text')


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'level', 'score', 'is_completed', 'completed_at')
    list_filter = ('is_completed', 'completed_at', 'level')
    search_fields = ('user__username', 'level__title')
    readonly_fields = ('completed_at',)
    fieldsets = (
        ('Информация', {
            'fields': ('user', 'level', 'score', 'is_completed')
        }),
        ('Дата', {
            'fields': ('completed_at',),
            'classes': ('collapse',)
        }),
    )


@admin.register(BlockCommand)
class BlockCommandAdmin(admin.ModelAdmin):
    list_display = ('task', 'command_type', 'command_text', 'command_code', 'order')
    list_filter = ('command_type', 'task__level')
    search_fields = ('command_text', 'command_code', 'task__text')
    ordering = ('task', 'order')
