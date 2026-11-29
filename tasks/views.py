from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView
from .forms import TaskForm
from .models import Task

class TaskListView(ListView):
    model = Task
    context_object_name = "tasks"

class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("tasks:task_list")

class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    success_url = reverse_lazy("tasks:task_list")

class TaskDeleteView(DeleteView):
    model = Task
    success_url = reverse_lazy("tasks:task_list")