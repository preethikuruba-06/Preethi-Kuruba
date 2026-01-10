from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout, login
from django.contrib.auth.forms import UserCreationForm
from .models import Student, Course

# ================= AUTH =================
def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'core/signup.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

# ================= DASHBOARD =================
@login_required
def dashboard(request):
    context = {
        'student_count': Student.objects.count(),
        'course_count': Course.objects.count(),
    }
    return render(request, 'core/dashboard.html', context)

# ================= STUDENTS =================
@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student_list.html', {'students': students})

@login_required
def add_student(request):
    courses = Course.objects.all()
    if request.method == 'POST':
        Student.objects.create(
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            age=request.POST.get("age"),
            course_id=request.POST.get("course")
        )
        return redirect('student_list')
    return render(request, 'core/add_student.html', {'courses': courses})

@login_required
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    courses = Course.objects.all()
    if request.method == 'POST':
        student.full_name = request.POST.get('full_name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.course_id = request.POST.get('course')
        student.save()
        return redirect('student_list')
    return render(request, 'core/edit_student.html', {'student': student, 'courses': courses})

@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

# ================= COURSES =================
@login_required
def course_list(request):
    if request.method == "POST":
        Course.objects.create(name=request.POST.get("name"))
        return redirect('course_list')
    courses = Course.objects.all()
    return render(request, 'core/course_list.html', {'courses': courses})

@login_required
def delete_course(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('course_list')

def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'core/signup.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

# ================= DASHBOARD =================
@login_required
def dashboard(request):
    context = {
        'student_count': Student.objects.count(),
        'course_count': Course.objects.count(),
    }
    return render(request, 'core/dashboard.html', context)

# ================= STUDENTS =================
@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'core/student_list.html', {'students': students})

@login_required
def add_student(request):
    courses = Course.objects.all()
    if request.method == 'POST':
        Student.objects.create(
            full_name=request.POST.get("full_name"),
            email=request.POST.get("email"),
            age=request.POST.get("age"),
            course_id=request.POST.get("course")
        )
        return redirect('student_list')
    return render(request, 'core/add_student.html', {'courses': courses})

@login_required
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    courses = Course.objects.all()
    if request.method == 'POST':
        student.full_name = request.POST.get('full_name')
        student.email = request.POST.get('email')
        student.age = request.POST.get('age')
        student.course_id = request.POST.get('course')
        student.save()
        return redirect('student_list')
    return render(request, 'core/edit_student.html', {'student': student, 'courses': courses})

@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

# ================= COURSES =================
@login_required
def course_list(request):
    if request.method == "POST":
        Course.objects.create(name=request.POST.get("name"))
        return redirect('course_list')
    courses = Course.objects.all()
    return render(request, 'core/course_list.html', {'courses': courses})

@login_required
def delete_course(request, id):
    course = get_object_or_404(Course, id=id)
    course.delete()
    return redirect('course_list')


