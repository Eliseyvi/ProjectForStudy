from django.urls import path

from . import views

app_name = "courses"

urlpatterns = [
    path("", views.course_list, name="list"),
    path("courses/new/", views.course_create, name="create"),
    path("courses/<int:pk>/", views.course_detail, name="detail"),
]
