from django import forms

from .models import Assignment, Course, Lesson, Quiz, QuizQuestion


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
        elif language_code == "en":
            self.fields["title"].label = "Course title"
            self.fields["subject"].label = "Programming language"
            self.fields["level"].label = "Difficulty"
            self.fields["level"].choices = [
                ("beginner", "Beginner"),
                ("intermediate", "Intermediate"),
                ("advanced", "Advanced"),
            ]
            self.fields["duration_hours"].label = "Duration (hours)"
            self.fields["description"].label = "Description"
            self.fields["outline"].label = "Course outline"
            self.fields["outline"].help_text = "Add one lesson or topic per line."
            self.fields["code_example"].label = "Code example"
            self.fields["code_example"].help_text = "Optional code sample shown on the course page."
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
            else "For example, Python for beginners"
            if language_code == "en"
            else "Например, Python для начинающих"
        )
        self.fields["duration_hours"].initial = 6
        self.fields["code_example"].widget.attrs["placeholder"] = (
            'print("Привіт, світе!")'
            if language_code == "uk"
            else 'print("Hello, world!")'
            if language_code == "en"
            else 'print("Привет, мир!")'
        )
        self.fields["description"].widget.attrs["placeholder"] = (
            "Які навички здобудуть учні?"
            if language_code == "uk"
            else "What will students learn?"
            if language_code == "en"
            else "Какие навыки получат ученики?"
        )


class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ["title", "content", "order"]
        widgets = {
            "title": forms.TextInput(attrs={"maxlength": 150}),
            "content": forms.Textarea(attrs={"rows": 8}),
            "order": forms.NumberInput(attrs={"min": 1}),
        }

    def __init__(self, *args, language_code="ru", **kwargs):
        super().__init__(*args, **kwargs)
        labels = {
            "ru": ("Название урока", "Материал урока", "Порядок"),
            "uk": ("Назва уроку", "Матеріал уроку", "Порядок"),
            "en": ("Lesson title", "Lesson content", "Order"),
        }
        help_texts = {
            "ru": "Текст, объяснения и примеры кода.",
            "uk": "Текст, пояснення та приклади коду.",
            "en": "Lesson text, explanations, and code examples.",
        }
        title, content, order = labels.get(language_code, labels["ru"])
        self.fields["title"].label = title
        self.fields["content"].label = content
        self.fields["content"].help_text = help_texts.get(language_code, help_texts["ru"])
        self.fields["order"].label = order


class AssignmentForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ["title", "instructions", "starter_code", "order"]
        widgets = {
            "title": forms.TextInput(attrs={"maxlength": 150}),
            "instructions": forms.Textarea(attrs={"rows": 6}),
            "starter_code": forms.Textarea(attrs={"rows": 6, "spellcheck": "false"}),
            "order": forms.NumberInput(attrs={"min": 1}),
        }

    def __init__(self, *args, language_code="ru", **kwargs):
        super().__init__(*args, **kwargs)
        labels = {
            "ru": ("Название задания", "Условие задания", "Стартовый код", "Порядок"),
            "uk": ("Назва завдання", "Умова завдання", "Стартовий код", "Порядок"),
            "en": ("Assignment title", "Instructions", "Starter code", "Order"),
        }
        title, instructions, code, order = labels.get(language_code, labels["ru"])
        for field, label in zip(self.fields.values(), labels.get(language_code, labels["ru"])):
            field.label = label
        self.fields["title"].label = title
        self.fields["instructions"].label = instructions
        self.fields["starter_code"].label = code
        self.fields["order"].label = order


class QuizForm(forms.ModelForm):
    class Meta:
        model = Quiz
        fields = ["title", "description"]
        widgets = {
            "title": forms.TextInput(attrs={"maxlength": 150}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, language_code="ru", **kwargs):
        super().__init__(*args, **kwargs)
        labels = {
            "ru": ("Название квиза", "Описание"),
            "uk": ("Назва квізу", "Опис"),
            "en": ("Quiz title", "Description"),
        }
        self.fields["title"].label, self.fields["description"].label = labels.get(
            language_code, labels["ru"]
        )


class QuizQuestionForm(forms.ModelForm):
    class Meta:
        model = QuizQuestion
        fields = [
            "prompt",
            "option_a",
            "option_b",
            "option_c",
            "option_d",
            "correct_option",
            "order",
        ]
        widgets = {
            "prompt": forms.Textarea(attrs={"rows": 3}),
            "order": forms.NumberInput(attrs={"min": 1}),
        }

    def __init__(self, *args, language_code="ru", **kwargs):
        super().__init__(*args, **kwargs)
        labels = {
            "ru": ("Вопрос", "Вариант A", "Вариант B", "Вариант C", "Вариант D", "Правильный ответ", "Порядок"),
            "uk": ("Питання", "Варіант A", "Варіант B", "Варіант C", "Варіант D", "Правильна відповідь", "Порядок"),
            "en": ("Question", "Option A", "Option B", "Option C", "Option D", "Correct answer", "Order"),
        }
        field_labels = labels.get(language_code, labels["ru"])
        for name, label in zip(self.fields, field_labels):
            self.fields[name].label = label
