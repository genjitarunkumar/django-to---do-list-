from django.contrib import admin
from .models import TodoList, Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 1

@admin.register(TodoList)
class TodoListAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    inlines = [TaskInline]

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'todo_list', 'completed', 'due_date')
    list_filter = ('completed', 'todo_list')
    search_fields = ('title', 'description')
