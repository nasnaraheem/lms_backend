from rest_framework import serializers
from review_management.models import Review
from course_management.models import Course
from course_management.serializers import CourseSerializer

class ReviewSerializer(serializers.ModelSerializer):

    class Meta:
        model= Review
        fields="__all__"
        read_only_fields=["id","student","course"]

    def get_course(self,obj):
    
        course_object=Course.objects.get(id=obj.course.id)
        serializer_instance=CourseSerializer(course_object)
        return serializer_instance.data