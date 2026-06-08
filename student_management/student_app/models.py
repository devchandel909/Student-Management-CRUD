from django.db import models


# COURSE MODEL
class Course(models.Model):

    course_name = models.CharField(max_length=100)

    description = models.TextField()

    amount = models.IntegerField()

    duration = models.IntegerField()


    def __str__(self):
        return self.course_name




# STUDENT MODEL
class Student(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    contact = models.CharField(max_length=15)

    address = models.TextField()

    # One student can enroll only one course
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='students'
    )


    def __str__(self):
        return self.name