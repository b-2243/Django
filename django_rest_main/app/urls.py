from django.urls import path
from . import views

urlpatterns = [
    # path("students/",views.studentviews),
    # path("students/<int:pk>/",views.studentDetailsviews),

    path('employee/',views.Employees.as_view()),
    path('employee/<int:pk>/',views.Employeesdetails.as_view()),

]