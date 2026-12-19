from django.urls import path

from . import views

app_name = "courses"

urlpatterns = [
    path("", views.course_list, name="list"),
    path("courses/new/", views.course_create, name="create"),
    path("courses/<int:pk>/", views.course_detail, name="detail"),
    path("courses/<int:course_pk>/lessons/new/", views.lesson_create, name="lesson_create"),
    path("lessons/<int:pk>/", views.lesson_detail, name="lesson_detail"),
    path("lessons/<int:lesson_pk>/assignments/new/", views.assignment_create, name="assignment_create"),
    path("lessons/<int:lesson_pk>/quizzes/new/", views.quiz_create, name="quiz_create"),
    path("quizzes/<int:pk>/", views.quiz_detail, name="quiz_detail"),
]
