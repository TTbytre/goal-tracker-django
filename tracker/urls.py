from django.urls import path
from . import views

urlpatterns = [
    path("", views.goal_list, name="goal_list"),
    path("edit/<int:pk>/", views.goal_edit, name="goal_edit"),
    path("toggle/<int:pk>/", views.goal_toggle, name="goal_toggle"),
    path("delete/<int:pk>/", views.goal_delete, name="goal_delete"),
]