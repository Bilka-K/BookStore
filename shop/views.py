from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Book, Category, Location

PRICE_RANGES = {
    "1": (200_000, 900_000, "Rp 200 rb – Rp 900 rb"),
    "2": (900_000, 3_500_000, "Rp 900 rb – Rp 3.5 jt"),
}


def index(request):
    books = Book.objects.select_related("category", "location")
    cats = request.GET.getlist("cat")
    locs = request.GET.getlist("loc")
    price = request.GET.get("price", "")
    q = request.GET.get("q", "").strip()

    if cats:
        books = books.filter(category__name__in=cats)
    if locs:
        books = books.filter(location__name__in=locs)
    if price in PRICE_RANGES:
        low, high, _ = PRICE_RANGES[price]
        books = books.filter(price__gte=low, price__lte=high)
    if q:
        books = books.filter(title__icontains=q) | books.filter(author__icontains=q)

    return render(request, "shop/index.html", {
        "books": books.distinct(),
        "categories": Category.objects.all(),
        "locations": Location.objects.all(),
        "price_ranges": [(k, v[2]) for k, v in PRICE_RANGES.items()],
        "sel_cats": cats, "sel_locs": locs, "sel_price": price, "q": q,
        "cart_count": sum(request.session.get("cart", {}).values()),
    })


@require_POST
def add_to_cart(request, pk):
    book = get_object_or_404(Book, pk=pk)
    cart = request.session.get("cart", {})
    cart[str(book.pk)] = cart.get(str(book.pk), 0) + 1
    request.session["cart"] = cart
    return redirect(request.POST.get("next") or "index")
