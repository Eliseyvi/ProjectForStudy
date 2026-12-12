from django import forms

from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "subject", "level", "duration_hours", "description", "outline", "code_example"]
        widgets = {
            "title": forms.TextInput(attrs={"maxlength": 120}),
            "duration_hours": forms.NumberInput(attrs={"min": 1, "max": 500}),
            "description": forms.Textarea(attrs={"rows": 4}),
            "outline": forms.Textarea(attrs={"rows": 6}),
            "code_example": forms.Textarea(attrs={"rows": 7, "spellcheck": "false"}),
        }

    def __init__(self, *args, language_code="ru", **kwargs):
        super().__init__(*args, **kwargs)
        if language_code == "uk":
            self.fields["title"].label = "Назва курсу"
            self.fields["subject"].label = "Мова програмування"
            self.fields["level"].label = "Рівень"
            self.fields["level"].choices = [
                ("beginner", "Початковий"),
                ("intermediate", "Середній"),
                ("advanced", "Просунутий"),
            ]
            self.fields["duration_hours"].label = "Тривалість, годин"
            self.fields["description"].label = "Опис"
            self.fields["outline"].label = "Програма курсу"
            self.fields["outline"].help_text = "Додайте по одному уроку або темі в рядок."
            self.fields["code_example"].label = "Приклад коду"
            self.fields["code_example"].help_text = "Необов'язковий приклад коду для сторінки курсу."
        else:
            self.fields["title"].label = "Название курса"
            self.fields["subject"].label = "Язык программирования"
            self.fields["level"].label = "Уровень"
            self.fields["level"].choices = [
                ("beginner", "Начальный"),
                ("intermediate", "Средний"),
                ("advanced", "Продвинутый"),
            ]
            self.fields["duration_hours"].label = "Длительность, часов"
            self.fields["description"].label = "Описание"
            self.fields["outline"].label = "Программа курса"
            self.fields["outline"].help_text = "Добавляйте по одному уроку или теме на строку."
            self.fields["code_example"].label = "Пример кода"
            self.fields["code_example"].help_text = "Необязательный пример для страницы курса."

        self.fields["title"].widget.attrs["placeholder"] = (
            "Наприклад, Python для початківців"
            if language_code == "uk"
            else "Например, Python для начинающих"
        )
        self.fields["duration_hours"].initial = 6
        self.fields["code_example"].widget.attrs["placeholder"] = (
            'print("Привіт, світе!")' if language_code == "uk" else 'print("Привет, мир!")'
        )
        self.fields["description"].widget.attrs["placeholder"] = (
            "Які навички здобудуть учні?"
            if language_code == "uk"
            else "Какие навыки получат ученики?"
        )
