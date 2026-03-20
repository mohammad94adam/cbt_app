from flask import Flask, render_template, request
from models import Question, Quiz

app = Flask(__name__)

quiz = Quiz()

quiz.add_question(Question(
    "What is the capital of Nigeria?",
    ["Abuja", "Lagos", "Kano", "Ibadan"],
    "Abuja"
))

quiz.add_question(Question(
    "2 + 2 = ?",
    ["3", "4", "5", "6"],
    "4"
))

quiz.add_question(Question(
    "Which language is used for web apps?",
    ["Python", "HTML", "JavaScript", "All of the above"],
    "All of the above"
))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/quiz', methods=['GET', 'POST'])
def take_quiz():
    if request.method == 'POST':
        answers = []

        for i in range(len(quiz.questions)):
            answer = request.form.get(f"q{i}")
            answers.append(answer)

        score = quiz.calculate_score(answers)

        return render_template(
            'result.html',
            score=score,
            total=len(quiz.questions),
            time=quiz.submitted_at
        )

    return render_template('quiz.html', questions=quiz.questions)


if __name__ == '__main__':
    app.run(debug=True)