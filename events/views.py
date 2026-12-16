from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Event,Registration
from .serializers import EventSerializer , UserRegistrationSerializer,RegistrationSerializer
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.shortcuts import render

from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes

@api_view(['POST'])
def login_user(request):

    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'token': token.key,
            'message': 'Login successful'
        })

    return Response(
        {'error': 'Invalid username or password'},
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(['GET','POST'])
def event_list(req):
    if req.method=='GET':
        events=Event.objects.all()
        serializer=EventSerializer(events,many=True)
        return Response(serializer.data)
    elif req.method=='POST':
        if not req.user.is_staff:
            return Response(
            {'error': 'Only admins can create events'},
            status=status.HTTP_403_FORBIDDEN
        )
        serializer=EventSerializer(data=req.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
        
@api_view(['GET','PUT','DELETE'])
def event_details(req,id):
    try:
        event=Event.objects.get(id=id)
    except Event.DoesNotExist:
        return Response(
            {
                'error':"Event not found"
            },
            status=status.HTTP_404_NOT_FOUND
        )
    if req.method=='GET':
        serializer=EventSerializer(event)
        return Response(serializer.data)
    elif req.method=='PUT':
        if not req.user.is_staff:
            return Response(
                {'error': 'Only admins can create events'},
                status=status.HTTP_403_FORBIDDEN
            )
        serializer=EventSerializer(event,data=req.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
    elif req.method =='DELETE':
        if not req.user.is_staff:
            return Response(
                {'error': 'Only admins can create events'},
                status=status.HTTP_403_FORBIDDEN
            )
        event.delete()

        return Response(
            {'message': 'Event deleted successfully'},
            status=status.HTTP_200_OK
        )

@api_view(['POST'])
def register_user(request):

    serializer = UserRegistrationSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            {'message': 'User registered successfully'},
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
    
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def register_for_event(request, event_id):
    try:
        event = Event.objects.get(id=event_id)
    except Event.DoesNotExist:
        return Response(
            {'error': 'Event not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if Registration.objects.filter(user=request.user, event=event).exists():
        return Response(
            {'error': 'You are already registered for this event'},
            status=status.HTTP_400_BAD_REQUEST
        )
    registered_seats = event.registrations.count()
    if registered_seats >= event.total_seats:
        return Response(
            {'error': 'Event is full'},
            status=status.HTTP_400_BAD_REQUEST
        )
    registration = Registration.objects.create(
        user=request.user,
        event=event
    )
    serializer = RegistrationSerializer(registration)
    return Response(
        serializer.data,
        status=status.HTTP_201_CREATED
    )
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def my_registrations(request):

    registrations = Registration.objects.filter(
        user=request.user
    )

    serializer = RegistrationSerializer(
        registrations,
        many=True
    )

    return Response(serializer.data)
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def cancel_registration(request, registration_id):

    try:
        registration = Registration.objects.get(
            id=registration_id,
            user=request.user
        )

    except Registration.DoesNotExist:
        return Response(
            {'error': 'Registration not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    registration.delete()

    return Response(
        {'message': 'Registration cancelled successfully'},
        status=status.HTTP_200_OK
    )


