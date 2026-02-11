from django.urls import path
from . import views

urlpatterns = [
    path('', views.TodoListListView.as_view(), name='todo-list-list'),
    path('list/<int:pk>/', views.TaskListView.as_view(), name='task-list'),
    path('list/<int:pk>/add/', views.TaskCreateView.as_view(), name='task-add'),
    path('task/<int:pk>/edit/', views.TaskUpdateView.as_view(), name='task-edit'),
    path('task/<int:pk>/delete/', views.TaskDeleteView.as_view(), name='task-delete'),
]
