from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import StudentForm
from .models import Student

# Create your views here.

def register_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Congratulations! Registration is successful!")
            return redirect('register_student')
    else:
        form = StudentForm()

    students = Student.objects.all()

    return render(request, 'registration/register.html', {
        'form': form,
        'students': students
    })
