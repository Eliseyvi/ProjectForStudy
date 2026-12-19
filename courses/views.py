from django.db import models
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AssignmentForm, CourseForm, LessonForm, QuizForm, QuizQuestionForm
from .models import Assignment, Course, Lesson, Quiz, QuizQuestion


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
    return render(
        request,
        "courses/course_detail.html",
        {"course": course, "lessons": course.lessons.all()},
    )


def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST, language_code=request.LANGUAGE_CODE)
        if form.is_valid():
            course = form.save()
            return redirect(course)
    else:
        form = CourseForm(language_code=request.LANGUAGE_CODE)
    return render(request, "courses/course_form.html", {"form": form})


def lesson_create(request, course_pk):
    course = get_object_or_404(Course, pk=course_pk)
    if request.method == "POST":
        form = LessonForm(request.POST, language_code=request.LANGUAGE_CODE)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.course = course
            lesson.save()
            return redirect(lesson)
    else:
        form = LessonForm(
            language_code=request.LANGUAGE_CODE,
            initial={"order": course.lessons.count() + 1},
        )
    return render(
        request,
        "courses/lesson_form.html",
        {"form": form, "course": course, "form_title": _lesson_text(request, "create")},
    )


def lesson_detail(request, pk):
    lesson = get_object_or_404(
        Lesson.objects.select_related("course").prefetch_related("assignments"),
        pk=pk,
    )
    assignment_form = AssignmentForm(
        language_code=request.LANGUAGE_CODE,
        initial={"order": lesson.assignments.count() + 1},
    )
    quiz_form = QuizForm(language_code=request.LANGUAGE_CODE)
    return render(
        request,
        "courses/lesson_detail.html",
        {
            "lesson": lesson,
            "assignment_form": assignment_form,
            "quiz_form": quiz_form,
            "quiz": Quiz.objects.filter(lesson=lesson).first(),
        },
    )


def assignment_create(request, lesson_pk):
    lesson = get_object_or_404(Lesson, pk=lesson_pk)
    if request.method != "POST":
        return redirect(lesson)
    form = AssignmentForm(request.POST, language_code=request.LANGUAGE_CODE)
    if form.is_valid():
        assignment = form.save(commit=False)
        assignment.lesson = lesson
        assignment.save()
        return redirect(lesson)
    return render(
        request,
        "courses/lesson_detail.html",
        {
            "lesson": lesson,
            "assignment_form": form,
            "quiz_form": QuizForm(language_code=request.LANGUAGE_CODE),
            "quiz": Quiz.objects.filter(lesson=lesson).first(),
        },
    )


def quiz_create(request, lesson_pk):
    lesson = get_object_or_404(Lesson, pk=lesson_pk)
    if request.method == "POST":
        form = QuizForm(request.POST, language_code=request.LANGUAGE_CODE)
        if form.is_valid():
            quiz, _ = Quiz.objects.get_or_create(
                lesson=lesson,
                defaults={
                    "title": form.cleaned_data["title"],
                    "description": form.cleaned_data["description"],
                },
            )
            return redirect(quiz)
    else:
        return redirect(lesson)
    return render(
        request,
        "courses/lesson_detail.html",
        {
            "lesson": lesson,
            "assignment_form": AssignmentForm(
                language_code=request.LANGUAGE_CODE,
                initial={"order": lesson.assignments.count() + 1},
            ),
            "quiz_form": form,
            "quiz": None,
        },
    )


def quiz_detail(request, pk):
    quiz = get_object_or_404(
        Quiz.objects.select_related("lesson__course").prefetch_related("questions"),
        pk=pk,
    )
    questions = list(quiz.questions.all())
    result = None
    if request.method == "POST" and request.POST.get("action") == "add_question":
        question_form = QuizQuestionForm(
            request.POST,
            language_code=request.LANGUAGE_CODE,
        )
        if question_form.is_valid():
            question = question_form.save(commit=False)
            question.quiz = quiz
            question.save()
            return redirect(quiz)
    else:
        question_form = QuizQuestionForm(
            language_code=request.LANGUAGE_CODE,
            initial={"order": len(questions) + 1},
        )

    if request.method == "POST" and request.POST.get("action") == "submit_quiz":
        if questions:
            answer_details = []
            score = 0
            for question in questions:
                selected = request.POST.get(f"question_{question.pk}", "")
                is_correct = selected == question.correct_option
                score += int(is_correct)
                answer_details.append(
                    {
                        "question": question,
                        "selected": selected,
                        "correct": is_correct,
                    }
                )
            result = {
                "score": score,
                "total": len(questions),
                "answers": answer_details,
            }

    return render(
        request,
        "courses/quiz_detail.html",
        {
            "quiz": quiz,
            "questions": questions,
            "question_form": question_form,
            "result": result,
        },
    )


def _lesson_text(request, key):
    labels = {"ru": "Добавить урок", "uk": "Додати урок", "en": "Add a lesson"}
    return labels.get(request.LANGUAGE_CODE, labels["ru"])
