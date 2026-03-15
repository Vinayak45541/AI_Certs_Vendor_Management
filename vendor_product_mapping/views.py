from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import VendorProductMapping
from .serializers import VendorProductMappingSerializer
from common.utils import get_object_or_none


class VendorProductMappingListCreateAPIView(APIView):

    def get(self, request):

        vendor_id = request.query_params.get("vendor_id")

        mappings = VendorProductMapping.objects.filter(is_active=True)

        if vendor_id:
            mappings = mappings.filter(vendor_id=vendor_id)

        serializer = VendorProductMappingSerializer(mappings, many=True)
        return Response(serializer.data)

    def post(self, request):

        serializer = VendorProductMappingSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class VendorProductMappingDetailAPIView(APIView):

    def get(self, request, pk):

        mapping = get_object_or_none(VendorProductMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = VendorProductMappingSerializer(mapping)
        return Response(serializer.data)

    def put(self, request, pk):

        mapping = get_object_or_none(VendorProductMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = VendorProductMappingSerializer(mapping, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def patch(self, request, pk):

        mapping = get_object_or_none(VendorProductMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        serializer = VendorProductMappingSerializer(mapping, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):

        mapping = get_object_or_none(VendorProductMapping, pk)

        if not mapping:
            return Response({"error": "Mapping not found"}, status=404)

        mapping.delete()

        return Response({"message": "Mapping deleted"}, status=204)