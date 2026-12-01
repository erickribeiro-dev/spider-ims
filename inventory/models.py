from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=128, unique=True)
    description = models.TextField(max_length=512, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Categories"

    def get_absolute_url(self):
        """Return the category list page URL for this category (used after create/update)."""
        return reverse("inventory:category_list")

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    name = models.CharField(max_length=128)
    sku = models.CharField(max_length=64, unique=True)
    quantity = models.PositiveIntegerField(default=0)
    reorder_level = models.PositiveIntegerField(default=0)
    price = models.DecimalField(decimal_places=2, max_digits=10, validators=[MinValueValidator(Decimal("0.00"))])

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]
    
    @property
    def is_low_stock(self):
        """Return True if quantity is at or below reorder_level."""
        return self.quantity <= self.reorder_level

    def get_absolute_url(self):
        """Return the detail page URL for this product (used after create/update)."""
        return reverse("inventory:product_detail", kwargs={"pk": self.pk})
    
    def __str__(self):
        return self.name
