from django.shortcuts import render
from django.http import HttpResponseForbidden
from django_htmx.http import HttpResponseClientRedirect

from .models import Answer

def view_answer(request, answer_id):
    if request.method == 'DELETE':
        answer = Answer.objects.get(pk=answer_id)
        if not request.user.is_authenticated or answer.author != request.user:
            return HttpResponseForbidden()
        question_id = str(answer.question_id.pk) + '/'
        answer.delete()
        return HttpResponseClientRedirect('/questions/' + question_id)
    else:
        answer = Answer.objects.get(pk=answer_id)
        question = answer.question_id
        context = {
            "answer" : answer,
            "question" : question
        }
        return render(request, "view_answer.html", context)
