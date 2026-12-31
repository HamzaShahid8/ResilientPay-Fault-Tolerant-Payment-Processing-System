from django.urls import path
from .views import *

urlpatterns = [
    path('mock-payment/', mock_payment, name = 'mock-payment'),
]