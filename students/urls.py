from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Students
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_add, name='student_add'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/<int:pk>/edit/', views.student_edit, name='student_edit'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),

    # Attendance
    path('attendance/', views.attendance_view, name='attendance'),

    # Marks
    path('marks/', views.marks_view, name='marks_view'),
    path('marks/add/<int:pk>/', views.mark_add, name='mark_add'),
    path('marks/delete/<int:pk>/', views.mark_delete, name='mark_delete'),
]
