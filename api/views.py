from django.shortcuts import render,get_object_or_404
from django.http import JsonResponse
from students. models import Student
from .serializers import StudentSerializers, Employeeserializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from employees.models import Employee
from django.http import Http404
from rest_framework import mixins,generics,viewsets
# Create your views here.



# def studentsView(request):
#     # students = {
        
#     #     'id':1,
#     #     'name':'swii',
#     #     'age':19,

#     # }
#     # this is static data





#     students =  Student.objects.all()
#     students_list = list(students.values())  # manual serialization
#     print(students)
#     return JsonResponse(students_list,safe=False)    # we set safe= false when the values is not dict


@api_view(['GET','POST'])
def studentsView(request):
    if request.method == 'GET':
     # to get all the data from the student table
     students = Student.objects.all()
     serializer = StudentSerializers(students,many=True)
     return Response(serializer.data , status=status.HTTP_200_OK)
    
    elif request.method=='POST':
       serializer= StudentSerializers(data=request.data)
       if serializer.is_valid():
          serializer.save()
          return Response(serializer.data , status=status.HTTP_201_CREATED)
       print(serializer.errors)
       return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    



@api_view(['GET','PUT','DELETE'])
def studentDetailView(request,  id):
    try:
      student= Student.objects.get(id=id)
    except Student.DoesNotExist:
      return Response(status=status.HTTP_404_NOT_FOUND)
   
    if request.method=='GET':
     serializer= StudentSerializers(student)
     return Response(serializer.data,status=status.HTTP_200_OK)
    
    elif request.method=='PUT':
       serializer=StudentSerializers(student,data=request.data)
       if serializer.is_valid():
          serializer.save()
          return Response(serializer.data,status=status.HTTP_200_OK)
       else:
          return Response(status=status.HTTP_404_NOT_FOUND)
       
    elif request.method=='DELETE':
       student.delete()
       return Response(status=status.HTTP_404_NOT_FOUND)
        
# class Employees(APIView):
#    def get(self,request):
#       employees=Employee.objects.all()
#       serializer=Employeeserializers(employees,many=True)
#       return Response(serializer.data,status=status.HTTP_200_OK)
   

#    def post(self,request):
#       serializer=Employeeserializers(Employees,data=request.data)
#       if serializer.is_valid():
#          serializer.save()
#          return Response(serializer.data,status=status.HTTP_201_CREATED)
#       else:
#          return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)
      

# class EmployeeDetails(APIView) :

#    def get_object(self,pk):
#       try:
#         return Employee.objects.get(pk=pk)
#       except Employee.DoesNotExist:
#          raise Http404


#    def get(self,request,pk):
#       employee = self.get_object(pk)
#       serializer = Employeeserializers(employee)
#       return Response(serializer.data , status=status.HTTP_200_OK)
   
#    def put(self,request,pk):
#       employee = self.get_object(pk)
#       serializer = Employeeserializers(employee,data=request.data)
#       if serializer.is_valid():
#          serializer.save()
#          return Response(serializer.data,status=status.HTTP_200_OK)
#       else:
#          return Response(status=status.HTTP_404_NOT_FOUND)
      

#    def delete(self,request,pk) :
#       employee = self.get_object(pk)
#       employee.delete()
#       return Response(status=status.HTTP_204_NO_CONTENT)



# List and create model mixins

# class Employees(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
#    queryset = Employee.objects.all()
#    serializer_class = Employeeserializers

#    def get(self,request):
#       return self.list(request)
   
#    def post(self,request):
#       return self.create(request)
  
       
# #  Retrive,update and  destroy  model mixins

# class EmployeeDetails(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#    queryset = Employee.objects.all()
#    serializer_class = Employeeserializers

#    def get(self,request,pk):
#       return self.retrieve(request,pk)

#    def put(self,request,pk):
#       return self.update(request,pk)
   
#    def delete(self,request,pk):
#       return self.destroy(pk)
   

   #Generics


# class Employees(generics.ListCreateAPIView)  :
#    queryset = Employee.objects.all()
#    serializer_class = Employeeserializers



# class EmployeeDetails(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = Employeeserializers
#     lookup_field = 'pk'



#viewsets

# class EmployeeViewSet(viewsets.ViewSet):
#    def list(self,request):
#       queryset = Employee.objects.all()
#       serializers = Employeeserializers(queryset, many=True)
#       return Response(serializers.data)

#    def create(self , request):
#       serializers = Employeeserializers(data= request.data)
#       if serializers.is_valid() :
#          serializers.save()
#          return Response(serializers.data , status = status.HTTP_201_CREATED)
#       return  Response(serializers.errors)
   
#    def retrive(self,request,pk=None):
#       employee = get_object_or_404(Employee,pk=pk)
#       serializers = Employeeserializers(employee)
#       return Response(serializers.data , status =status.HTTP_200_OK)
   

#    def update(self,request,pk=None):
#       employee = get_object_or_404(Employee,pk=pk)
#       serializers = Employeeserializers(employee,data=request.data)
#       if serializers.is_valid():
#          serializers.save()
#          return Response(serializers.data,status = status.HTTP_200_OK)
#       return Response(serializers.errors)

   
#    def delete(self,request,pk=None):
#       employee = get_object_or_404(Employee,pk=pk)
#       employee.delete()
#       return Response(status=status.HTTP_204_NO_CONTENT)
   


class EmployeeViewSet(viewsets.ModelViewSet) :
   queryset = Employee.objects.all()  
   serializer_class = Employeeserializers