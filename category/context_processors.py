# importing the category link for the categories to be fetched from the database
from .models import Category


def menu_links(request):
    links = Category.objects.all()
    return dict(links=links)
