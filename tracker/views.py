from django.shortcuts import get_object_or_404, redirect, render
from .forms import GoalForm
from .models import Goal


def goal_list(request):
    if request.method == "POST":
        form = GoalForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("goal_list")
    else:
        form = GoalForm()

    goals = Goal.objects.order_by("-id")
    return render(
        request,
        "tracker/index.html",
        {
            "goals": goals,
            "form": form,
            "editing_goal": None,
        },
    )


def goal_edit(request, pk):
    goal = get_object_or_404(Goal, pk=pk)

    if request.method == "POST":
        form = GoalForm(request.POST, instance=goal)
        if form.is_valid():
            form.save()
            return redirect("goal_list")
    else:
        form = GoalForm(instance=goal)

    goals = Goal.objects.order_by("-id")
    return render(
        request,
        "tracker/index.html",
        {
            "goals": goals,
            "form": form,
            "editing_goal": goal,
        },
    )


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