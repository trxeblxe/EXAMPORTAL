from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import ExamForm


#LOGIN VIEW
def login_view(request):
    print("LOGIN VIEW HIT")
    print("METHOD:", request.method)

    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        print("USER:", user)

        if user is not None:
            login(request, user)
            return redirect('/dashboard/')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


# DASHBOARD
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')


# 📝 EXAM FORM VIEW
@login_required
def exam_form(request):
    if request.method == "POST":
        ExamForm.objects.create(
            full_name=request.POST.get('full_name'),
            course=request.POST.get('course'),
            year=request.POST.get('year'),
            address=request.POST.get('address'),
            phone=request.POST.get('phone'),
        )
        return redirect('/success/')

    return render(request, 'form.html')


# ✅ SUCCESS PAGE
@login_required
def success(request):
    return render(request, 'success.html')


# 🚪 LOGOUT (optional but useful)
def logout_view(request):
    logout(request)
    return redirect('/')