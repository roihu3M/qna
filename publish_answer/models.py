from django.contrib.auth import get_user_model
from django.db import models

from publish_question import models as questions

class Answer(models.Model):
    question_id = models.ForeignKey(questions.Question, on_delete=models.CASCADE)
    text = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,default=None)