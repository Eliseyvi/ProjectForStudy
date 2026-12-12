from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse


class Course(models.Model):
    class ProgrammingLanguage(models.TextChoices):
        PYTHON = "Python", "Python"
        C = "C", "C"
        CPP = "C++", "C++"
        CSHARP = "C#", "C#"
        JAVASCRIPT = "JavaScript", "JavaScript"
        TYPESCRIPT = "TypeScript", "TypeScript"
        JAVA = "Java", "Java"
        GO = "Go", "Go"
        RUST = "Rust", "Rust"
        PHP = "PHP", "PHP"
        RUBY = "Ruby", "Ruby"
        SWIFT = "Swift", "Swift"
        KOTLIN = "Kotlin", "Kotlin"
        SQL = "SQL", "SQL"

    class Level(models.TextChoices):
        BEGINNER = "beginner", "Beginner"
        INTERMEDIATE = "intermediate", "Intermediate"
        ADVANCED = "advanced", "Advanced"

    title = models.CharField(max_length=120)
    subject = models.CharField(max_length=30, choices=ProgrammingLanguage.choices)
    description = models.TextField()
    outline = models.TextField(blank=True, help_text="Add one lesson or topic per line.")
    level = models.CharField(max_length=20, choices=Level.choices, default=Level.BEGINNER)
    duration_hours = models.PositiveSmallIntegerField(
        default=6,
        validators=[MinValueValidator(1), MaxValueValidator(500)],
    )
    code_example = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("courses:detail", kwargs={"pk": self.pk})
