from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def calc(request, a, b):
    return HttpResponse(f"結果：{a * b}")