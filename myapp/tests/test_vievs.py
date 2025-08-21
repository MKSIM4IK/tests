from django.test import TestCase
from django.urls import reverse

class MyViewsTest(TestCase):
    def test_greeting(self):
        response = self.client.get(reverse('greeting'))
        self.assertEqual(response.status_code, 200)
        self.assertIn("Привіт", response.json().get("повідомлення"))

    def test_calculate_sum(self):
        response = self.client.get(reverse('sum') + '?a=5&b=7')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json().get("сума"), 12)

    def test_status(self):
        response = self.client.get(reverse('status'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json().get("стан"), "успішно")

    def test_items_list(self):
        response = self.client.get(reverse('items'))
        self.assertEqual(response.status_code, 200)
        self.assertIn("яблуко", response.json().get("товари"))

    def test_error_message(self):
        response = self.client.get(reverse('error'))
        self.assertEqual(response.status_code, 400)
        self.assertIn("помилка", response.json())
