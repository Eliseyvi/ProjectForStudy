from django.test import TestCase
from django.urls import reverse

from .models import Assignment, Course, Lesson, Quiz, QuizQuestion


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

    def test_english_interface_is_available_on_catalog_and_course_form(self):
        response = self.client.get(reverse("courses:list"), HTTP_ACCEPT_LANGUAGE="en")
        self.assertContains(response, "Write code.")
        self.assertContains(response, "Find your next step")
        self.assertContains(response, "All languages")
        self.assertContains(response, "EN</option>", html=False)

        response = self.client.get(reverse("courses:create"), HTTP_ACCEPT_LANGUAGE="en")
        self.assertContains(response, "Create a course")
        self.assertContains(response, "Programming language")
        self.assertContains(response, "Course outline")

    def test_english_interface_is_available_on_course_detail(self):
        response = self.client.get(
            self.python_course.get_absolute_url(),
            HTTP_ACCEPT_LANGUAGE="en",
        )
        self.assertContains(response, "Back to courses")
        self.assertContains(response, "Course lessons")
        self.assertContains(response, "Your first code")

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

    def test_course_lesson_assignment_quiz_and_scored_attempt_flow(self):
        lesson_response = self.client.post(
            reverse("courses:lesson_create", kwargs={"course_pk": self.python_course.pk}),
            {
                "title": "Python variables",
                "content": "Learn variables.",
                "order": 1,
            },
        )
        lesson = Lesson.objects.get(title="Python variables")
        self.assertRedirects(lesson_response, lesson.get_absolute_url())
        self.assertContains(self.client.get(self.python_course.get_absolute_url()), "Python variables")

        assignment_response = self.client.post(
            reverse("courses:assignment_create", kwargs={"lesson_pk": lesson.pk}),
            {
                "title": "Create a greeting",
                "instructions": "Write a program that greets the user.",
                "starter_code": 'name = ""',
                "order": 1,
            },
        )
        self.assertRedirects(assignment_response, lesson.get_absolute_url())
        self.assertTrue(Assignment.objects.filter(lesson=lesson).exists())

        quiz_response = self.client.post(
            reverse("courses:quiz_create", kwargs={"lesson_pk": lesson.pk}),
            {"title": "Variables quiz", "description": "Check the basics."},
        )
        quiz = Quiz.objects.get(lesson=lesson)
        self.assertRedirects(quiz_response, quiz.get_absolute_url())

        question_response = self.client.post(
            quiz.get_absolute_url(),
            {
                "action": "add_question",
                "prompt": "Which keyword declares a constant in Python?",
                "option_a": "let",
                "option_b": "const",
                "option_c": "There is no const keyword",
                "option_d": "static",
                "correct_option": "C",
                "order": 1,
            },
        )
        self.assertRedirects(question_response, quiz.get_absolute_url())
        question = QuizQuestion.objects.get(quiz=quiz)

        result_response = self.client.post(
            quiz.get_absolute_url(),
            {"action": "submit_quiz", f"question_{question.pk}": "C"},
            HTTP_ACCEPT_LANGUAGE="en",
        )
        self.assertContains(result_response, "Your score: 1 out of 1")
        self.assertContains(result_response, "Which keyword declares a constant in Python?")

    def test_creating_quiz_again_opens_existing_quiz(self):
        lesson = Lesson.objects.create(
            course=self.python_course,
            title="Functions",
            content="Learn functions.",
            order=1,
        )
        first_quiz = Quiz.objects.create(lesson=lesson, title="Functions quiz")
        response = self.client.post(
            reverse("courses:quiz_create", kwargs={"lesson_pk": lesson.pk}),
            {"title": "Duplicate quiz", "description": ""},
        )
        self.assertRedirects(response, first_quiz.get_absolute_url())
        self.assertEqual(Quiz.objects.filter(lesson=lesson).count(), 1)
        self.assertTrue(Quiz.objects.filter(pk=first_quiz.pk).exists())
