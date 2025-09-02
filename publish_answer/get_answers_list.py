from .models import Answer
from publish_question.models import Question
from paginate import paginate

def get_answers_list(request, question_id):
    answers_list = Answer.objects.filter(question_id=Question.objects.get(pk=question_id)).order_by("-pk")
    return paginate(request, answers_list)
