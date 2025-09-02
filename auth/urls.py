from django.urls import path, include
from .views import Register
urlpatterns = [
    path('accounts/', include('django.contrib.auth.urls')),
    path('register/', Register.as_view(), name='register')
]