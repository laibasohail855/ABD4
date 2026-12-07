import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from ABD.models import Author
from django.db.models import Count

authors = Author.objects.annotate(
    total_books=Count('books')
)

for author in authors:
    print(author.name, ":", author.total_books, "books")