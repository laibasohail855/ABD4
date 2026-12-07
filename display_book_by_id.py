import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from ABD.models import Book

book_id = 1

try:
    book = Book.objects.get(pk=book_id)

    print("Book Details:")
    print("ID:", book.id)
    print("Title:", book.title)
    print("Author:", book.author)
    print("Published Date:", book.published_date)
    print("ISBN:", book.isbn)

except Book.DoesNotExist:
    print("Book not found!")