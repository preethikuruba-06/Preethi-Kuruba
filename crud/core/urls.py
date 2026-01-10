from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # AUTH
    path('', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/', views.signup_view, name='signup'),

    # DASHBOARD
    path('dashboard/', views.dashboard, name='dashboard'),

    # STUDENTS
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:id>/', views.edit_student, name='edit_student'),
    path('students/delete/<int:id>/', views.delete_student, name='delete_student'),

    # COURSES
    path('courses/', views.course_list, name='course_list'),
    path('courses/delete/<int:id>/', views.delete_course, name='delete_course'),
]
