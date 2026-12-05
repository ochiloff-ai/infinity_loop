# Infinite Loop

A one-page company website built with **Django**. The page content (services and client testimonials) comes from the database and can be edited in the Django admin. The contact form saves messages so the admin can read them.

Front-end template: [Infinite Loop by Tooplate](https://www.tooplate.com).

## Features

- Services and testimonials loaded from the database
- Hide a testimonial without deleting it (`is_active`)
- Working contact form:
  - checks email format
  - message must be at least 10 characters
  - success message after sending
- Admin panel: edit content, read messages, mark them as read
- `seed_content` command to add demo content
- Tests for the page and the contact form

## Tech

Python, Django, SQLite, Bootstrap 4, jQuery

## How to run

```bash
git clone https://github.com/ochiloff-ai/infinity_loop.git
cd infinity_loop
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt

cd infinty_loop
python manage.py migrate
python manage.py seed_content    # demo services and testimonials
python manage.py createsuperuser # for the admin panel
python manage.py runserver
```

Open http://127.0.0.1:8000 for the site and http://127.0.0.1:8000/admin for the admin panel.

## Run tests

```bash
cd infinty_loop
python manage.py test
```

## Project structure

```
infinty_loop/
  infinty_loop/       settings and main urls
  main_app/
    models.py         Service, Testimonial, ContactMessage
    forms.py          ContactForm
    views.py          home page + contact form
    templates/        index.html
    static/           css, js, images
    management/commands/seed_content.py
    tests.py
```

## Next ideas

- Send an email to the admin when a new message arrives
- Manage gallery images from the admin
