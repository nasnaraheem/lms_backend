"""
URL configuration for lms_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from accounts.views import TrainerSignUpView
from rest_framework.authtoken.views import ObtainAuthToken
from accounts.views import TrainerProfileRetriveUpdateView
from course_management.views import CourseListCreateView
from course_management.views import CourseRetriveUpdateDeleteView
from module_management.views import ModuleCreateView
from module_management.views import ModuleRetriveUpdateDeleteView
from lesson_management.views import LessonCreateView
from lesson_management.views import LessonRetrieveUpdateDestroyView
from accounts.views import StudentSignUpView
from accounts.views import StudentProfileRetrieveUpdateView
from enrollment_management.views import EnrollmentList
from enrollment_management.views import EnrollmentCreateView
from review_management.views import ReviewListView
from review_management.views import ReviewCreateView

urlpatterns = [
    path('admin/', admin.site.urls),

    #===accounts=======

    path("trainer/signup/",TrainerSignUpView.as_view()),

    path("token/",ObtainAuthToken.as_view()),

    path("trainer/profile/",TrainerProfileRetriveUpdateView.as_view()),

    #===course=====
    path("courses/",CourseListCreateView.as_view()),
    path("courses/<int:pk>/",CourseRetriveUpdateDeleteView.as_view()),

     #module
    path("course/<int:pk>/module/",ModuleCreateView.as_view()),
    path("module/<int:pk>/",ModuleRetriveUpdateDeleteView.as_view()),

     #lesson
    path("module/<int:pk>/lesson/",LessonCreateView.as_view()),
    path("lesson/<int:pk>/",LessonRetrieveUpdateDestroyView.as_view()),

    #student
    path("student/signup/",StudentSignUpView.as_view()),
    path("student/profile/",StudentProfileRetrieveUpdateView.as_view()),

    #enrollment
    path("enrollments/",EnrollmentList.as_view()),
    path("course/<int:pk>/enrollment/",EnrollmentCreateView.as_view()),

    #review
    path("review/",ReviewListView.as_view()),
    path("course/<int:pk>/review/",ReviewCreateView.as_view()),
]
