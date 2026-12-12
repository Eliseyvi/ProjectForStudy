import django.core.validators
from django.db import migrations, models


STARTER_COURSES = [
    {
        "title": "Python с нуля",
        "subject": "Python",
        "description": "Научись писать программы на Python: от первой строки кода до собственного проекта.",
        "outline": (
            "Настройка среды и первая программа\n"
            "Переменные, типы данных и ввод\n"
            "Условия и циклы\n"
            "Функции и область видимости\n"
            "Списки, словари и строки\n"
            "Файлы и обработка ошибок\n"
            "Финальный проект: консольное приложение"
        ),
        "level": "beginner",
        "duration_hours": 8,
        "code_example": 'name = input("Как тебя зовут? ")\nprint(f"Привет, {name}!")',
    },
    {
        "title": "Основы программирования на C",
        "subject": "C",
        "description": "Разберись, как программы работают с памятью, и освой фундаментальный язык C на практике.",
        "outline": (
            "Компилятор и первая программа\n"
            "Типы, переменные и форматированный ввод-вывод\n"
            "Условия и циклы\n"
            "Функции и заголовочные файлы\n"
            "Массивы и строки\n"
            "Указатели и динамическая память\n"
            "Финальный проект: текстовая игра"
        ),
        "level": "beginner",
        "duration_hours": 10,
        "code_example": '#include <stdio.h>\n\nint main(void) {\n    printf("Hello, world!\\n");\n    return 0;\n}',
    },
    {
        "title": "JavaScript: интерактивный веб",
        "subject": "JavaScript",
        "description": "Создавай интерактивные сайты, управляй элементами страницы и получай данные из API.",
        "outline": (
            "Переменные и типы данных\n"
            "Функции и стрелочный синтаксис\n"
            "Массивы, объекты и методы\n"
            "DOM и обработка событий\n"
            "Асинхронный код и fetch\n"
            "Финальный проект: список задач"
        ),
        "level": "beginner",
        "duration_hours": 9,
        "code_example": 'const button = document.querySelector("button");\nbutton.addEventListener("click", () => {\n  console.log("Нажато!");\n});',
    },
    {
        "title": "Java: объектно-ориентированный старт",
        "subject": "Java",
        "description": "Изучи строгую типизацию, классы и объектно-ориентированный подход на понятных примерах.",
        "outline": (
            "JDK и первая программа\n"
            "Типы данных и управление потоком\n"
            "Классы, объекты и конструкторы\n"
            "Наследование и интерфейсы\n"
            "Коллекции и обобщения\n"
            "Финальный проект: менеджер заметок"
        ),
        "level": "beginner",
        "duration_hours": 12,
        "code_example": 'public class Main {\n    public static void main(String[] args) {\n        System.out.println("Hello, world!");\n    }\n}',
    },
    {
        "title": "C++: от основ к современному C++",
        "subject": "C++",
        "description": "Освой C++ и научись создавать быстрые приложения с классами и стандартной библиотекой.",
        "outline": (
            "Компиляция и базовый синтаксис\n"
            "Ссылки, указатели и управление памятью\n"
            "Классы и инкапсуляция\n"
            "STL: векторы, строки и алгоритмы\n"
            "Умные указатели и основы современного C++\n"
            "Финальный проект: каталог книг"
        ),
        "level": "intermediate",
        "duration_hours": 14,
        "code_example": '#include <iostream>\n#include <string>\n\nint main() {\n    std::string name = "мир";\n    std::cout << "Привет, " << name << "!\\n";\n}',
    },
    {
        "title": "SQL: запросы и работа с данными",
        "subject": "SQL",
        "description": "Научись извлекать, фильтровать и связывать данные с помощью практических SQL-запросов.",
        "outline": (
            "Таблицы и базовые SELECT-запросы\n"
            "Фильтрация и сортировка\n"
            "Агрегатные функции и группировка\n"
            "Объединение таблиц с JOIN\n"
            "Изменение данных и ограничения\n"
            "Финальный проект: отчёт по базе данных"
        ),
        "level": "beginner",
        "duration_hours": 6,
        "code_example": "SELECT name, score\nFROM students\nWHERE score >= 80\nORDER BY score DESC;",
    },
]


def keep_only_programming_courses(apps, schema_editor):
    Course = apps.get_model("courses", "Course")
    Course.objects.exclude(category="programming").delete()


def add_programming_courses(apps, schema_editor):
    Course = apps.get_model("courses", "Course")
    for course in STARTER_COURSES:
        Course.objects.update_or_create(
            title=course["title"],
            defaults=course,
        )


class Migration(migrations.Migration):
    dependencies = [("courses", "0002_sample_courses")]

    operations = [
        migrations.RunPython(keep_only_programming_courses, migrations.RunPython.noop),
        migrations.RemoveField(model_name="course", name="category"),
        migrations.AlterField(
            model_name="course",
            name="subject",
            field=models.CharField(
                choices=[
                    ("Python", "Python"),
                    ("C", "C"),
                    ("C++", "C++"),
                    ("C#", "C#"),
                    ("JavaScript", "JavaScript"),
                    ("TypeScript", "TypeScript"),
                    ("Java", "Java"),
                    ("Go", "Go"),
                    ("Rust", "Rust"),
                    ("PHP", "PHP"),
                    ("Ruby", "Ruby"),
                    ("Swift", "Swift"),
                    ("Kotlin", "Kotlin"),
                    ("SQL", "SQL"),
                ],
                max_length=30,
            ),
        ),
        migrations.AddField(
            model_name="course",
            name="level",
            field=models.CharField(
                choices=[
                    ("beginner", "Beginner"),
                    ("intermediate", "Intermediate"),
                    ("advanced", "Advanced"),
                ],
                default="beginner",
                max_length=20,
            ),
        ),
        migrations.AddField(
            model_name="course",
            name="duration_hours",
            field=models.PositiveSmallIntegerField(
                default=6,
                validators=[
                    django.core.validators.MinValueValidator(1),
                    django.core.validators.MaxValueValidator(500),
                ],
            ),
        ),
        migrations.AddField(
            model_name="course",
            name="code_example",
            field=models.TextField(blank=True),
        ),
        migrations.RunPython(add_programming_courses, migrations.RunPython.noop),
    ]
