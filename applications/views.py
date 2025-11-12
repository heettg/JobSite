from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def signup_selection(request):
    return render(request, 'signup.html')

def student_signup(request):
    return render(request, 'signup_s.html')

def recruiter_signup(request):
    return render(request, 'signup_r.html')

def login_page(request):
    return render(request, 'login.html')


