from django.core.exceptions import ObjectDoesNotExist
from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm

# Create your views here.  
def studenthome(request):
    students = Student.objects.all()
    return render(request, 'students/studenthome.html', {'students':students})

def student_create(request):   
    if request.method == "POST":
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("student_home")   # adjust to your list view
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {"form": form})

def student_delete(request, id):
    try:
        student = Student.objects.get(id=id)
        student.delete()
    except ObjectDoesNotExist:
        # Optionally log or show a message
        pass
    return redirect("studenthome")   
          