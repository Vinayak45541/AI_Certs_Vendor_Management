from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Product
from .serializers import ProductSerializer
from common.utils import get_object_or_none


class ProductListCreateAPIView(APIView):

    def get(self, request):
        products = Product.objects.filter(is_active=True)
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)

        return Response(serializer.errors, status=400)


class ProductDetailAPIView(APIView):

    def get(self, request, pk):

        product = get_object_or_none(Product, pk)

        if not product:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product)
        return Response(serializer.data)

    def put(self, request, pk):

        product = get_object_or_none(Product, pk)

        if not product:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def patch(self, request, pk):

        product = get_object_or_none(Product, pk)

        if not product:
            return Response({"error": "Product not found"}, status=404)

        serializer = ProductSerializer(product, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors, status=400)

    def delete(self, request, pk):

        product = get_object_or_none(Product, pk)

        if not product:
            return Response({"error": "Product not found"}, status=404)

        product.delete()

        return Response({"message": "Product deleted"}, status=204)