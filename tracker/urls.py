from django.urls import path
from . import views

urlpatterns = [
    path("", views.goal_list, name="goal_list"),
    path("<int:pk>/edit/", views.goal_edit, name="goal_edit"),
    path("<int:pk>/toggle/", views.goal_toggle, name="goal_toggle"),
    path("<int:pk>/delete/", views.goal_delete, name="goal_delete"),
]