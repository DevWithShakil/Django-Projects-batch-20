from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from .forms import TaskForm
from .models import Task

# Create your views here.

def task_list(request):
    tasks = Task.objects.order_by("-pk")
    return render(request, "todo/task_list.html", {"tasks": tasks})

def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, "todo/task_detail.html", {"task": task})


@require_http_methods(["GET", "POST"])
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("todo:task_list")
    else:
        form = TaskForm()

    return render(request, "todo/task_form.html", {
        "form": form,
        "heading": "Create New Task",
        })

def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect("todo:task_detail", pk=task.pk)
    else:
        form = TaskForm(instance=task)

    return render(request, "todo/task_form.html", {
        "form": form,
        "heading": "Update the task:"
    })

def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)

    if request.method == "POST":
        task.delete()
        return redirect("todo:task_list")

    return render(request, "todo/task_confirm_delete.html", {"task": task})


