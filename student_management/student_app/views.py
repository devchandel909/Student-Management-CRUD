from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Course, Student
from .serializers import CourseSerializer, StudentSerializer

# ------------------------------------
# Create course api
#-------------------------------------

class CreateCourseView(APIView):
    
    def post(self,request):
        serializer = CourseSerializer(data=request.data)
        if serializer.is_valid():
            course = Course.objects.create                     (
             course_name = serializer.validated_data['course_name'],
             description = serializer.validated_data['description'],
             amount = serializer.validated_data['amount'],
             duration = serializer.validated_data['duration'], 
            )
            return Response(
                {
                    'message': 'Course Created Successfully',
                    'data': CourseSerializer(course).data
                },
                status=status.HTTP_201_CREATED
            )
        return Response(
            
                serializer.errors 
                
            )
            
            
            
            
#--------------------------------------------------------------------------------------
  
  #get all data 
                
#--------------------------------------------------------------------------------------    
            
class Course_get_All_APIView(APIView) :
    def get(self,request):
        course=Course.objects.all()
        serializer=CourseSerializer(course,many=True)
        
        return Response({"data":serializer.data},status=status.HTTP_200_OK)
    
class CourseSingleAPIView(APIView):
    def get(self,request,pk):
        
        try:
            course = Course.objects.get(id=pk)
        except Course.DoesNotExist:
            return Response({"message":"Course not found "},status=status.HTTP_404_NOT_FOUND)
        
        serializer=CourseSerializer(course)
        return Response({"Data":serializer.data},status = status.HTTP_200_OK)
    

  
class CourseUpdateAPIView(APIView):
    
    def put(self,request,pk):
        try:
            course = Course.objects.get(id=pk)
        except Course.DoesNotExist:
            return Response({"message": "Course does not exist"},status=status.HTTP_404_NOT_FOUND)
        
    
        serializer = CourseSerializer(course,data=request.data)
        if serializer.is_valid():
            course.course_name = serializer.validated_data['course_name']
            course.description = serializer.validated_data['description']
            course.amount= serializer.validated_data['amount']
            course.duration= serializer.validated_data['duration']
            
            course.save()
            return Response({
                "message":"course data updated succesfully",
                "data":CourseSerializer(course).data
                })
            
        return Response(serializer.errors)
    
