from django.test import TestCase
from django.urls import reverse

from .models import Course


class CourseCatalogTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.python_course = Course.objects.create(
            title="Python basics",
            subject="Python",
            description="Learn Python.",
            outline="Variables\nLoops",
            code_example='print("Hello")',
        )
        Course.objects.create(
            title="C basics",
            subject="C",
            description="Learn C.",
        )
        Course.objects.create(
            title="Python advanced",
            subject="Python",
            description="Advanced Python.",
            level=Course.Level.ADVANCED,
        )

    def test_catalog_lists_only_programming_courses(self):
        response = self.client.get(reverse("courses:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python basics")
        self.assertContains(response, "C basics")

    def test_catalog_search_filters_courses(self):
        response = self.client.get(reverse("courses:list"), {"q": "C basics"})
        self.assertContains(response, "C basics")
        self.assertNotContains(response, "Python basics")

    def test_catalog_filters_by_language_and_level(self):
        response = self.client.get(
            reverse("courses:list"),
            {"language": "Python", "level": Course.Level.ADVANCED},
        )
        self.assertContains(response, "Python advanced")
        self.assertNotContains(response, "Python basics")
        self.assertNotContains(response, "C basics")

    def test_course_detail_shows_description_and_curriculum(self):
        response = self.client.get(self.python_course.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Learn Python.")
        self.assertContains(response, "Variables")
        self.assertContains(response, "Loops")
        self.assertContains(response, 'print(&quot;Hello&quot;)')

    def test_course_can_be_created(self):
        response = self.client.post(
            reverse("courses:create"),
            {
                "title": "C for beginners",
                "subject": "C",
                "level": "beginner",
                "duration_hours": 5,
                "description": "Learn C.",
                "outline": "First program\nFunctions",
                "code_example": 'printf("Hi");',
            },
        )
        course = Course.objects.get(title="C for beginners")
        self.assertRedirects(response, course.get_absolute_url())

    def test_create_form_uses_ukrainian_labels_when_selected(self):
        response = self.client.get(
            reverse("courses:create"),
            HTTP_ACCEPT_LANGUAGE="uk",
        )
        self.assertContains(response, "Створи курс")
        self.assertContains(response, "Мова програмування")
        self.assertNotContains(response, "Англійська")

    def test_course_form_rejects_non_programming_subjects(self):
        response = self.client.post(
            reverse("courses:create"),
            {
                "title": "English course",
                "subject": "English",
                "level": "beginner",
                "duration_hours": 5,
                "description": "Not a programming course.",
                "outline": "",
                "code_example": "",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Course.objects.filter(title="English course").exists())

    def test_unknown_course_returns_404(self):
        response = self.client.get(reverse("courses:detail", kwargs={"pk": 9999}))
        self.assertEqual(response.status_code, 404)
