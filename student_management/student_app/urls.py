from django.urls import path
from .views import *

urlpatterns=[
    
    path('courses/create/',CreateCourseView.as_view() , name="course_create"),
    path('courses/all/', Course_get_All_APIView.as_view(),name="get_all_courses_info" ),
    path('courses/<int:pk>/',CourseSingleAPIView.as_view() , name="get_single_course_info"),
    path('courses/update/<int:pk>/',CourseUpdateAPIView.as_view() ,name="update" ),
    path('courses/partial_update/<int:pk>/',CourseSingleDataUpdateAPIView.as_view() ,name="partial_update" ),
    path('courses/delete/<int:pk>/',  CourseDeleteAPIView.as_view(),name="delete" ),
    
    
    
    path('students/create/',StudentCreateAPIView.as_view(),name="create_student"),
    path('students/all/',StudentGetAPIView.as_view(),name="get_all_students_info"),
    path('students/<int:pk>/',GetSingleStudent.as_view(),name="get_single_student_info"),
    path('students/update/<int:pk>/',Student_All_Data_UpdateAPIView.as_view(),name="update_student"),
    path('students/single_update/<int:pk>/',Student_Single_data_Update.as_view(),name="partial_update_student"),
    path('students/delete/<int:pk>/',StudentDeleteAPIView.as_view(),name="delete_student"),
    
    
    
    
    
    
]