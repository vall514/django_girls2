from django.shortcuts import redirect, render
from .models import Todo

# Create your views here.

def index(request):
    task = Todo.objects.all()
    if request.method == "POST":
        # Create task from submitted form values.
        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        if title:
            Todo.objects.create(title=title, description=description)
        return redirect("index")
    completed_count = task.filter(completed=True).count()
    total_count = task.count()
    pending_count = total_count - completed_count
    return render(
        request,
        "index.html",
        {
            "task": task,
            "total_count": total_count,
            "completed_count": completed_count,
            "pending_count": pending_count,
        },
    )
  #function to delete a task
def delete(request, id):
    if request.method == "POST":
        task = Todo.objects.filter(id=id).first()
        if task:
            task.delete()
    return redirect("index")
def complete_task(request, id):
    if request.method == "POST":
        task = Todo.objects.filter(id=id).first()
        if task:
            task.completed = True
            task.save()
    return redirect("index")
