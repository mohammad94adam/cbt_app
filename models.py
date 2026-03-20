from datetime import datetime

class Question:
    def __init__(self, question, options, correct_answer):
        self.question = question
        self.options = options
        self.correct_answer = correct_answer

    def is_correct(self, answer):
        return answer == self.correct_answer
    
class Quiz:
    def __init__(self):
        self.questions = []
        self.score = 0
        self.submitted_at = None

    def add_question(self, question):
        self.questions.append(question)

    def calculate_score(self, answers):
        self.score = 0
        for i, question in enumerate(self.questions):
            if question.is_correct(answers[i]):
                self.score += 1

        self.submitted_at = datetime.now()
        return self.score