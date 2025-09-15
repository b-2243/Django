from django.shortcuts import render
from django.http import JsonResponse
# from students.models import Students
from employee.models import Employee
from . serializer import studentSerializer,EmployeeSerializer
from rest_framework.response import Response
from rest_framework import status,mixins,generics
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from django.http import Http404
# Create your views here.

## function based views    


# def studentviews(requests):
#     students = Students.objects.all()
#     print(students.values())
#     students_list = list(students.values())
#     return JsonResponse(students_list,safe=False)

# @api_view(['GET', 'POST'])
# def studentviews(request):
#     if request.method == 'GET':

#         students = Students.objects.all()
#         serializer = studentSerializer(students, many=True)
#         return Response(serializer.data,status=status.HTTP_200_OK)
    
#     elif request.method == 'POST':

#         serializer = studentSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_201_CREATED)
#         print(serializer.errors)
#         Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


# @api_view(['GET','PUT','DELETE'])
# def studentDetailsviews(request,pk):
#     try:
#         students = Students.objects.get(pk=pk)
#     except Students.DoesNotExist:
#         return Response(status=status.HTTP_404_NOT_FOUND)    
#     # get
#     if request.method == 'GET':
#         serializer = studentSerializer(students)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#     # update
#     elif request.method == "PUT":
#         serializer = studentSerializer(students, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data,status=status.HTTP_200_OK)
#         else:
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#     # delete  
#     elif request.method == "DELETE":
#         students.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    



## class based views    

# class Employees(APIView):
#     def get(self, request):
#         employee = Employee.objects.all()
#         serializer = EmployeeSerializer(employee, many=True)
#         return Response(serializer.data, status=status.HTTP_200_OK)
    
#     def post(self,request):
#         emply_serializer = EmployeeSerializer(data = request.data)
#         if emply_serializer.is_valid():
#             emply_serializer.save()
#             return Response(emply_serializer.data,status=status.HTTP_201_CREATED)
#         return Response(emply_serializer.errors,status=status.HTTP_400_BAD_REQUEST)

# class Employeesdetails(APIView):
#     def get_object(self,pk):
#         try:
#             return Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             raise Http404

#     def get(self,request,pk):
#         employee = self.get_object(pk)
#         emply_serializer = EmployeeSerializer(employee)
#         return Response(emply_serializer.data,status=status.HTTP_200_OK)


#     def put(self,request,pk):
#         employee = self.get_object(pk)
#         emply_serializer = EmployeeSerializer(employee,data=request.data)
#         if emply_serializer.is_valid():
#             emply_serializer.save()
#             return Response(emply_serializer.data,status=status.HTTP_200_OK)
#         else:
#             return Response(emply_serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
#     def delete(self,request,pk):
#         employee = self.get_object(pk)
#         employee.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)



# Mixins

# Mixin = small reusable class that adds extra functionality to Django views.

# In Django, a Mixin is a reusable piece of code (usually a class) that you can add to your views to provide extra functionality without writing it again and again.


# In Django REST Framework (DRF) (and in programming generally), a mixin is a reusable class that provides some specific functionality, which you can add to your own views without writing the same code again.

# Common DRF mixins:

# CreateModelMixin → .create() method (POST)

# ListModelMixin → .list() method (GET all)

# RetrieveModelMixin → .retrieve() method (GET one)

# UpdateModelMixin → .update() method (PUT/PATCH)

# DestroyModelMixin → .destroy() method (DELETE)


# class Employees(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer

#     def get(self,request):
#         return self.list(request)
    
#     def post(self,request):
#         return self.create(request)
    

# class Employeesdetails(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,generics.GenericAPIView):
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer
       
#     def get(self,request,pk):
#         return self.retrieve(request,pk)
    
#     def put(self,request,pk):
#         return self.update(request,pk)
    
#     def delete(self,request,pk):
#         return self.destroy(request,pk)
    

## generics

class Employees(generics.ListCreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer




class Employeesdetails(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    lookup_field='pk'