from django.urls import path
from .views import *

urlpatterns = [
    path('', ListCreateAPIView.as_view()), #create

    path('list/<int:pk>/', CheckListAPIView.as_view()), #RUD operations
    
    path('createItem/', ItemCreateAPIView.as_view()),
    
    path('item/<int:pk>/', ListItemAPIView.as_view()),
    path('trial/', trialAPIView.as_view(), name='trialAPIView'),
    path('trial2/', trialAPIView2.as_view(), name='trialAPIView2'),
    path('trial2/<int:pk>/', trial2get.as_view()), #RUD operations
    path('createuser/', createAPIView.as_view(), name='createAPIView'),
    path('createuser/<int:pk>/', createAPIViewGET.as_view()), #RUD operations

]    