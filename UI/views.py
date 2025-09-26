from django.shortcuts import render
from store.models import Product


# Create your views here.
def home(request):
    # query to select all products to display in the template
    products = Product.objects.all().filter(is_available=True)
    context = {
        'products': products,
    }
    return render(request, 'index.html', context)
