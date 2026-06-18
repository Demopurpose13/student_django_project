from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def home(request):
    return render(request, 'index.html')

#View to add a new student
@login_required
def add_student(request):

    if request.method == 'POST':

        student = Student.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            department=request.POST.get('department'),
            address=''
        )

        messages.success(
            request,
            f"Student '{student.name}' added successfully!"
        )

        return redirect('students')

    return render(request, 'form.html')

#View to display all students
@login_required
def students(request):

    students = Student.objects.all()

    return render(
        request,
        'students.html',
        {'students': students}
    )


#Edit student logic
@login_required
def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':

        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.department = request.POST.get('department')

        student.save()
        messages.success(request,
                        f"student_name = '{student.name}' updated successfully!")

        return redirect('students')

    return render(
        request,
        'edit_student.html',
        {'student': student}
    )

#delete student logic
@login_required
def delete_student(request, id):

    student = Student.objects.get(id = id)
    student_name = student.name
    student.delete()
    messages.success(request,
                     f"Student '{student_name}' deleted successfully!")
    return redirect('students')

#User Registration Logic
def register(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        User.objects.create_user(
            username=username,
            email=email,
            password=password)
        
        messages.success(request, "Registration successful! Please login to continue.")
        return redirect('register')
    
    return render(request, 'register.html')

#Login Logic 
def login(request):
    
    if request.method =='POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        

        if user:
            auth_login(request, user)
            messages.success(request, "Login successful!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'login.html')

#Dashboard Logic
@login_required
def dashboard(request):
    return render(request, 'dashbord.html')

#Logout Logic
@login_required
def logout(request):
    auth_logout(request)
    messages.success(request, "You have been logged out. Please login again to continue.")
    return redirect('login')