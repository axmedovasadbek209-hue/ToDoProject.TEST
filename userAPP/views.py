from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import UserSerializer


class FuncSerializer(APIView):
    serializer_class = UserSerializer

    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            print(serializer.data)

        Response({
            "status": "Successefully posted"
        })