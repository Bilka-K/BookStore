from django.contrib import admin
from .models import Book, Category, Location


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "price", "category", "location", "is_flash_sale")
    list_filter = ("category", "location", "is_flash_sale")
    search_fields = ("title", "author")


admin.site.register(Category)
admin.site.register(Location)
