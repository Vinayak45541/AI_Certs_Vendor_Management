from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import CourseCertificationMapping
from .serializers import CourseCertificationMappingSerializer
from common.utils import get_object_or_none


class CourseCertificationMappingListCreateAPIView(APIView):

    def get(self, request):

        course_id = request.query_params.get("course_id")

        mappings = CourseCertificationMapping.objects.filter(is_active=True)

        if course_id:
            mappings = mappings.filter(course_id=course_id)

        serializer = CourseCertificationMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    def post(self, request):

        serializer = CourseCertificationMappingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class CourseCertificationMappingDetailAPIView(APIView):

    def get(self, request, pk):

        mapping = get_object_or_none(CourseCertificationMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = CourseCertificationMappingSerializer(mapping)
        return Response(serializer.data)

    def put(self, request, pk):

        mapping = get_object_or_none(CourseCertificationMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = CourseCertificationMappingSerializer(mapping, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def patch(self, request, pk):

        mapping = get_object_or_none(CourseCertificationMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = CourseCertificationMappingSerializer(mapping, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):

        mapping = get_object_or_none(CourseCertificationMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        mapping.delete()

        return Response({"message": "Mapping deleted"}, status=204)