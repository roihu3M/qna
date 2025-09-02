from .models import Question
from paginate import paginate

def get_questions_list(request):
    questions_list = Question.objects.all().order_by("-pk")
    return paginate(request, questions_list)

