from django.core.paginator import Paginator
from django.shortcuts import render
from django.http import HttpResponse

def paginate(request, query):
    paginator = Paginator(query, 10)
    page_number = request.GET.get("page")
    try:
        page_object = paginator.get_page(page_number)       
    except Paginator.InvalidPage:
        return HttpResponse('Page does not exist. <a href = "/questions/">Go to main page</a>')
    return page_object
