from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views import View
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

class TaskToggleView(View):
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.is_done = not task.is_done
        task.save()
        return redirect("tasks:task_list")

class TaskDoneListView(ListView):
    queryset = Task.objects.filter(is_done=True)
    context_object_name = "tasks"
    template_name = "tasks/task_done_list.html"