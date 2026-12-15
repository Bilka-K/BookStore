from django.core.management.base import BaseCommand
from shop.models import Book, Category, Location

BOOKS = [
    ("Storytelling Workbook", "James Squarespace", 810000, "4.2", "Fantasy", "Yogyakarta", "#3f7a8c", "#1c3f52"),
    ("Stupore e Tremori", "Amélie Nothomb", 1700000, "4.8", "Romance", "Yogyakarta", "#d9c77a", "#8a7430"),
    ("Milk and Honey", "Rupi Kaur", 685000, "5.0", "Romance", "Yogyakarta", "#c99a63", "#6e4a2a"),
    ("The Picture of Dorian Gray", "Oscar Wilde", 250000, "4.5", "Fantasy", "Yogyakarta", "#7a1f2b", "#2a0c12"),
    ("The Vampyres", "Christopher Frayling", 2750000, "4.7", "Adventure", "Yogyakarta", "#41506b", "#1a2233"),
    ("The Rubáiyát", "Omar Khayyám", 420000, "5.0", "Adventure", "Jakarta", "#6f8f73", "#2f4a3a"),
    ("Blue Hours", "M. Sato", 930000, "4.5", "Science fiction", "Semarang", "#4a6fb5", "#1d2d55"),
    ("Matt", "A. Hale", 560000, "4.0", "Adventure", "Palembang", "#f2c800", "#b88f00"),
    ("Red Orbit", "L. Vega", 1250000, "4.5", "Science fiction", "Jakarta", "#d1603d", "#6b2a1a"),
]


class Command(BaseCommand):
    help = "Fill the database with demo books"

    def handle(self, *args, **options):
        for name in ["Adventure", "Fantasy", "Science fiction", "Romance"]:
            Category.objects.get_or_create(name=name)
        for name in ["Yogyakarta", "Jakarta", "Semarang", "Palembang"]:
            Location.objects.get_or_create(name=name)
        for t, a, p, r, c, l, c1, c2 in BOOKS:
            Book.objects.update_or_create(title=t, defaults=dict(
                author=a, price=p, rating=r, color_from=c1, color_to=c2,
                category=Category.objects.get(name=c), location=Location.objects.get(name=l)))
        self.stdout.write(self.style.SUCCESS(f"Books in database: {Book.objects.count()}"))
