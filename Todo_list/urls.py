from .import views
from django.urls import path


urlpatterns = [
    path("", views.index, name="index"),
    path("delete/<int:id>", views.delete, name="delete"),
    path("complete_task/<int:id>", views.complete_task, name="complete_task"),


]