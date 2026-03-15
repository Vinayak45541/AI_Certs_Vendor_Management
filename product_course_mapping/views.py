from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import ProductCourseMapping
from .serializers import ProductCourseMappingSerializer
from common.utils import get_object_or_none


class ProductCourseMappingListCreateAPIView(APIView):

    def get(self, request):

        product_id = request.query_params.get("product_id")

        mappings = ProductCourseMapping.objects.filter(is_active=True)

        if product_id:
            mappings = mappings.filter(product_id=product_id)

        serializer = ProductCourseMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    def post(self, request):

        serializer = ProductCourseMappingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class ProductCourseMappingDetailAPIView(APIView):

    def get(self, request, pk):

        mapping = get_object_or_none(ProductCourseMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = ProductCourseMappingSerializer(mapping)
        return Response(serializer.data)

    def put(self, request, pk):

        mapping = get_object_or_none(ProductCourseMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = ProductCourseMappingSerializer(mapping, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def patch(self, request, pk):

        mapping = get_object_or_none(ProductCourseMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = ProductCourseMappingSerializer(mapping, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):

        mapping = get_object_or_none(ProductCourseMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        mapping.delete()

        return Response({"message": "Mapping deleted"}, status=204)