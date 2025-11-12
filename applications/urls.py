from django.urls import path
from . import views


urlpatterns = [
 path('', views.home, name='home'),
    path('signup/', views.signup_selection, name='signup'),
    path('signup/student/', views.student_signup, name='student_signup'),
    path('signup/recruiter/', views.recruiter_signup, name='recruiter_signup'),
    path('login/', views.login_page, name='login'),
]

