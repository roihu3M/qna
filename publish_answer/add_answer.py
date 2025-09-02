from django.contrib.auth.decorators import login_required

from .models import Answer
from publish_question.models import Question
from publish_answer.forms import AddAnswerForm

def add_answer(request, question_id):
    answer = Answer.objects.create(author=request.user, question_id=Question.objects.get(pk=question_id))
    answer.text = request.POST.get('text')
    answer.save()
    return answer.pk


@login_required
def show_answer_form(request, question_id):
    if request.method == 'POST':
        form = AddAnswerForm(request.POST)
        if form.is_valid:
            add_answer(request, question_id)
    else:   
        form = AddAnswerForm()
    return form
    