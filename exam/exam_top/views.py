from django.shortcuts import render

# Create your views here.

def exam_top(request):
    return render(request, 'exam_top/exam_top.html')