from django.urls import reverse_lazy
from django.views import generic

from .models import Product


class ProductListView(generic.ListView):
    queryset = Product.objects.select_related("category")
    template_name = "inventory/product_list.html"
    context_object_name = "products"
    paginate_by = 50

class ProductDetailView(generic.DetailView):
    queryset = Product.objects.select_related("category")
    template_name = "inventory/product_detail.html"
    context_object_name = "product"

class ProductCreateView(generic.CreateView):
    model = Product
    fields = ["category", "name", "sku", "quantity", "reorder_quantity", "price"]
    # Uncomment to redirect to the product list instead of get_absolute_url():
    # success_url = reverse_lazy("inventory:product_list")

class ProductUpdateView(generic.UpdateView):
    model = Product
    fields = ["category", "name", "sku", "quantity", "reorder_quantity", "price"]
    # Uncomment to redirect to the product list instead of get_absolute_url():
    # success_url = reverse_lazy("inventory:product_list")

class ProductDeleteView(generic.DeleteView):
    model = Product
    success_url = reverse_lazy("inventory:product_list")
    