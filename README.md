# LinguaLab

LinguaLab is a Django learning platform focused exclusively on programming languages. The interface is available in Russian, Ukrainian, and English; learners can search courses, filter by programming language and difficulty, view lesson plans and code examples, and publish their own programming course.

The starter catalog includes Python, C, JavaScript, Java, C++, and SQL. Courses can also cover C#, TypeScript, Go, Rust, PHP, Ruby, Swift, or Kotlin.

Each course can contain ordered lessons. Lessons support assignments with instructions and starter code, plus a multiple-choice quiz with scored attempts. Lessons and assessments can be created from their course pages or managed in Django admin.

If upgrading an existing checkout, run `python manage.py migrate` to remove previously seeded natural-language courses and update the catalog.

## Run locally

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000. Use the language selector in the header to switch between Russian and Ukrainian.

## Tests

```powershell
python manage.py test
```

The default SQLite database is created locally and is excluded from version control. To change the development secret key, set `DJANGO_SECRET_KEY`; set `DJANGO_DEBUG=0` and `DJANGO_ALLOWED_HOSTS` before deployment.
