from django.db import models
from course_management.models import Course
from accounts.models import User

# Create your models here.
class Review(models.Model):

    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    student=models.ForeignKey(User,on_delete=models.CASCADE,related_name="student")
    feedback=models.CharField(max_length=200)
    rating=models.CharField(max_length=100)

