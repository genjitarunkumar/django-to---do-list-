from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import TodoList, Task

class TodoListListView(ListView):
    model = TodoList
    template_name = 'todo_app/todo_list.html'
    context_object_name = 'todo_lists'

class TaskListView(ListView):
    model = Task
    template_name = 'todo_app/task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        self.todo_list = get_object_or_404(TodoList, pk=self.kwargs['pk'])
        return Task.objects.filter(todo_list=self.todo_list).order_by('completed', 'due_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['todo_list'] = self.todo_list
        return context

class TaskCreateView(CreateView):
    model = Task
    fields = ['title', 'description', 'due_date']
    template_name = 'todo_app/task_form.html'

    def form_valid(self, form):
        form.instance.todo_list = get_object_or_404(TodoList, pk=self.kwargs['pk'])
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('task-list', kwargs={'pk': self.kwargs['pk']})

class TaskUpdateView(UpdateView):
    model = Task
    fields = ['title', 'description', 'completed', 'due_date']
    template_name = 'todo_app/task_form.html'

    def get_success_url(self):
        return reverse_lazy('task-list', kwargs={'pk': self.object.todo_list.pk})

class TaskDeleteView(DeleteView):
    model = Task
    template_name = 'todo_app/task_confirm_delete.html'

    def get_success_url(self):
        return reverse_lazy('task-list', kwargs={'pk': self.object.todo_list.pk})
