from django.contrib import admin

from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "subject", "level", "duration_hours", "created_at")
    list_filter = ("subject", "level")
    search_fields = ("title", "subject", "description")
