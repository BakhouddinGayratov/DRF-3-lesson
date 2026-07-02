from django.shortcuts import render, get_object_or_404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import *

# Create your views here.



# @api_view(['GET'])
# def get_fifa(request):
#
#     fifa = FIFA.objects.all()
#     serializer = FIFASerializer(fifa,many=True)
#
#     return Response(serializer.data)
#
#
# @api_view(['POST'])
# def post_fifa(request):
#     serializer = FIFASerializer(data=request.data)
#
#     if serializer.is_valid(raise_exception=True):
#         serializer.save()
#         return Response(serializer.data,status=status.HTTP_201_CREATED)
#
#     return Response(serializer.data, status=status.HTTP_400_BAD_REQUEST)





class FIFAAPIView(APIView):

    def get(self, request, *args, **kwargs):

        fifa_id = kwargs.get('pk', None)

        if fifa_id:

            fifa = get_object_or_404(FIFA, pk=fifa_id)

            serializer = FIFASerializer(fifa)

            return Response(serializer.data)

        else:

            fifa_s = FIFA.objects.all()

            serializer = FIFASerializer(fifa_s, many=True)

            return Response(serializer.data)



    def post(self, request, *args, **kwargs):

        serializer = FIFASerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, *args, **kwargs):

            fifa_id = kwargs.get('pk')

            fifa = get_object_or_404(FIFA, pk=fifa_id)

            serializer = FIFASerializer(fifa, data=request.data)

            if serializer.is_valid():
                serializer.save()

                return Response(serializer.data)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, *args, **kwargs):

        fifa_id = kwargs.get('pk')

        fifa = get_object_or_404(FIFA, pk=fifa_id)

        serializer = FIFASerializer(fifa, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



    def delete(self, request, *args, **kwargs):

        fifa_id = kwargs.get('pk')

        fifa = get_object_or_404(FIFA, pk=fifa_id)

        fifa.delete()

        return Response({"message": "FIFA WC o‘chirildi."}, status=status.HTTP_204_NO_CONTENT)