import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from ABD.models import Author

author = Author.objects.get(id=1)

print("Author Name:", author.name)
print("Birth Date:", author.birth_date)
print("Country:", author.country)

print("Books Written:")

for book in author.books.all():
    print(book.title)