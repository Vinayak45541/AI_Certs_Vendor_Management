from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Course
from .serializers import CourseSerializer
from common.utils import get_object_or_none


class CourseListCreateAPIView(APIView):

    def get(self, request):
        courses = Course.objects.filter(is_active=True)
        serializer = CourseSerializer(courses, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CourseSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class CourseDetailAPIView(APIView):

    def get(self, request, pk):

        course = get_object_or_none(Course, pk)

        if not course:
            return Response({"error": "Course not found"}, status=404)

        serializer = CourseSerializer(course)
        return Response(serializer.data)

    def put(self, request, pk):

        course = get_object_or_none(Course, pk)

        if not course:
            return Response({"error": "Course not found"}, status=404)

        serializer = CourseSerializer(course, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def patch(self, request, pk):

        course = get_object_or_none(Course, pk)

        if not course:
            return Response({"error": "Course not found"}, status=404)

        serializer = CourseSerializer(course, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):

        course = get_object_or_none(Course, pk)

        if not course:
            return Response({"error": "Course not found"}, status=404)

        course.delete()

        return Response({"message": "Course deleted"}, status=204)