# from django.urls import path
# from .views import *

# urlpatterns=[
#      path('login',clienthomeView.as_view(),name="chome"),

# ]
from django.urls import path
from .views import clienthomeView, addservicesview, MyServicesView, DeleteMyServicesView, EditMyServicesView

urlpatterns = [
    path('home/', clienthomeView.as_view(), name='chome'),
    path('addservice/', addservicesview.as_view(), name='addservice'),
    path('myservices/', MyServicesView.as_view(), name='myservices'),
    path('deletemyservice/<int:id>/', DeleteMyServicesView.as_view(), name='delmyser'),
path('editmyservice/<int:id>/', EditMyServicesView.as_view(), name='editmyser'),

]
