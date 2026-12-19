from django.contrib import admin

from .models import Assignment, Course, Lesson, Quiz, QuizQuestion


class AssignmentInline(admin.TabularInline):
    model = Assignment
    extra = 0


class QuizQuestionInline(admin.TabularInline):
    model = QuizQuestion
    extra = 0


class QuizInline(admin.StackedInline):
    model = Quiz
    extra = 0


class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 0


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "level", "duration_hours", "created_at")
    list_filter = ("subject", "level")
    search_fields = ("title", "subject", "description")
    inlines = [LessonInline]


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "order")
    list_filter = ("course",)
    inlines = [AssignmentInline, QuizInline]


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "lesson")
    inlines = [QuizQuestionInline]
