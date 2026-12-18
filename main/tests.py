from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from main.models import Experience, Skills


class MainTest(TestCase):
    def setUp(self):
        self.experience = Experience.objects.create(
            title="PBP Teaching Assistant",
            description="Help students understand web development.",
            category="part-time",
        )
        self.skill = Skills.objects.create(
            title="Python Programming",
            description="Building backend apps and solving algorithmic problems with Python.",
            category="intermediate",
        )
        self.regular_user = User.objects.create_user(username="reader", password="password123")
        self.editor_user = User.objects.create_user(username="editor", password="password123")
        editor_group, _ = Group.objects.get_or_create(name="Editor")
        self.editor_user.groups.add(editor_group)
        self.owner_user = User.objects.create_superuser(
            username="owner", email="owner@example.com", password="password123"
        )

    def test_main_url_is_accessible(self):
        response = self.client.get(reverse("main:show_main"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "index.html")
        self.assertContains(response, f'href="{reverse("main:show_experience")}"')
        self.assertContains(response, f'href="{reverse("main:show_skills")}"')

    def test_nonexistent_page_returns_404(self):
        response = self.client.get("/a-page-that-does-not-exist/")
        self.assertEqual(response.status_code, 404)

    def test_experience_model(self):
        self.assertEqual(str(self.experience), "PBP Teaching Assistant")
        self.assertEqual(self.experience.category, "part-time")
        self.assertTrue(self.experience.is_ongoing)

    def test_skills_model(self):
        self.assertEqual(str(self.skill), "Python Programming")
        self.assertEqual(self.skill.category, "intermediate")
        self.assertTrue(self.skill.is_ongoing)

    def test_completed_experience_and_skills(self):
        self.experience.ended_at = timezone.now()
        self.experience.save()
        self.skill.ended_at = timezone.now()
        self.skill.save()
        self.assertFalse(self.experience.is_ongoing)
        self.assertFalse(self.skill.is_ongoing)

    def test_anonymous_redirects_to_login(self):
        for url in [
            reverse("main:create_skills"),
            reverse("main:edit_skill", args=[self.skill.id]),
            reverse("main:delete_skills", args=[self.skill.id]),
            reverse("main:toggle_star", args=[self.skill.id]),
        ]:
            resp = self.client.post(url)
            self.assertEqual(resp.status_code, 302)
            self.assertIn("/login/", resp["Location"])

    def test_regular_user_permissions_and_star(self):
        self.client.force_login(self.regular_user)
        self.assertEqual(self.client.get(reverse("main:create_skills")).status_code, 403)
        self.assertEqual(self.client.get(reverse("main:edit_skill", args=[self.skill.id])).status_code, 403)
        self.assertEqual(self.client.post(reverse("main:delete_skills", args=[self.skill.id])).status_code, 403)

        resp = self.client.post(reverse("main:toggle_star", args=[self.skill.id]))
        self.assertRedirects(resp, reverse("main:show_skills"))
        self.assertEqual(self.skill.starred_by.count(), 1)

        self.client.post(reverse("main:toggle_star", args=[self.skill.id]))
        self.assertEqual(self.skill.starred_by.count(), 0)

    def test_editor_permissions(self):
        self.client.force_login(self.editor_user)
        self.assertEqual(self.client.get(reverse("main:create_skills")).status_code, 403)
        self.assertEqual(self.client.post(reverse("main:delete_skills", args=[self.skill.id])).status_code, 403)
        self.assertEqual(self.client.get(reverse("main:edit_skill", args=[self.skill.id])).status_code, 200)

        resp = self.client.post(
            reverse("main:edit_skill", args=[self.skill.id]),
            {"title": "Python 3", "description": "Updated", "category": "advanced"},
        )
        self.assertRedirects(resp, reverse("main:show_skills"))
        self.skill.refresh_from_db()
        self.assertEqual(self.skill.title, "Python 3")

    def test_owner_permissions(self):
        self.client.force_login(self.owner_user)
        resp = self.client.post(
            reverse("main:create_skills"),
            {"title": "Django", "description": "Web framework", "category": "advanced"},
        )
        self.assertRedirects(resp, reverse("main:show_skills"))
        created = Skills.objects.get(title="Django")

        del_resp = self.client.post(reverse("main:delete_skills", args=[created.id]))
        self.assertRedirects(del_resp, reverse("main:show_skills"))
        self.assertFalse(Skills.objects.filter(pk=created.id).exists())

    def test_json_endpoints_no_sensitive_fields(self):
        resp = self.client.get(reverse("main:get_skills_json"))
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp["Content-Type"], "application/json")
        self.assertNotContains(resp, "starred_by")
        self.assertNotContains(resp, "password")
