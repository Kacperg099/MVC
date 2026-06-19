import os
import django
import requests

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'library_project.settings')
django.setup()

from catalog.models import Book, Author, Category

def fetch_books():
    print("Łączę się z darmowym Open Library API...")
    queries = ['fantasy', 'programming']
    
    for q in queries:
        url = f"https://openlibrary.org/search.json?q={q}&limit=15"
        response = requests.get(url)
        
        if response.status_code != 200:
            print(f"Błąd API: {response.status_code}")
            continue
            
        data = response.json()
        docs = data.get('docs', [])
        
        category_name = "Fantasy" if q == "fantasy" else "IT"
        category, _ = Category.objects.get_or_create(name=category_name)

        for doc in docs:
            title = doc.get('title')
            authors = doc.get('author_name', [])
            year = doc.get('first_publish_year', 2000)

            if title and authors:
                author_full = authors[0].split(' ')
                first_name = author_full[0]
                last_name = " ".join(author_full[1:]) if len(author_full) > 1 else ""

                author, _ = Author.objects.get_or_create(first_name=first_name, last_name=last_name)
                book, created = Book.objects.get_or_create(
                    title=title[:200],
                    author=author,
                    publication_year=year
                )
                if created:
                    book.categories.add(category)
                    print(f"Dodano: {title}")

if __name__ == '__main__':
    fetch_books()
    print("Gotowe!")