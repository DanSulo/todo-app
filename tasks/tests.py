from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskModelTests(TestCase):
    def test_str_returns_title(self):
        task = Task.objects.create(title="Kup mleko")
        self.assertEqual(str(task), "Kup mleko")

    def test_new_task_is_not_done_and_medium_priority(self):
        task = Task.objects.create(title="Zadanie")
        self.assertFalse(task.is_done)
        self.assertEqual(task.priority, Task.Priority.MEDIUM)

class TaskViewTests(TestCase):
    def setUp(self):
        self.task = Task.objects.create(title="Pierwsze zadanie")

    def test_list_shows_tasks(self):
        response = self.client.get(reverse("tasks:task_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Pierwsze zadanie")

    def test_create_task(self):
        response = self.client.post(
            reverse("tasks:task_create"),
            {"title": "Nowe zadanie", "priority": Task.Priority.HIGH},
        )
        self.assertRedirects(response, reverse("tasks:task_list"))
        self.assertTrue(Task.objects.filter(title="Nowe zadanie").exists())

    def test_create_task_without_title_shows_error(self):
        response = self.client.post(
            reverse("tasks:task_create"),
            {"title": "", "priority": Task.Priority.LOW},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Task.objects.count(), 1)

    def test_update_task(self):
        self.client.post(
            reverse("tasks:task_update", args=[self.task.pk]),
            {"title": "Zmieniony tytuł", "priority": Task.Priority.LOW},
        )
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, "Zmieniony tytuł")

    def test_toggle_marks_task_as_done(self):
        self.client.post(reverse("tasks:task_toggle", args=[self.task.pk]))
        self.task.refresh_from_db()
        self.assertTrue(self.task.is_done)

    def test_toggle_rejects_get(self):
        response = self.client.get(reverse("tasks:task_toggle", args=[self.task.pk]))
        self.assertEqual(response.status_code, 405)

    def test_done_list_shows_only_done_tasks(self):
        Task.objects.create(title="Zrobione zadanie", is_done=True)
        response = self.client.get(reverse("tasks:task_done_list"))
        self.assertContains(response, "Zrobione zadanie")
        self.assertNotContains(response, "Pierwsze zadanie")

    def test_delete_task(self):
        response = self.client.post(reverse("tasks:task_delete", args=[self.task.pk]))
        self.assertRedirects(response, reverse("tasks:task_list"))
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())

    def test_edit_form_shows_due_date_in_iso_format(self):
        self.task.due_date = date(2026, 12, 24)
        self.task.save()
        response = self.client.get(reverse("tasks:task_update", args=[self.task.pk]))
        self.assertContains(response, 'value="2026-12-24"')
