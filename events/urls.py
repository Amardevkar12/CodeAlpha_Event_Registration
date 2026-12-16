from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views

urlpatterns=[
    path('events/', views.event_list),
    path('events/<int:id>/', views.event_details),
    path('register/', views.register_user),
    path('login/', views.login_user),
    path('events/<int:event_id>/register/', views.register_for_event),
    path('registrations/', views.my_registrations),
    path('registrations/<int:registration_id>/cancel/', views.cancel_registration),
]