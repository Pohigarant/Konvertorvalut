from django.urls import path
from rest_framework import routers

from exchange.views import CurrencyConvertView

urlpatterns = [
    path('', CurrencyConvertView.as_view()),
]