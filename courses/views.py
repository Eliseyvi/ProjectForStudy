from django.db import models
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CourseForm
from .models import Course


def course_list(request):
    courses = Course.objects.all()
    query = request.GET.get("q", "").strip()
    language = request.GET.get("language", "")
    level = request.GET.get("level", "")

    if query:
        courses = courses.filter(
            models.Q(title__icontains=query)
            | models.Q(subject__icontains=query)
            | models.Q(description__icontains=query)
        )
    if language in Course.ProgrammingLanguage.values:
        courses = courses.filter(subject=language)
    if level in Course.Level.values:
        courses = courses.filter(level=level)

    return render(
        request,
        "courses/course_list.html",
        {
            "courses": courses,
            "query": query,
            "selected_language": language,
            "selected_level": level,
            "languages": Course.ProgrammingLanguage.choices,
            "levels": Course.Level.choices,
            "total_courses": Course.objects.count(),
            "total_languages": Course.objects.values("subject").distinct().count(),
        },
    )


def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    return render(request, "courses/course_detail.html", {"course": course})


def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST, language_code=request.LANGUAGE_CODE)
        if form.is_valid():
            course = form.save()
            return redirect(course)
    else:
        form = CourseForm(language_code=request.LANGUAGE_CODE)
    return render(request, "courses/course_form.html", {"form": form})
