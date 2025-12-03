
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages

def login_view(request):
    return render(request, 'accounts/login.html')

def signup_success(request):
    return render(request, 'accounts/signupsuccesss.html')
def student_dashboard(request):
    return render(request, 'accounts/student_dashboard.html')


from django.shortcuts import render, redirect
from .forms import SignupForm
from django.contrib.auth.hashers import make_password

def signup(request):
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        en=student(fullname=full_name, email=email, passsword= password, confirm_password=confirm_password )
        en.save()
    return render(request, 'signup')
def signup(request):
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        en=student(fullname=full_name, email=email, passsword= password, confirm_password=confirm_password )
        en.save()
    return render(request, 'accounts/signup.html')


