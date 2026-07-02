from django.contrib import admin
from django.urls import path
from page.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('list/', FIFAAPIView.as_view(), name='list'),
    path('fifas/<int:pk>/',FIFAAPIView.as_view()),

]
