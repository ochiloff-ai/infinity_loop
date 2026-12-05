from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, Service, Testimonial


class HomePageTest(TestCase):
    def setUp(self):
        Service.objects.create(title='Web Development', description='We build websites', icon='fas fa-code')
        Testimonial.objects.create(name='Aziz', role='Shop owner', text='Great work!')
        Testimonial.objects.create(name='Hidden Person', role='Old client', text='Old review', is_active=False)

    def test_home_page_works(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_services_are_shown(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Web Development')

    def test_only_active_testimonials_are_shown(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'Great work!')
        self.assertNotContains(response, 'Hidden Person')


class ContactFormTest(TestCase):
    def test_valid_message_is_saved(self):
        data = {'name': 'Ali', 'email': 'ali@example.com', 'message': 'I need a website for my shop.'}
        response = self.client.post(reverse('home'), data)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().email, 'ali@example.com')

    def test_success_message_after_redirect(self):
        data = {'name': 'Ali', 'email': 'ali@example.com', 'message': 'I need a website for my shop.'}
        response = self.client.post(reverse('home'), data, follow=True)
        self.assertContains(response, 'Your message was sent')

    def test_bad_email_is_rejected(self):
        data = {'name': 'Ali', 'email': 'not-an-email', 'message': 'I need a website for my shop.'}
        response = self.client.post(reverse('home'), data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_short_message_is_rejected(self):
        data = {'name': 'Ali', 'email': 'ali@example.com', 'message': 'hi'}
        response = self.client.post(reverse('home'), data)
        self.assertContains(response, 'Message is too short')
        self.assertEqual(ContactMessage.objects.count(), 0)
