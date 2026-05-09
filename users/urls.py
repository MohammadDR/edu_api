from django.urls import path
from . import views

urlpatterns = [
    path('register/',views.RegisterView.as_view(),name='register'), #create User
    path('profile/<int:pk>/',views.ProfileDetailView.as_view(),name='profile'),
    path('profile/me/',views.MyProfile.as_view(),name='my-profile'),
]