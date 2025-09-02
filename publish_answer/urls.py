from django.urls import path
from django.views.generic.base import RedirectView

from . import views

urlpatterns = [
    path('', RedirectView.as_view(url='/questions/')),
    path('<int:answer_id>/', views.view_answer, name='view_answer'),
    
]