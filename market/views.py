from django.shortcuts import render
from django.http import HttpResponse
from .models import Product , Category

# Create your views here.


def get_products(request):
    # context = Product.objects.all()
    all_products = Product.objects.all()
    categories = Category.objects.all()

    return render(request , "market.html" , {"product":all_products , "categories":categories})



def detail(request,id):
    product_id = id    
    product = Product.objects.get(id=product_id)
    return render(request ,"detail.html" , {"product":product})




def search_product(request):
    query = request.GET.get("query")
    product = Product.objects.filter(name__contains=query)

    return render(request , "results.html" , context={"results":product})


def filter_product(request):

    cat_id = request.GET.get("category")

    if cat_id != '0':
        natija = Product.objects.filter(category=cat_id)
    else:
        natija = Product.objects.all()
    
    categories = Category.objects.all()

    return render(request , "market.html" , {"product":natija , "categories":categories})


