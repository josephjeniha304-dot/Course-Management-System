from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Student, Course, Employee

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name','age','email','city']
        model = Course
        fields =['course','duration','fees']
        model = Employee
        fields =['name','age','email','city','salary','contact']
        

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields =['username','email'] 

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['course', 'duration', 'fees', 'trainer', 'description', 'active']        