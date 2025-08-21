from django.urls import path
from . import views

urlpatterns = [
    path('greeting/', views.greeting, name='greeting'),
    path('sum/', views.calculate_sum, name='sum'),
    path('status/', views.status, name='status'),
    path('items/', views.items_list, name='items'),
    path('error/', views.error_message, name='error'),
]
