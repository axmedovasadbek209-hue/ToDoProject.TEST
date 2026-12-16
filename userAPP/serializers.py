from rest_framework.serializers import Serializer
from rest_framework.response import Response
from  rest_framework import serializers

class UserSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=15)
    full_name = serializers.CharField(max_length=25)
    email = serializers.EmailField(max_length=35)
    password = serializers.CharField(max_length=10)
