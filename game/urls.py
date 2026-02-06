from django.urls import path
from .views import ticket_view, ticket_api


urlpatterns = [

    path('', ticket_view),
    path('api/ticket/', ticket_api),
]