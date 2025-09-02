from django.urls import path

from .views import questions, view_question
from publish_answer.add_answer import add_answer

urlpatterns = [
    path('', questions, name='questions'),
    path('<int:question_id>/', view_question, name='view_question'),
    path('<int:question_id>/answers/', add_answer, name='add_answer')
]

