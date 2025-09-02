import random, string

from django.test import TestCase
from django.contrib.auth.models import User

from publish_answer.models import Answer
from publish_question.models import Question

class GeneralTest(TestCase):

    @classmethod
    def setUpTestData(cls):
        def generate_random_string(length):
            characters = string.ascii_letters + string.digits + string.punctuation
            random_string = ''.join(random.choice(characters) for i in range(length))
            return random_string
        number_of_users = 5
        for user_id in range (1, number_of_users + 1): 
            name = 'user' + str(user_id)
            password = 'asasdas' + str(user_id)
            user = User.objects.create_user(username=name, password=password)
            text = generate_random_string(32)
            Question.objects.create(text=text,author=user)
        for user_id in range (1, number_of_users + 1):
            user = User.objects.get(pk=user_id)
            for question_id in range (1, number_of_users + 1):
                if question_id != user_id:
                    question = Question.objects.get(pk=question_id)
                    text = generate_random_string(32)
                    Answer.objects.create(text=text,question_id=question,author=user)  

    def test_login_fail(self):
        response = self.client.login(username='asddasdasasd', password='asdsdasadads')
        self.assertFalse(response)

    def test_adding_question_with_login(self):
        self.client.login(username='user1', password='asasdas1')
        response = self.client.post('/questions/', {'text' : 123})
        self.assertEqual(response.status_code, 200)
        self.client.logout()

    def test_adding_question_without_login(self):
        response = self.client.post('/questions/', {'text' : 123})
        self.assertEqual(response.status_code, 403)

    def test_deleting_question_with_login(self):
        self.client.login(username='user1', password='asasdas1')
        response = self.client.delete('/questions/1/')
        self.assertEqual(response.status_code, 200)
        self.client.logout()

    def test_deleting_question_without_login(self):
        response = self.client.delete('/questions/1/')
        self.assertEqual(response.status_code, 403)

    def test_deleting_question_not_by_user(self):
        self.client.login(username='user1', password='asasdas1')
        response = self.client.delete('/questions/2/')
        self.assertEqual(response.status_code, 403)
        self.client.logout()

    def test_adding_answer_with_login(self):
        self.client.login(username='user1', password='asasdas1')
        response = self.client.post('/questions/1/', {'text' : 123})
        self.assertEqual(response.status_code, 302)
        self.client.logout()
    
    def test_adding_answer_without_login(self):
        response = self.client.post('/questions/1/', {'text' : 123})
        self.assertEqual(response.status_code, 403)

    def test_deleting_answer_with_login(self):
        self.client.login(username='user1', password='asasdas1')
        response = self.client.delete('/answers/1/')
        self.assertEqual(response.status_code, 200)
        self.client.logout()
    
    def test_deleting_answer_with_login(self):
        response = self.client.delete('/answers/1/')
        self.assertEqual(response.status_code, 403)
    
    def test_deleting_answer_not_by_user(self):
        self.client.login(username='user1', password='asasdas1')
        response = self.client.delete('/answers/10/')
        self.assertEqual(response.status_code, 403)
        self.client.logout()

    def test_adding_multiple_answers_by_one_user(self):
        self.client.login(username='user1', password='asasdas1')
        response = self.client.post('/questions/1/', {'text' : 123})
        self.assertEqual(response.status_code, 302)
        response = self.client.post('/questions/1/', {'text' : 456})
        self.assertEqual(response.status_code, 302)
        response = self.client.post('/questions/1/', {'text' : 789})
        self.assertEqual(response.status_code, 302)
        self.client.logout()