from django.urls import path
from core.views import *

app_name = 'core'

urlpatterns = [
    path('', index, name='index'),
    path('users/', users, name='users'),
    path('detail/<int:id>/', detail, name='detail'),
    path('success/', success, name='success'),
    path('approve/<int:id>/', approve, name='approve'),
    path('decline/<int:id>/', decline, name='decline'),
]