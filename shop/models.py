from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name


class Location(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=120)
    author = models.CharField(max_length=80)
    price = models.PositiveIntegerField(help_text="Price in rupiah")
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=4.0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="books")
    location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name="books")
    color_from = models.CharField(max_length=7, default="#6e4a2a")
    color_to = models.CharField(max_length=7, default="#2a1a10")
    is_flash_sale = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    @property
    def price_display(self):
        return "Rp " + f"{self.price:,}".replace(",", ".")
