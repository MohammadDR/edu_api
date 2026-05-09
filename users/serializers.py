from .models import Profile
from rest_framework import serializers
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer): # User Registration API
    password = serializers.CharField(write_only = True)
    class Meta:
        model = User
        fields = ['id','username','email','password']

    def create(self, validated_data):
        user = User.objects.create_user(
            username = validated_data['username'],
            email = validated_data.get('email'),
            password = validated_data['password'],
        )   
        return user


class ProfileSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source = 'user.username')
    class Meta:
        model = Profile
        fields = ['id','user','image']