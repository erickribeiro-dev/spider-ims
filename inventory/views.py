from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import F, Q
from django.db.models.deletion import ProtectedError
from django.urls import reverse_lazy
from django.views import generic

from .models import Category, Product


# region Product views


class ProductListView(generic.ListView):
    SORT_FIELDS = {
        "created_at": ("created_at", "pk"),
        "-created_at": ("-created_at", "-pk"),
        "name": ("name", "pk"),
        "-name": ("-name", "-pk"),
        "price": ("price", "pk"),
        "-price": ("-price", "-pk"),
    }

    context_object_name = "products"
    paginate_by = 50

    def _get_filters(self):
        """Return the user's selected filters from the request's GET parameters."""
        return {
            "q": self.request.GET.get("q", "").strip(),
            "stock": self.request.GET.get("stock", "").strip(),
            "sort": self.request.GET.get("sort", "").strip(),
        }

    def get_queryset(self):
        """Filter products by search query and stock level, and apply sorting."""
        queryset = Product.objects.select_related("category")
        filters = self._get_filters()

        # Filter by product name or SKU
        if filters["q"]:
            queryset = queryset.filter(Q(name__icontains=filters["q"]) | Q(sku__icontains=filters["q"]))
        
        # Filter by stock level
        if filters["stock"] == "low":
            queryset = queryset.filter(quantity__lte=F("reorder_level"))
        elif filters["stock"] == "normal":
            queryset = queryset.filter(quantity__gt=F("reorder_level"))

        # Sort by name, date or price
        sort_by = filters["sort"]
        ordering = self.SORT_FIELDS.get(sort_by, self.SORT_FIELDS["-created_at"])
        return queryset.order_by(*ordering)

    def get_context_data(self, **kwargs):
        """Add the filter and sort parameters to the template context."""
        context = super().get_context_data(**kwargs)
        filters = self._get_filters()
        context["query"] = filters["q"]
        context["stock"] = filters["stock"]
        context["sort"] = filters["sort"]
        return context


class ProductDetailView(generic.DetailView):
    queryset = Product.objects.select_related("category")
    context_object_name = "product"


class ProductCreateView(SuccessMessageMixin, generic.CreateView):
    model = Product
    fields = ["category", "name", "sku", "quantity", "reorder_level", "price"]
    success_message = 'Created product: "%(name)s" (%(sku)s).'
    # Uncomment to redirect to the product list instead of get_absolute_url():
    # success_url = reverse_lazy("inventory:product_list")


class ProductUpdateView(SuccessMessageMixin, generic.UpdateView):
    model = Product
    fields = ["category", "name", "sku", "quantity", "reorder_level", "price"]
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


# endregion Product views


# region Category views


class CategoryListView(generic.ListView):
    model = Category
    context_object_name = "categories"
    paginate_by = 50

    def get_queryset(self):
        """Filter categories by name or description if a search query is provided."""
        queryset = Category.objects.all()
        q = self.request.GET.get("q", "").strip()
        if q:
            queryset = queryset.filter(Q(name__icontains=q) | Q(description__icontains=q))
        return queryset
    
    def get_context_data(self, **kwargs):
        """Add the search query string to the template context."""
        context = super().get_context_data(**kwargs)
        context["query"] = self.request.GET.get("q", "").strip()
        return context


class CategoryCreateView(SuccessMessageMixin, generic.CreateView):
    model = Category
    fields = ["name", "description"]
    # Uncomment to redirect to the category list instead of get_absolute_url():
    # success_url = reverse_lazy("inventory:category_list")
    success_message = 'Created category: "%(name)s".'


class CategoryUpdateView(SuccessMessageMixin, generic.UpdateView):
    model = Category
    fields = ["name", "description"]
    # Uncomment to redirect to the category list instead of get_absolute_url():
    # success_url = reverse_lazy("inventory:category_list")
    success_message = 'Updated category: "%(name)s".'


class CategoryDeleteView(generic.DeleteView):
    model = Category
    success_url = reverse_lazy("inventory:category_list")

    def get_context_data(self, **kwargs):
        """Add products assigned to the category to the template context."""
        context = super().get_context_data(**kwargs)
        context["products"] = self.object.products.all()
        return context

    def form_valid(self, form):
        """Delete the category if unreferenced, or re-render with an error message on ProtectedError."""
        category_name = self.object.name
        try:
            response = super().form_valid(form)
        except ProtectedError:
            messages.error(self.request, f'"{category_name}" cannot be deleted because products are assigned to it.')
            return self.render_to_response(self.get_context_data(form=form))

        messages.success(self.request, f'Deleted category "{category_name}"')
        return response

# endregion Category views
