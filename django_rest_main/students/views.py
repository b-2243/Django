from django.shortcuts import render
from django.http import HttpResponse


def students(requests):
    print("hello word")
    return HttpResponse('<h1>hello bhaumik</h1>')
