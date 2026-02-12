from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def first_view(request):
    html = """
    
    <h1>Hello Django\nHow're you Django</h1>
    <h2>Main</h2>
    <a href="second/"> second page >> </a>

    """
    return HttpResponse(html)

def second_view(request):
    html = """
    
    <h1>Second page</h1>
    <h2>Second session</h2>
    <a href="/"> << First page </a>


    """
    return HttpResponse(html)