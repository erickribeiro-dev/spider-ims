from django.contrib import admin

from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "description"]
    search_fields = ["name", "description"]
    search_help_text = "Search by name or description"

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "sku", "category", "quantity", "reorder_quantity", "price"]
    list_filter = ["category"]
    search_fields = ["name", "sku"]
    search_help_text = "Search by name or SKU"
