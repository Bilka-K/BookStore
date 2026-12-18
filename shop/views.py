from django.shortcuts import render


books = [
    {
        "title": "Storytelling Workbook",
        "author": "James Squarespace",
        "genre": "Fantasy",
        "price": "810",
        "cover": "0% 0%",
    },
    {
        "title": "Stupore e Tremori",
        "author": "Amélie Nothomb",
        "genre": "Romance",
        "price": "700",
        "cover": "50% 0%",
    },
    {
        "title": "Milk and Honey",
        "author": "Rupi Kaur",
        "genre": "Romance",
        "price": "685",
        "cover": "100% 0%",
    },
    {
        "title": "The Picture of Dorian Gray",
        "author": "Oscar Wilde",
        "genre": "Fantasy",
        "price": "250",
        "cover": "0% 50%",
    },
    {
        "title": "The Vampyres",
        "author": "Christopher Frayling",
        "genre": "Adventure",
        "price": "750",
        "cover": "50% 50%",
    },
    {
        "title": "The Rubáiyát",
        "author": "Omar Khayyám",
        "genre": "Adventure",
        "price": "420",
        "cover": "100% 50%",
    },
    {
        "title": "Blue Hours",
        "author": "M. Sato",
        "genre": "Science fiction",
        "price": "930",
        "cover": "0% 100%",
    },
    {
        "title": "Matt",
        "author": "A. Hale",
        "genre": "Adventure",
        "price": "560",
        "cover": "50% 100%",
    },
    {
        "title": "Red Orbit",
        "author": "L. Vega",
        "genre": "Science fiction",
        "price": "1.250",
        "cover": "100% 100%",
    },
]


def index(request):
    return render(request, "shop/index.html", {"books": books})
