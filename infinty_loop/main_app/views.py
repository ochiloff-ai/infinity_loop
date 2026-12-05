from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import Service, Testimonial


def home(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your message was sent. We will reply soon.')
            return redirect('/#contact')
    else:
        form = ContactForm()

    context = {
        'services': Service.objects.all(),
        'testimonials': Testimonial.objects.filter(is_active=True),
        'form': form,
    }
    return render(request, 'index.html', context)
