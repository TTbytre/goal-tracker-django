from django.shortcuts import get_object_or_404, redirect, render
from .models import Goal


def goal_list(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        if title:
            Goal.objects.create(title=title)
        return redirect("goal_list")

    goals = Goal.objects.all()
    return render(request, "tracker/index.html", {"goals": goals})


def goal_edit(request, pk):
    goal = get_object_or_404(Goal, pk=pk)
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        if title:
            goal.title = title
            goal.save()
        return redirect("goal_list")

    return render(request, "tracker/edit.html", {"goal": goal})


def goal_toggle(request, pk):
    goal = get_object_or_404(Goal, pk=pk)
    if request.method == "POST":
        goal.is_done = not goal.is_done
        goal.save()
    return redirect("goal_list")


def goal_delete(request, pk):
    goal = get_object_or_404(Goal, pk=pk)
    if request.method == "POST":
        goal.delete()
    return redirect("goal_list")