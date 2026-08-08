from django.test import TestCase
from django.urls import reverse
from .models import Contact


class PageViewTests(TestCase):
    def test_home_page_status(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_about_page_status(self):
        response = self.client.get(reverse('about'))
        self.assertEqual(response.status_code, 200)

    def test_contact_page_get(self):
        response = self.client.get(reverse('contact'))
        self.assertEqual(response.status_code, 200)


class ContactFormTests(TestCase):
    def test_contact_form_saves_to_database(self):
        data = {
            'name': 'Ali Khan',
            'email': 'ali@example.com',
            'address': '123 Main Street, Karachi',
            'phone_number': '03001234567',
        }
        response = self.client.post(reverse('contact'), data)
        # Should redirect after successful save
        self.assertEqual(response.status_code, 302)
        self.assertEqual(Contact.objects.count(), 1)
        saved = Contact.objects.first()
        self.assertEqual(saved.name, 'Ali Khan')
        self.assertEqual(saved.email, 'ali@example.com')

    def test_invalid_contact_form_not_saved(self):
        data = {
            'name': '',
            'email': 'not-an-email',
            'address': '',
            'phone_number': '',
        }
        response = self.client.post(reverse('contact'), data)
        self.assertEqual(response.status_code, 200)  # re-renders form with errors
        self.assertEqual(Contact.objects.count(), 0)
