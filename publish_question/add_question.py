from django.contrib.auth.decorators import login_required

from .models import Question
from .forms import AddQuestionForm


def add_question(request):
    question = Question.objects.create(author=request.user)
    question.text = request.POST.get('text')
    question.save()
    return question.pk

@login_required
def show_question_form(request):
    if request.method == 'POST':
        form = AddQuestionForm(request.POST)
        if form.is_valid:
            add_question(request)
    else:   
        form = AddQuestionForm()
    return form