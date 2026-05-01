from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Q, Avg, Count
from .models import Student, Attendance, Mark
from .forms import StudentForm, AttendanceForm, MarkForm
import datetime


# ─── AUTH ────────────────────────────────────────────────────────────────────

def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ─── DASHBOARD ───────────────────────────────────────────────────────────────

@login_required
def dashboard(request):
    total_students = Student.objects.count()
    today = datetime.date.today()
    present_today = Attendance.objects.filter(date=today, status='Present').count()
    absent_today = Attendance.objects.filter(date=today, status='Absent').count()
    recent_students = Student.objects.order_by('-enrolled_date')[:5]
    departments = Student.objects.values('department').annotate(count=Count('id'))

    context = {
        'total_students': total_students,
        'present_today': present_today,
        'absent_today': absent_today,
        'recent_students': recent_students,
        'departments': departments,
        'today': today,
    }
    return render(request, 'dashboard.html', context)


# ─── STUDENTS ────────────────────────────────────────────────────────────────

@login_required
def student_list(request):
    query = request.GET.get('q', '')
    students = Student.objects.all()
    if query:
        students = students.filter(
            Q(name__icontains=query) |
            Q(roll_number__icontains=query) |
            Q(department__icontains=query)
        )
    return render(request, 'students/student_list.html', {'students': students, 'query': query})


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    attendances = student.attendances.all()[:10]
    marks = student.marks.all()
    total_days = student.attendances.count()
    present_days = student.attendances.filter(status='Present').count()
    attendance_percent = round((present_days / total_days * 100), 1) if total_days > 0 else 0
    context = {
        'student': student,
        'attendances': attendances,
        'marks': marks,
        'attendance_percent': attendance_percent,
        'present_days': present_days,
        'total_days': total_days,
    }
    return render(request, 'students/student_detail.html', context)


@login_required
def student_add(request):
    form = StudentForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student added successfully!')
        return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Add Student'})


@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, request.FILES or None, instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('student_detail', pk=pk)
    return render(request, 'students/student_form.html', {'form': form, 'title': 'Edit Student'})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')
    return render(request, 'students/student_confirm_delete.html', {'student': student})


# ─── ATTENDANCE ──────────────────────────────────────────────────────────────

@login_required
def attendance_view(request):
    today = datetime.date.today()
    students = Student.objects.all()
    date_str = request.GET.get('date', str(today))
    try:
        selected_date = datetime.date.fromisoformat(date_str)
    except ValueError:
        selected_date = today

    existing = {a.student_id: a.status for a in Attendance.objects.filter(date=selected_date)}

    if request.method == 'POST':
        for student in students:
            status = request.POST.get(f'status_{student.id}', 'Absent')
            Attendance.objects.update_or_create(
                student=student, date=selected_date,
                defaults={'status': status}
            )
        messages.success(request, f'Attendance saved for {selected_date}!')
        return redirect('attendance')

    context = {
        'students': students,
        'selected_date': selected_date,
        'existing': existing,
    }
    return render(request, 'students/attendance.html', context)


# ─── MARKS ───────────────────────────────────────────────────────────────────

@login_required
def marks_view(request):
    students = Student.objects.all()
    selected_student = None
    marks = []
    pk = request.GET.get('student')
    if pk:
        selected_student = get_object_or_404(Student, pk=pk)
        marks = selected_student.marks.all()
    return render(request, 'students/marks.html', {
        'students': students,
        'selected_student': selected_student,
        'marks': marks,
    })


@login_required
def mark_add(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = MarkForm(request.POST or None)
    if form.is_valid():
        mark = form.save(commit=False)
        mark.student = student
        mark.save()
        messages.success(request, 'Marks added successfully!')
        return redirect('marks_view')
    return render(request, 'students/mark_form.html', {'form': form, 'student': student})


@login_required
def mark_delete(request, pk):
    mark = get_object_or_404(Mark, pk=pk)
    student_pk = mark.student.pk
    mark.delete()
    messages.success(request, 'Mark deleted.')
    return redirect('marks_view')