class CourseSingleDataUpdateAPIView(APIView):

    def patch(self, request, pk):
        try:
            course = Course.objects.get(id=pk)
        except Course.DoesNotExist:

            return Response(
                {"message": "Course does not exist"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CourseSerializer(
            course,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            if 'course_name' in serializer.validated_data:
                course.course_name = serializer.validated_data['course_name']

            if 'description' in serializer.validated_data:
                course.description = serializer.validated_data['description']

            if 'amount' in serializer.validated_data:
                course.amount = serializer.validated_data['amount']

            if 'duration' in serializer.validated_data:
                course.duration = serializer.validated_data['duration']

            course.save()

            return Response(
                {
                    "message": f"Course id {pk} updated successfully",
                    "data": CourseSerializer(course).data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    


    
class CourseDeleteAPIView(APIView):
    
    
    def delete(self,request,pk):
        try:
            course=Course.objects.get(id=pk)
        except Course.DoesNotExist:
            return Response({"message":"Course not found"},status=status.HTTP_404_NOT_FOUND)
        
        course.delete()
        return Response({"message":"deleted succesfully"},status=status.HTTP_200_OK)
            
            
            
#___________________________________________________________
            
#STUDENT API VIEW

#_____________________________________________________________




#----------------------- CREATE -------------------------------------
 
 #  CREATE STUDENT DATA
 
 #------------------------------------------------------------

class StudentCreateAPIView(APIView):
    def post(self,request):
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            student=Student.objects.create(
                
                name= serializer.validated_data['name'],
                email=serializer.validated_data['email'],
                contact=serializer.validated_data['contact'],
                address=serializer.validated_data['address'],
                course=serializer.validated_data['course']
             )
            
            
            return Response(
                {
                "message":"student created succesfully",
                "student_info":StudentSerializer(student).data
                }
                ,status=status.HTTP_201_CREATED
                )
            
        return Response(serializer.errors)

  
#----------------------- READ -------------------------------------
 
 #  GET ALL  student DATA
 
 #------------------------------------------------------------           
    
class StudentGetAPIView(APIView):
    def get(self,request):
        obj = Student.objects.all()
        serializer=StudentSerializer(obj,many=True)
        return Response(
    {
        "message": "get all student data",
        "data": serializer.data
    },
    status=status.HTTP_200_OK
)

class GetSingleStudent(APIView):
    def get(self,request,pk):
        try:
            obj= Student.objects.get(id=pk)
            serializer= StudentSerializer(obj)
        except Student.DoesNotExist:
            return Response({"message":f"get information of student who has id :{pk}",
                             
                             "data": serializer.data
                             
                             },
                            
                            
                            )
    
#----------------------- UPDATE -------------------------------------
 
 #   ALL student DATA UPDATED
 
 #------------------------------------------------------------ 

class Student_All_Data_UpdateAPIView(APIView):
    def put(self,request,pk):
        try:
              obj = Student.objects.get(id=pk)
        except Student.DoesNotExist:
            return Response({"message":"wrong id "},status=status.HTTP_404_NOT_FOUND)
        
        serializer=StudentSerializer(obj,data=request.data)
        if serializer.is_valid():
            obj.name=serializer.validated_data['name']
            obj.email=serializer.validated_data['email']
            obj.contact=serializer.validated_data['contact']
            obj.address=serializer.validated_data['address']
            obj.save()
            return Response({
                "message":"data updated succesfully",
                "student_data":StudentSerializer(obj).data
                
                
            })
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    

#------------------------------------------------------------
 
 #  SINGLE student UPDATED
 
 #------------------------------------------------------------ 
    
    
    
class Student_Single_data_Update(APIView):
    def patch(self,request,pk):
        try:
            obj=Student.objects.get(id=pk)
        except Student.DoesNotExist:
            return Response({"message":"data does not exist"},status=status.HTTP_404_NOT_FOUND)
        
        serializer=StudentSerializer(obj,data=request.data,partial=True)
        if serializer.is_valid():
            if 'name' in serializer.validated_data:
                obj.name = serializer.validated_data['name']

            if 'email' in serializer.validated_data:
                obj.email = serializer.validated_data['email']

            if 'contact' in serializer.validated_data:
                obj.contact = serializer.validated_data['contact']

            if 'address' in serializer.validated_data:
                obj.address = serializer.validated_data['address']

            obj.save()

            return Response({"message":f"id: {pk} updated succesfully"},status=status.HTTP_200_OK)
            
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
 
 #----------------------- DELETE -------------------------------------
 
 #student Deleted
 
 #------------------------------------------------------------ 
  
  
    
class StudentDeleteAPIView(APIView):
    def delete(self,request,pk):
        try:
            obj=Student.objects.get(id=pk)
        except Student.DoesNotExist:
              return Response({"message":" wrong id does not exist"},status=status.HTTP_404_NOT_FOUND)
          
            
        obj.delete()
        return Response({"message":"data deleted Succesfully deleted"},status=status.HTTP_200_OK)


class CourseStudent(APIView):
    def get(self,request,pk):
        try: 
            course_obj=Course.objects.get(id=pk)           
        except Course.DoesNotExist:
            return Response({"message":"course not found"},status=status.HTTP_404_NOT_FOUND)
        
        students=course_obj.students.all()
        serializer= StudentSerializer(students,many=True)
        students_name=students.values_list('name',flat=True)
        return Response({
            "Course Name":course_obj.course_name,
             "Total Students ": students.count(),
             "students_name":students_name,
            "Students": serializer.data   
           
            
            
        },status=status.HTTP_200_OK)

  
  
  
  
  
  
  
  
  
  
  
    


'''
class CourseCreate(APIView):
    def post(self,request):
        serializer=CourseSerializer(data=request.data)
        if serializer.is_valid():
            obj=Course.objects.create(
                course_name = serializer.validated_data['course_name'],
                description = serializer.validated_data['description'],
                amount = serializer.validated_data['amount'],
                duration = serializer.validated_data['duration'],
                )
            return Response(
                {
                    
                "message":"data created succesfully",
                "data":CourseSerializer(obj).data
                
                },
                
                status=status.HTTP_201_CREATED
                
                            )  
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
    
class CourseGetAllData(APIView):
    def get(self,request):
        obj = Course.objects.all()
        serializer=CourseSerializer(obj,many=True)

          
        return Response({"message":" get all Courses data "},serializer.data,status=status.HTTP_200_OK)
        
        

class Course_get_single_data(APIView):
    def get(self,request,pk):
        try:
            obj=Course.objects.get(id=pk)
        except Course.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        serializer=CourseSerializer(obj)
        return Response(serializer.data)
            


 class CourseCreateAPIView(APIView):

    def post(self, request):

        serializer = CourseSerializer(data=request.data)

        if serializer.is_valid():

            course = Course.objects.create(

                course_name = serializer.validated_data['course_name'],

                description = serializer.validated_data['description'],

                amount = serializer.validated_data['amount'],

                duration = serializer.validated_data['duration']
            )

            return Response(
                {
                    'message': 'Course Created Successfully',
                    'data': CourseSerializer(course).data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        




status.HTTP_200_OK
status.HTTP_201_CREATED
HTTP_404_NOT_FOUND
HTTP_400_BAD_REQUEST




'''
'''
class CreateStudentAPIview(APIView):
    def post(self,request):
        
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            student=Student.objects.create(
                name = serializer.validated_data['name'],
                email=serializer.validated_data['email'],
                contact=serializer.validated_data['contact'],
                address=serializer.validated_data['address'],
                            )
            return Response({"message":"student created succesfully"},status=status.HTTP_201_CREATED)
    
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
            
'''

#----------------------------_____________-------------__________--------------|
#-----------------------==============-------------============================                                                                               

'''
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Course, Student
from .serializers import CourseSerializer, StudentSerializer


# ------------------------------------
# CREATE COURSE API
# ------------------------------------

class CourseCourseView(APIView):

    def post(self, request):

        serializer = CourseSerializer(data=request.data)

        if serializer.is_valid():

            course = Course.objects.create(
                course_name=serializer.validated_data['course_name'],
                description=serializer.validated_data['description'],
                amount=serializer.validated_data['amount'],
                duration=serializer.validated_data['duration'],
            )

            return Response(
                {
                    'message': 'Course Created Successfully',
                    'data': CourseSerializer(course).data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ------------------------------------------------------------
# GET ALL COURSES
# ------------------------------------------------------------

class CourseListAPIView(APIView):

    def get(self, request):

        course = Course.objects.all()

        serializer = CourseSerializer(course, many=True)

        return Response(
            {
                "message": "All Courses Data",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


# ------------------------------------------------------------
# GET SINGLE COURSE
# ------------------------------------------------------------

class CourseSingleAPIView(APIView):

    def get(self, request, pk):

        try:
            course = Course.objects.get(id=pk)

        except Course.DoesNotExist:

            return Response(
                {"message": "Course Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CourseSerializer(course)

        return Response(
            {
                "message": "Single Course Data",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


# ------------------------------------------------------------
# UPDATE COURSE
# ------------------------------------------------------------

class CourseUpdateAPIView(APIView):

    def put(self, request, pk):

        try:
            course = Course.objects.get(id=pk)

        except Course.DoesNotExist:

            return Response(
                {"message": "Course Does Not Exist"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CourseSerializer(course, data=request.data)

        if serializer.is_valid():

            course.course_name = serializer.validated_data['course_name']
            course.description = serializer.validated_data['description']
            course.amount = serializer.validated_data['amount']
            course.duration = serializer.validated_data['duration']

            course.save()

            return Response(
                {
                    "message": "Course Updated Successfully",
                    "data": CourseSerializer(course).data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ------------------------------------------------------------
# DELETE COURSE
# ------------------------------------------------------------

class DeleteAPIView(APIView):

    def delete(self, request, pk):

        try:
            course = Course.objects.get(id=pk)

        except Course.DoesNotExist:

            return Response(
                {"message": "Course Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        course.delete()

        return Response(
            {"message": "Deleted Successfully"},
            status=status.HTTP_204_NO_CONTENT
        )


# ============================================================
# STUDENT API VIEW
# ============================================================


# ------------------------------------------------------------
# CREATE STUDENT
# ------------------------------------------------------------

class StudentCreateAPIView(APIView):

    def post(self, request):

        serializer = StudentSerializer(data=request.data)

        if serializer.is_valid():

            student = Student.objects.create(
                name=serializer.validated_data['name'],
                email=serializer.validated_data['email'],
                contact=serializer.validated_data['contact'],
                address=serializer.validated_data['address'],
                course=serializer.validated_data['course']
            )

            return Response(
                {
                    "message": "Student Created Successfully",
                    "student_info": StudentSerializer(student).data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ------------------------------------------------------------
# GET ALL STUDENTS
# ------------------------------------------------------------

class StudentGetAPIView(APIView):

    def get(self, request):

        obj = Student.objects.all()

        serializer = StudentSerializer(obj, many=True)

        return Response(
            {
                "message": "All Students Data",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )


# ------------------------------------------------------------
# FULL UPDATE STUDENT
# ------------------------------------------------------------

class StudentAllDataUpdateAPIView(APIView):

    def put(self, request, pk):

        try:
            obj = Student.objects.get(id=pk)

        except Student.DoesNotExist:

            return Response(
                {"message": "Wrong ID"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = StudentSerializer(obj, data=request.data)

        if serializer.is_valid():

            obj.name = serializer.validated_data['name']
            obj.email = serializer.validated_data['email']
            obj.contact = serializer.validated_data['contact']
            obj.address = serializer.validated_data['address']
            obj.course = serializer.validated_data['course']

            obj.save()

            return Response(
                {
                    "message": "Data Updated Successfully",
                    "student_data": StudentSerializer(obj).data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ------------------------------------------------------------
# PARTIAL UPDATE STUDENT
# ------------------------------------------------------------

class StudentSingleDataUpdate(APIView):

    def patch(self, request, pk):

        try:
            obj = Student.objects.get(id=pk)

        except Student.DoesNotExist:

            return Response(
                {"message": "Data Does Not Exist"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = StudentSerializer(
            obj,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            if 'name' in serializer.validated_data:
                obj.name = serializer.validated_data['name']

            if 'email' in serializer.validated_data:
                obj.email = serializer.validated_data['email']

            if 'contact' in serializer.validated_data:
                obj.contact = serializer.validated_data['contact']

            if 'address' in serializer.validated_data:
                obj.address = serializer.validated_data['address']

            if 'course' in serializer.validated_data:
                obj.course = serializer.validated_data['course']

            obj.save()

            return Response(
                {
                    "message": f"id: {pk} updated successfully",
                    "data": StudentSerializer(obj).data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# ------------------------------------------------------------
# DELETE STUDENT
# ------------------------------------------------------------

class StudentDeleteAPIView(APIView):

    def delete(self, request, pk):

        try:
            obj = Student.objects.get(id=pk)

        except Student.DoesNotExist:

            return Response(
                {"message": "Wrong ID Does Not Exist"},
                status=status.HTTP_404_NOT_FOUND
            )

        obj.delete()

        return Response(
            {"message": "Data Deleted Successfully"},
            status=status.HTTP_200_OK
        )


# ------------------------------------------------------------
# REVERSE ACCESS API
# GET ALL STUDENTS OF A COURSE
# ------------------------------------------------------------

class CourseStudentsAPIView(APIView):

    def get(self, request, pk):

        try:
            course = Course.objects.get(id=pk)

        except Course.DoesNotExist:

            return Response(
                {"message": "Course Not Found"},
                status=status.HTTP_404_NOT_FOUND
            )

        students = course.students.all()

        serializer = StudentSerializer(students, many=True)

        return Response(
            {
                "course_name": course.course_name,
                "total_students": students.count(),
                "students": serializer.data
            },
            status=status.HTTP_200_OK
        )

'''
