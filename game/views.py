from django.shortcuts import render
from django.http import JsonResponse
from .utils import generate_ticket


def ticket_view(request):
    ticket = generate_ticket()
    return render(request, 'ticket.html', {'ticket': ticket})


def ticket_api(request):
    ticket = generate_ticket()
    return JsonResponse({'ticket': ticket})