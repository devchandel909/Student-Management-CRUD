from rest_framework import serializers
from .models import Course, Student



# COURSE SERIALIZER
class CourseSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    course_name = serializers.CharField(max_length=100)

    description = serializers.CharField()

    amount = serializers.IntegerField()

    duration = serializers.IntegerField()



# STUDENT SERIALIZER
class StudentSerializer(serializers.Serializer):

    id = serializers.IntegerField(read_only=True)

    name = serializers.CharField(max_length=100)

    email = serializers.EmailField()

    contact = serializers.CharField(max_length=15)

    address = serializers.CharField()

    course = serializers.IntegerField()