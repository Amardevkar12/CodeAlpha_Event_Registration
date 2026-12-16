from rest_framework import serializers
from .models import Event,Registration

from django.contrib.auth.models import User

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model=Event
        fields=[
            'id',
            'title',
            'description',
            'date',
            'total_seats',
            'created_at',
        ]

class UserRegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','username','email','password']
        extra_kwargs = {
            'password': {
                'write_only': True
            }
        }
    def create(self, validated_data):
            user = User.objects.create_user(
                username=validated_data['username'],
                email=validated_data['email'],
                password=validated_data['password']
            )
            return user
class RegistrationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Registration
        fields = ['id', 'event', 'registered_at']
        read_only_fields = ['id', 'registered_at']