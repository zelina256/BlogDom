from django.shortcuts import render
from .models import *
from django.core.paginator import Paginator


# Create your views here.
def kryefaqja(request):
    return render(request, "kryefaqja/kryefaqja.html")


def blog(request):
    articles = Article.objects.all().order_by("-id")
    paginator = Paginator(articles, 6)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    context = {"articles": articles, "page_obj": page_obj}
    return render(request, "blog.html", context)


import random


def article(request, slug):
    articles = Article.objects.all()
    articleInfo = Article.objects.get(article_slug=slug)
    items = list(articles)
    if len(items) > 1:
        random_items = random.sample(items, 3)
    else:
        random_items = random.sample(items, 1)
    context = {
        "articleInfo": articleInfo,
        "articles": articles,
        "same_training": random_items,
    }
    return render(request, "articleNew.html", context)
