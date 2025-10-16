from django.http import JsonResponse
from .models import User

def user_list(request):
    users = list(User.objects.values())
    return JsonResponse(users, safe=False)
