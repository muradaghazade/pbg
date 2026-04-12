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
    path('make_user/<int:id>/', make_user, name='make_user'),
    path('make_admin/<int:id>/', make_admin, name='make_admin'),
]