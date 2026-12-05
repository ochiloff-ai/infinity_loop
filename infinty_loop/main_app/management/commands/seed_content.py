from django.core.management.base import BaseCommand

from main_app.models import Service, Testimonial

SERVICES = [
    {'title': 'Web Development', 'icon': 'fas fa-code', 'order': 1,
     'description': 'We build fast websites and web apps with Python and Django, from landing pages to admin panels.'},
    {'title': 'Data Analysis', 'icon': 'far fa-chart-bar', 'order': 2,
     'description': 'We clean your data, find what matters and show it in simple reports and dashboards.'},
    {'title': 'Security', 'icon': 'fas fa-fingerprint', 'order': 3,
     'description': 'Safe logins, protected data and regular updates, so your users can trust your product.'},
    {'title': 'Support', 'icon': 'far fa-comment-alt', 'order': 4,
     'description': 'We answer quickly and keep your site running after launch.'},
]

TESTIMONIALS = [
    {'name': 'Aziz Karimov', 'role': 'Shop owner', 'photo': 'img/testimonial-img-02.jpg',
     'text': 'Our online store was ready in two weeks and the admin panel is very easy to use.'},
    {'name': 'Malika Rahimova', 'role': 'Marketing manager', 'photo': 'img/testimonial-img-01.jpg',
     'text': 'The sales report helped us understand which products really sell.'},
    {'name': 'Emily Clark', 'role': 'Startup founder', 'photo': 'img/testimonial-img-03.jpg',
     'text': 'Clear communication and clean code. We will work together again.'},
    {'name': 'Dilnoza Usmonova', 'role': 'Designer', 'photo': 'img/testimonial-img-04.jpg',
     'text': 'They turned my design into a working website exactly as I imagined.'},
]


class Command(BaseCommand):
    help = 'Add demo services and testimonials'

    def handle(self, *args, **options):
        for data in SERVICES:
            Service.objects.get_or_create(title=data['title'], defaults=data)
        for data in TESTIMONIALS:
            Testimonial.objects.get_or_create(name=data['name'], defaults=data)
        self.stdout.write(self.style.SUCCESS(
            f'Done. Services: {Service.objects.count()}, testimonials: {Testimonial.objects.count()}'
        ))
