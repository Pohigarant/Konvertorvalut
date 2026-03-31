
from django.contrib import admin
from django.urls import path, include



urlpatterns = [
    path('admin/', admin.site.urls),
]


api_urls = [
    path('', include('exchange.urls')),
]

urlpatterns += api_urls