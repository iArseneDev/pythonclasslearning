from django.http import HttpResponse
from django.shortcuts import render

def student_list(request):
    return render(request, 'students/index.html')

def student_create(request):
    return HttpResponse("Create a student")

def student_detail(request, id):
    return HttpResponse(f"Student ID: {id}")

def student_edit(request, id):
    return HttpResponse(f"Edit student: {id}")

def student_delete(request, id):
    return HttpResponse(f"Delete student: {id}")