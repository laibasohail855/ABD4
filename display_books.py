import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from ABD.models import Book

books = Book.objects.all()

print("All Books:")

for book in books:
    print("ID:", book.id)
    print("Title:", book.title)
    print("Author:", book.author)
    print("Published Date:", book.published_date)
    print("ISBN:", book.isbn)
    print("-------------------")