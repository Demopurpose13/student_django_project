from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required


def home(request):
    return render(request, 'index.html')

@login_required
def add_student(request):

    if request.method == 'POST':

        Student.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            department=request.POST.get('department'),
            address=''  # Required because your model contains address
        )

        return redirect('students')

    return render(request, 'form.html')

@login_required
def students(request):

    students = Student.objects.all()

    return render(
        request,
        'students.html',
        {'students': students}
    )

@login_required
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.department = request.POST.get('department')

        student.save()

        return redirect('students')

    return render(
        request,
        'edit_student.html',
        {'student': student}
    )

@login_required
def delete_student(request, id):

    student = Student.objects.get(id = id)
    student.delete()
    return redirect('students')

def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        User.objects.create_user(
            username=username,
            email=email,
            password=password)
        return redirect('login')
    
    return render(request, 'register.html')


def login(request):
    
    if request.method =='POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            auth_login(request, user)
            return redirect('dashboard')
    return render(request, 'login.html')

@login_required
def dashboard(request):
    return render(request, 'dashbord.html')

@login_required
def logout(request):
    auth_logout(request)
    return redirect('login')