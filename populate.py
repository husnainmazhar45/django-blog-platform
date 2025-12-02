import os
import django
import random
from faker import Faker

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from django.contrib.auth.models import User
from blog.models import Post, Category

fake = Faker()

# Optional: create some categories if not already
categories = ['Tech', 'Lifestyle', 'Education']
category_objs = []
for cat in categories:
    category_objs.append(Category.objects.get_or_create(name=cat)[0])

# Create 5 fake users
users = []
for _ in range(5):
    username = fake.user_name()
    email = fake.email()
    user = User.objects.create_user(username=username, email=email, password="password123")
    users.append(user)

# Create 10 posts per user
for user in users:
    for _ in range(10):
        post = Post.objects.create(
            title=fake.sentence(nb_words=6),
            content=fake.paragraph(nb_sentences=5),
            author=user,
            category=random.choice(category_objs),
        )
