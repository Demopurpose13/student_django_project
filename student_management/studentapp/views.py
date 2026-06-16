from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def home(request):
    return render(request, 'index.html')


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


def students(request):

    students = Student.objects.all()

    return render(
        request,
        'students.html',
        {'students': students}
    )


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


def delete_student(request, id):

    student = Student.objects.get(id = id)
    student.delete()
    return redirect('students')
