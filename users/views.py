from django.shortcuts import render
from .permissions import IsProfileOwnerOrReadOnly
from .models import Profile
from .serializers import UserSerializer,ProfileSerializer
from django.contrib.auth.models import User
from rest_framework import generics,permissions

class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer


class ProfileDetailView(generics.RetrieveUpdateAPIView):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer
    permission_classes = [IsProfileOwnerOrReadOnly]


class MyProfile(generics.RetrieveUpdateAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsProfileOwnerOrReadOnly]
    def get_object(self):
        return Profile.objects.get(user=self.request.user)

