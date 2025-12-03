from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from student.models import student

def signup(request):
    if request.method == "POST":
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        en=student(fullname=full_name, email=email, passsword= password, confirm_password=confirm_password= confirm_password )
        en.save()
    return render(request, 'signup')

# def login_view(request):
    # return render(request, 'login')

def signup_success(request):
    return render(request, 'signup_success')




from django.shortcuts import render, redirect
from .forms import LoginForm
from django.contrib.auth import authenticate, login


def login_view(request):
    form = LoginForm(request.POST or None)
    if request.method == 'POST':
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=usesrname, password=password)
            if user:
                username or password.")
    return render(request, 'login')



"""from django.shortcuts import render, redirect
from .forms import StudentSignupForm

def signup_view(request):
    if request.method == 'POST':
        form = StudentSignupForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            # Hash password before saving
            from django.contrib.auth.hashers import make_password
            student.password = make_password(form.cleaned_data['password'])
            student.save()
            return redirect('signup_success')
    else:
        form = StudentSignupForm()
    return render(request, 'signup', {'form': form})"""





