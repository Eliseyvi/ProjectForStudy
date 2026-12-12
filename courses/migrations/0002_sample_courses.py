from django.db import migrations


SAMPLE_COURSES = [
    {
        "title": "Python с нуля",
        "category": "programming",
        "subject": "Python",
        "description": "Изучите основы Python: от первых команд до небольших программ и работы с данными.",
        "outline": "Установка Python и первая программа\nПеременные и типы данных\nУсловия и циклы\nФункции\nСписки и словари\nИтоговый мини-проект",
    },
    {
        "title": "Основы программирования на C",
        "category": "programming",
        "subject": "C",
        "description": "Познакомьтесь с языком C, научитесь работать с переменными, функциями и памятью.",
        "outline": "Компилятор и первая программа\nТипы, переменные и ввод-вывод\nУсловия и циклы\nФункции и массивы\nУказатели и строки\nНебольшой консольный проект",
    },
    {
        "title": "Английский для начинающих",
        "category": "language",
        "subject": "Английский",
        "description": "Практический курс для первых разговоров, базовой грамматики и повседневных ситуаций.",
        "outline": "Знакомство и приветствия\nАлфавит и произношение\nПолезные слова на каждый день\nПростые предложения\nВопросы и ответы",
    },
    {
        "title": "Українська мова: перші кроки",
        "category": "language",
        "subject": "Українська",
        "description": "Почніть вивчати українську: вимова, базова лексика та прості діалоги.",
        "outline": "Вітання та знайомство\nАбетка й вимова\nСлова на щодень\nПрості речення\nЗапитання та відповіді",
    },
]


def add_sample_courses(apps, schema_editor):
    Course = apps.get_model("courses", "Course")
    for course in SAMPLE_COURSES:
        Course.objects.get_or_create(title=course["title"], defaults=course)


class Migration(migrations.Migration):
    dependencies = [("courses", "0001_initial")]

    operations = [migrations.RunPython(add_sample_courses, migrations.RunPython.noop)]
