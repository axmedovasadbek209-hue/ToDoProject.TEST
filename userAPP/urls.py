from django.urls import path
from .views import FuncSerializer
urlpatterns = [
    path('serializers/', FuncSerializer.as_view())
]