from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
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

class ProductCreateView(SuccessMessageMixin, generic.CreateView):
    model = Product
    fields = ["category", "name", "sku", "quantity", "reorder_quantity", "price"]
    # Uncomment to redirect to the product list instead of get_absolute_url():
    # success_url = reverse_lazy("inventory:product_list")
    success_message = 'Created product: "%(name)s" (%(sku)s).'

class ProductUpdateView(SuccessMessageMixin, generic.UpdateView):
    model = Product
    fields = ["category", "name", "sku", "quantity", "reorder_quantity", "price"]
    # Uncomment to redirect to the product list instead of get_absolute_url():
    # success_url = reverse_lazy("inventory:product_list")
    success_message = 'Updated product: "%(name)s" (%(sku)s).'

class ProductDeleteView(generic.DeleteView):
    model = Product
    success_url = reverse_lazy("inventory:product_list")

    def form_valid(self, form):
        product_name = self.object.name
        product_sku = self.object.sku
        response = super().form_valid(form)
        messages.success(self.request, f'Deleted product "{product_name}" ({product_sku})')
        return response
    