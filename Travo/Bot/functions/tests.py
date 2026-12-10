from django.contrib.auth.hashers import check_password
from django.test import TestCase

from .models import infotable


class RegistrationTests(TestCase):
    def setUp(self):
        self.payload = {
            "fullname": "Synthetic Test",
            "email": "sample@example.invalid",
            "mobile": "0000000000",
            "password": "sample-test-passphrase-23",
        }

    def test_form_renders_on_both_urls(self):
        for url in ("/reg/", "/register/"):
            with self.subTest(url=url):
                self.assertContains(self.client.get(url), 'method="POST"')

    def test_both_urls_create_a_record_with_a_hashed_password(self):
        for i, url in enumerate(("/reg/", "/register/")):
            with self.subTest(url=url):
                email = f"sample{i}@example.invalid"
                response = self.client.post(url, {**self.payload, "email": email}, follow=True)
                self.assertRedirects(response, "/register/")
                self.assertContains(response, "Registration completed.")
                profile = infotable.objects.get(email=email)
                self.assertNotEqual(profile.password, self.payload["password"])
                self.assertTrue(check_password(self.payload["password"], profile.password))

    def test_duplicate_email_is_rejected(self):
        self.client.post("/register/", self.payload)
        response = self.client.post("/reg/", {**self.payload, "email": self.payload["email"].upper()})
        self.assertContains(response, "This email is already registered.", status_code=400)
        self.assertEqual(infotable.objects.count(), 1)

    def test_invalid_payload_does_not_create_a_profile(self):
        response = self.client.post("/register/", {**self.payload, "email": "invalid"})
        self.assertContains(response, "Enter a valid email address.", status_code=400)
        self.assertEqual(infotable.objects.count(), 0)
