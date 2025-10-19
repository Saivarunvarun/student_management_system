from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Student, Marks

def home(request):
    return render(request, 'students/home.html')

# --- Authentication Views ---

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('login')

    return render(request, 'students/login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "You have logged out.")
    return redirect('home')


# --- Student Dashboard ---

@login_required
def dashboard(request):
    try:
        student = Student.objects.get(user=request.user)
        marks = Marks.objects.filter(student=student)
    except Student.DoesNotExist:
        student = None
        marks = []

    return render(request, 'students/dashboard.html', {'student': student, 'marks': marks})



# --- Admin-only Views (same as before) ---

def student_list(request):
    students = Student.objects.select_related('course').all()
    return render(request, 'students/student_list.html', {'students': students})

def marks_list(request):
    marks = Marks.objects.select_related('student').all()
    return render(request, 'students/marks_list.html', {'marks': marks})
