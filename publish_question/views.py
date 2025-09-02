from django.shortcuts import render
from django.http import HttpResponseRedirect, HttpResponseForbidden
from django_htmx.http import HttpResponseClientRedirect

from .get_questions_list import *
from .add_question import *
from .models import Question
from publish_answer.add_answer import *
from publish_answer.get_answers_list import *

def questions(request):
    form = show_question_form(request)
    if request.method == 'POST' and not request.user.is_authenticated:
        return HttpResponseForbidden()
    question_list = get_questions_list(request)
    context = {
        "form" : form,
        "list" : question_list
    }
    return render(request, "questions.html", context)

def view_question(request, question_id):
    if request.method == 'DELETE':
        question = Question.objects.get(pk=question_id)
        if not request.user.is_authenticated or question.author != request.user:
            return HttpResponseForbidden()
        question.delete()
        return HttpResponseClientRedirect('/')
        
    else:
        question = Question.objects.get(pk=question_id)
        answers = get_answers_list(request, question_id)
        form = show_answer_form(request, question_id)
        if request.method == 'POST':
            if not request.user.is_authenticated:
                return HttpResponseForbidden()
            else:
                return HttpResponseRedirect('/questions/' + str(question_id))
        context = {
            "question" : question,
            "answers" : answers,
            "form" : form
        }
        return render(request, "view_question.html", context)
