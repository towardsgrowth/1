from rest_framework.views import APIView
from .models import Instructor, Course
from .pagination import Pagination
from .serializer import CourseSerializer, InstructorSerializer
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveUpdateDestroyAPIView

# --------------------------------------Instructors----------------------------------------------------------------------
class InstructorListApiView(ListAPIView):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer
    pagination_class = Pagination

class CreateInstructorApiView(CreateAPIView):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer

class InstructorDetailUpdateDeleteApiView(RetrieveUpdateDestroyAPIView):
    queryset = Instructor.objects.all()
    serializer_class = InstructorSerializer
# ------------------------------------------------Courses---------------------------------------------------------------
class CourseListCreateAPIView(APIView):
    serializer_class = CourseSerializer

    def get(self, request):
        courses = Course.objects.all()
        paginator = Pagination()
        paginated_courses = paginator.paginate_queryset(courses, request)
        serializer = self.serializer_class(paginated_courses, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        data = {
            "status": True,
            "message": "Course created successfully!",
            "data": serializer.data
        }
        return Response(data, status=status.HTTP_201_CREATED)



class CourseDetailAPIView(APIView):
    serializer_class = CourseSerializer

    def get_object(self, pk):
        try:
            return Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            return None

    def get(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.serializer_class(course)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.serializer_class(course, data=request.data, partial=False)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        data = {
            "status": True,
            "message": "Course updated successfully!",
            "data": serializer.data
        }
        return Response(data, status=status.HTTP_200_OK)

    def patch(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        serializer = self.serializer_class(course, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        data = {
            "status": True,
            "message": "Course partially updated!",
            "data": serializer.data
        }
        return Response(data, status=status.HTTP_200_OK)

    def delete(self, request, pk):
        course = self.get_object(pk)
        if not course:
            return Response({"detail": "Course not found."}, status=status.HTTP_404_NOT_FOUND)
        course.delete()
        data = {
            "status": True,
            "message": "Course deleted successfully!"
        }
        return Response(data, status=status.HTTP_204_NO_CONTENT)








